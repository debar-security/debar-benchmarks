#!/usr/bin/env bash
set -Eeuo pipefail
shopt -s inherit_errexit
trap 'echo "$0: line $LINENO: $BASH_COMMAND failed" >&2' ERR

usage="usage: race-in-container.sh ROUNDS SCAN_SECONDS THREADS RESULTS_DIRECTORY"
rounds="${1:?$usage}"
scan_seconds="${2:?$usage}"
threads="${3:?$usage}"
results="${4:?$usage}"

work=/tmp/speed-race
corpus="$work/corpus"
positive_control="$work/positive-control"
empty="$work/empty"
databases="$work/databases"
reference_databases="$work/reference-databases"
reference_temporary_files=/tmp/reference-temporary-files
debar_image="$work/debar.image"
scanner_output="$work/scanner-output"
debar_reports="$work/debar-reports"
switch_file=/race/parsers-debar-has.cfg
most_copies=65536
mapfile -t kinds < <(cut -f1 /kinds.tsv)
same_limits_as_debar=(
    --max-filesize=100M --max-scansize=400M --max-files=10000 --max-recursion=17 --max-scantime=120000
)
reference_options=(
    --disable-cache --bytecode=yes --bytecode-unsigned=yes --heuristic-alerts=no
    --scan-elf=no --scan-swf=no --scan-xmldocs=no --scan-hwp3=no --scan-onenote=no
    --scan-image=no --scan-image-fuzzy-hash=no --max-embeddedpe=1
    "${same_limits_as_debar[@]}"
    --tempdir="$reference_temporary_files"
)

prepare() {
    mkdir -p "$work" "$empty" "$databases" "$reference_databases" "$reference_temporary_files" "$debar_reports"
    cp /var/lib/clamav/*.cvd /var/lib/clamav/*.sign "$databases/"
    cp "$databases"/* "$reference_databases/"
    cp "$switch_file" "$reference_databases/"
    for kind in "${kinds[@]}"; do
        mkdir -p "$corpus/$kind"
        cp -R "/corpus/$kind/." "$corpus/$kind"
    done
    cp -R /positive-control/. "$positive_control"
    /debar/debar-compiler --databases "$databases" --image "$debar_image" \
        --account "$work/debar-account.json" > /dev/null
    give_the_reference_only_the_programs_debar_runs
    find "$debar_image" "$corpus" "$positive_control" "$reference_databases" -type f -exec cat {} + > /dev/null
}

runnable_programs="$work/runnable-programs.txt"

give_the_reference_only_the_programs_debar_runs() {
    local unpacked="$work/bytecode-unpacked"
    tr -d ' \n' < "$work/debar-account.json" \
        | grep -oE '"identifier":"[^"]+","state":"runnable"' \
        | sed 's/^"identifier":"\([^"]*\)".*/\1/' | sort -u > "$runnable_programs"
    if [ ! -s "$runnable_programs" ]; then
        echo "Debar's account marks no signature program runnable" >&2
        exit 1
    fi
    mkdir -p "$unpacked"
    (cd "$unpacked" && sigtool --unpack "$databases/bytecode.cvd" > /dev/null)
    rm -f "$reference_databases/bytecode.cvd" "$reference_databases"/bytecode-*.cvd.sign
    local program
    while read -r program; do
        if [ ! -f "$unpacked/$program" ]; then
            echo "bytecode.cvd holds no $program, which Debar's account marks runnable" >&2
            exit 1
        fi
        cp "$unpacked/$program" "$reference_databases/"
    done < "$runnable_programs"
}

lscpu_field() {
    lscpu | awk -F': *' -v field="$1" '
        { name = $1; sub(/^ +/, "", name) }
        name == field && !found { print $2; found = 1 }
        END { if (!found) print "not reported" }'
}

describe_databases() {
    local database
    for database in "$databases"/*.cvd; do
        echo "database $(basename "$database"): $(head -c 512 "$database" | tr -d '\0' | awk -F: '{ printf "version %s, %s signatures, built %s", $3, $4, $2 }')"
    done
}

describe() {
    echo "architecture: $(uname -m)"
    echo "processor: $(lscpu_field 'Model name')"
    echo "processor vendor: $(lscpu_field 'Vendor ID')"
    echo "processors: $(nproc)"
    echo "cores per socket: $(lscpu_field 'Core(s) per socket')"
    echo "threads per core: $(lscpu_field 'Thread(s) per core')"
    echo "sockets: $(lscpu_field 'Socket(s)')"
    echo "processor max MHz: $(lscpu_field 'CPU max MHz')"
    echo "processor BogoMIPS: $(lscpu_field 'BogoMIPS')"
    echo "hypervisor: $(lscpu_field 'Hypervisor vendor')"
    echo "virtualisation: $(lscpu_field 'Virtualization type')"
    echo "memory: $(awk '/^MemTotal:/ { printf "%.1f GiB", $2 / 1048576 }' /proc/meminfo)"
    echo "kernel: $(uname -r)"
    echo "container operating system: $(. /etc/os-release && echo "$PRETTY_NAME")"
    echo "loadavg at start: $(cat /proc/loadavg)"
    echo "reference: $(clamscan --version)"
    describe_databases
    echo "reference options: ${reference_options[*]}"
    echo "reference switch file: $(tr '\n' ' ' < "$switch_file")"
    echo "reference signature programs: the $(wc -l < "$runnable_programs") Debar runs, $(sha256sum < "$runnable_programs" | cut -d' ' -f1)"
    echo "reference options and switch file sha256: $({ printf '%s\n' "${reference_options[@]}"; cat "$switch_file"; } | sha256sum | cut -d' ' -f1)"
    echo "reference temporary files filesystem: $(findmnt -n -o FSTYPE -T "$reference_temporary_files")"
    echo "work directory filesystem: $(findmnt -n -o FSTYPE -T "$work")"
    echo "Debar binary sha256: $(sha256sum /debar/debar | cut -d' ' -f1)"
    echo "Debar compiled image sha256: $(sha256sum "$debar_image" | cut -d' ' -f1)"
    echo "Debar limits: its measure-scan defaults, which the reference is given as ${same_limits_as_debar[*]}"
    echo "argument bytes allowed: $(getconf ARG_MAX)"
    echo "race threads: $threads"
    echo "positive control: $(files_in "$positive_control") files, $(bytes_in "$positive_control") bytes"
}

describe_files() {
    printf 'kind\tfiles\tbytes\tsmallest\tlargest\n'
    local kind
    for kind in "${kinds[@]}"; do
        find "$corpus/$kind" -type f -printf '%s\n' | awk -v kind="$kind" '
            NR == 1 || $1 < smallest { smallest = $1 }
            $1 > largest { largest = $1 }
            { total += $1 }
            END { printf "%s\t%d\t%d\t%d\t%d\n", kind, NR, total, smallest, largest }'
    done
}

files_in() { find "$1" -type f | wc -l; }

bytes_in() { find "$1" -type f -printf '%s\n' | awk '{ total += $1 } END { print total + 0 }'; }

seconds_between() { awk -v started="$1" -v finished="$2" 'BEGIN { printf "%.6f", finished - started }'; }

reference_detections() {
    clamscan "${reference_options[@]/#--bytecode=yes/--bytecode=no}" --allmatch -r -d "$reference_databases" "$@" \
        > "$scanner_output" 2>&1 || {
        local status=$?
        if [ "$status" -gt 1 ]; then
            echo "the reference could not scan $*, exit $status:" >&2
            tail -n 40 "$scanner_output" >&2
            exit 1
        fi
    }
    sed -n 's/^\(.*\): \(.*\) FOUND$/\1\t\2/p' "$scanner_output" | sort -u
}

debar_detections() {
    local file report
    find "$@" -type f | sort | while read -r file; do
        report="$debar_reports/report.jsonl"
        if ! /debar/debar comparison-report --image "$debar_image" --every-match "$file" "$report" \
            > "$scanner_output" 2>&1; then
            echo "Debar could not scan $file:" >&2
            tail -n 40 "$scanner_output" >&2
            exit 1
        fi
        grep -o '"detections":\[[^]]*\]' "$report" | sed 's/^"detections":\[//; s/\]$//' |
            tr ',' '\n' | sed -n 's/^"\(.*\)"$/\1/p' | sed "s|^|$file\t|"
    done | sort -u
}

check_same_detections() {
    local folders=("${kinds[@]/#/$corpus/}" "$positive_control")
    reference_detections "${folders[@]}" > "$work/reference-detections.tsv"
    debar_detections "${folders[@]}" > "$work/debar-detections.tsv"
    find "${folders[@]}" -type f | sort | while read -r file; do
        printf '%s\t%s\t%s\n' "$file" \
            "$(awk -F'\t' -v file="$file" '$1 == file { print $2 }' "$work/reference-detections.tsv" | paste -sd, -)" \
            "$(awk -F'\t' -v file="$file" '$1 == file { print $2 }' "$work/debar-detections.tsv" | paste -sd, -)"
    done > "$results/detections.tsv"
    local files differing controls controls_detected
    files="$(wc -l < "$results/detections.tsv")"
    differing="$(awk -F'\t' '$2 != $3' "$results/detections.tsv" | wc -l)"
    controls="$(files_in "$positive_control")"
    controls_detected="$(awk -F'\t' -v control="$positive_control/" \
        'index($1, control) == 1 && $2 != "" { n++ } END { print n + 0 }' "$results/detections.tsv")"
    printf '%s files scanned with every match on both sides, %s with different detections; %s of %s positive-control files detected by both, %s detection names in all.\n' \
        "$files" "$differing" "$controls_detected" "$controls" \
        "$(cut -f2 "$results/detections.tsv" | tr ',' '\n' | grep -c . || true)" > "$results/detections.txt"
    cat "$results/detections.txt" >&2
    if [ "$differing" -ne 0 ]; then
        echo "the scanners report different detections; file, the reference's, Debar's:" >&2
        awk -F'\t' '$2 != $3' "$results/detections.tsv" >&2
        exit 1
    fi
    if [ "$controls_detected" -eq 0 ]; then
        echo "no positive-control file was detected, so the detection check proves nothing" >&2
        exit 1
    fi
    for folder in "${folders[@]}"; do
        detected_files[$(basename "$folder")]="$(awk -F'\t' -v folder="$folder/" \
            'index($1, folder) == 1 && $2 != "" { n++ } END { print n + 0 }' "$results/detections.tsv")"
    done
    detected_files[empty]=0
    reference_wall_seconds "$positive_control" 1 > /dev/null
    debar_wall_seconds "$positive_control" 1 > /dev/null
    printf 'Scanned as the race times them, stopping at the first detection, both scanners found the same %s positive-control files detected.\n' \
        "${detected_files[positive-control]}" >> "$results/detections.txt"
}

most_copies_of() {
    local folder="$1" argument_bytes
    argument_bytes=$(($(getconf ARG_MAX) / 2))
    awk -v allowed="$argument_bytes" -v path_bytes="${#folder}" -v most="$most_copies" \
        'BEGIN { fit = int(allowed / (path_bytes + 1)); print fit < most ? fit : most }'
}

copies_of() {
    targets=()
    local copy
    for ((copy = 0; copy < $2; copy++)); do
        targets+=("$1")
    done
}

expected_detected_files() {
    local folder="$1" copies="$2"
    echo $((${detected_files[$(basename "$folder")]} * copies))
}

reference_wall_seconds() {
    local folder="$1" copies="$2" started finished status=0 scanned infected expected_infected expected
    copies_of "$folder" "$copies"
    started="$EPOCHREALTIME"
    clamscan "${reference_options[@]}" -r -d "$reference_databases" "${targets[@]}" \
        > "$scanner_output" 2>&1 || status=$?
    finished="$EPOCHREALTIME"
    scanned="$(awk -F': ' '/^Scanned files:/ { print $2 }' "$scanner_output")"
    infected="$(awk -F': ' '/^Infected files:/ { print $2 }' "$scanner_output")"
    expected=$(($(files_in "$folder") * copies))
    expected_infected="$(expected_detected_files "$folder" "$copies")"
    if [ "$status" -gt 1 ] || [ "$scanned" != "$expected" ] || [ "$infected" != "$expected_infected" ]; then
        echo "the reference scanned ${scanned:-no} files of $expected in $folder and found ${infected:-no} infected of $expected_infected, exit $status:" >&2
        tail -n 40 "$scanner_output" >&2
        exit 1
    fi
    seconds_between "$started" "$finished"
}

debar_wall_seconds() {
    local folder="$1" copies="$2" started finished scanned detected cut expected expected_detected
    copies_of "$folder" "$copies"
    started="$EPOCHREALTIME"
    if ! /debar/debar measure-scan --image "$debar_image" "${targets[@]}" > "$scanner_output" 2>&1; then
        echo "Debar could not scan $folder:" >&2
        tail -n 40 "$scanner_output" >&2
        exit 1
    fi
    finished="$EPOCHREALTIME"
    scanned="$(grep -o '"files":[0-9]*' "$scanner_output" | cut -d: -f2)"
    cut="$(grep -o '"cut_by_the_scan_time_limit":[0-9]*' "$scanner_output" | cut -d: -f2)"
    detected="$({ grep -oE '"verdict":"(strong_indicator|potentially_unwanted)"' "$scanner_output" || true; } | wc -l)"
    expected=$(($(files_in "$folder") * copies))
    expected_detected="$(expected_detected_files "$folder" "$copies")"
    if [ "$scanned" != "$expected" ] || [ "$cut" != 0 ] || [ "$detected" != "$expected_detected" ]; then
        echo "Debar scanned ${scanned:-no} files of $expected in $folder, ${cut:-unknown} cut by the scan time limit, $detected detected of $expected_detected" >&2
        exit 1
    fi
    seconds_between "$started" "$finished"
}

copies_to_fill_scan_seconds() {
    local scanner="$1" folder="$2" copies=1 load total scanning most
    most="$(most_copies_of "$folder")"
    load="$("${scanner}_wall_seconds" "$empty" 1)"
    while :; do
        total="$("${scanner}_wall_seconds" "$folder" "$copies")"
        scanning="$(awk -v total="$total" -v load="$load" 'BEGIN { printf "%.6f", total - load }')"
        if awk -v spent="$scanning" -v target="$scan_seconds" -v copies="$copies" -v most="$most" \
            'BEGIN { exit !(spent >= target / 4 || copies * 4 > most) }'; then
            break
        fi
        copies=$((copies * 4))
    done
    awk -v spent="$scanning" -v target="$scan_seconds" -v copies="$copies" -v most="$most" \
        'BEGIN { wanted = spent > 0 ? int(copies * target / spent + 0.999) : most; if (wanted < 1) wanted = 1; if (wanted > most) wanted = most; print wanted }'
}

time_load() {
    local round="$1" scanner="$2" load
    load="$("${scanner}_wall_seconds" "$empty" 1)"
    printf '%s\t%s\t%s\n' "$round" "$scanner" "$load" >> "$results/loads.tsv"
    echo "round $round $scanner load: $load s" >&2
}

time_kind() {
    local round="$1" kind="$2" scanner="$3" copies="$4" total
    total="$("${scanner}_wall_seconds" "$corpus/$kind" "$copies")"
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$round" "$kind" "$scanner" "$copies" \
        "$(bytes_in "$corpus/$kind")" "$total" >> "$results/rounds.tsv"
    echo "round $round $kind $scanner: $copies copies, $total s" >&2
}

most_threaded_copies=2048
clamd_configuration="$work/clamd.conf"

write_clamd_configuration() {
    cat > "$clamd_configuration" <<CONFIGURATION
Foreground yes
LocalSocket $work/clamd.socket
DatabaseDirectory $reference_databases
TemporaryDirectory $reference_temporary_files
MaxThreads $threads
DisableCache yes
Bytecode yes
BytecodeUnsigned yes
HeuristicAlerts no
ScanPE yes
ScanELF no
ScanSWF no
ScanXMLDOCS no
ScanHWP3 no
ScanOneNote no
ScanImage no
ScanImageFuzzyHash no
MaxEmbeddedPE 1
MaxFileSize 100M
MaxScanSize 400M
MaxFiles 10000
MaxRecursion 17
MaxScanTime 120000
CONFIGURATION
}

start_clamd() {
    write_clamd_configuration
    clamd --config-file="$clamd_configuration" > "$work/clamd.log" 2>&1 &
    clamd_process=$!
    local waited
    for ((waited = 0; waited < 600; waited++)); do
        if clamdscan --config-file="$clamd_configuration" --ping=1 > /dev/null 2>&1; then
            return
        fi
        if ! kill -0 "$clamd_process" 2> /dev/null; then
            echo "clamd stopped before it answered:" >&2
            tail -n 40 "$work/clamd.log" >&2
            exit 1
        fi
        sleep 1
    done
    echo "clamd did not answer within 600 seconds" >&2
    exit 1
}

farm_of() {
    local folder="$1" copies="$2" farm copy
    farm="$work/farms/$(basename "$folder")-$copies"
    if [ ! -d "$farm" ]; then
        rm -rf "$work/farms/$(basename "$folder")"-*
        mkdir -p "$farm"
        for ((copy = 0; copy < copies; copy++)); do
            cp -al "$folder" "$farm/copy-$copy"
        done
    fi
    echo "$farm"
}

clamd_wall_seconds() {
    local folder="$1" copies="$2" farm started finished status=0 found errors expected_found
    farm="$(farm_of "$folder" "$copies")"
    started="$EPOCHREALTIME"
    clamdscan --config-file="$clamd_configuration" --multiscan --no-summary "$farm" \
        > "$scanner_output" 2>&1 || status=$?
    finished="$EPOCHREALTIME"
    found="$({ grep -c ' FOUND$' "$scanner_output" || true; })"
    errors="$({ grep -c 'ERROR' "$scanner_output" || true; })"
    expected_found="$(expected_detected_files "$folder" "$copies")"
    if [ "$status" -gt 1 ] || [ "$errors" != 0 ] || [ "$found" != "$expected_found" ]; then
        echo "clamd found $found infected of $expected_found in $copies copies of $folder, $errors errors, exit $status:" >&2
        tail -n 40 "$scanner_output" >&2
        exit 1
    fi
    seconds_between "$started" "$finished"
}

debar_threaded_wall_seconds() {
    local folder="$1" copies="$2" farm started finished scanned detected cut expected expected_detected
    farm="$(farm_of "$folder" "$copies")"
    started="$EPOCHREALTIME"
    if ! /debar/debar measure-scan --image "$debar_image" --threads "$threads" "$farm" > "$scanner_output" 2>&1; then
        echo "Debar could not scan $copies copies of $folder on $threads threads:" >&2
        tail -n 40 "$scanner_output" >&2
        exit 1
    fi
    finished="$EPOCHREALTIME"
    scanned="$(grep -o '"files":[0-9]*' "$scanner_output" | cut -d: -f2)"
    cut="$(grep -o '"cut_by_the_scan_time_limit":[0-9]*' "$scanner_output" | cut -d: -f2)"
    detected="$({ grep -oE '"verdict":"(strong_indicator|potentially_unwanted)"' "$scanner_output" || true; } | wc -l)"
    expected=$(($(files_in "$folder") * copies))
    expected_detected="$(expected_detected_files "$folder" "$copies")"
    if [ "$scanned" != "$expected" ] || [ "$cut" != 0 ] || [ "$detected" != "$expected_detected" ]; then
        echo "Debar scanned ${scanned:-no} files of $expected in $copies copies of $folder on $threads threads, ${cut:-unknown} cut by the scan time limit, $detected detected of $expected_detected" >&2
        exit 1
    fi
    seconds_between "$started" "$finished"
}

threaded_copies_to_fill_scan_seconds() {
    local scanner="$1" folder="$2" copies=1 load total scanning
    load="$("${scanner}_wall_seconds" "$empty" 1)"
    while :; do
        total="$("${scanner}_wall_seconds" "$folder" "$copies")"
        scanning="$(awk -v total="$total" -v load="$load" 'BEGIN { printf "%.6f", total - load }')"
        if awk -v spent="$scanning" -v target="$scan_seconds" -v copies="$copies" -v most="$most_threaded_copies" \
            'BEGIN { exit !(spent >= target / 4 || copies * 4 > most) }'; then
            break
        fi
        copies=$((copies * 4))
    done
    awk -v spent="$scanning" -v target="$scan_seconds" -v copies="$copies" -v most="$most_threaded_copies" \
        'BEGIN { wanted = spent > 0 ? int(copies * target / spent + 0.999) : most; if (wanted < 1) wanted = 1; if (wanted > most) wanted = most; print wanted }'
}

time_threaded_load() {
    local round="$1" scanner="$2" load
    load="$("${scanner}_wall_seconds" "$empty" 1)"
    printf '%s\t%s\t%s\n' "$round" "$scanner" "$load" >> "$results/threaded-loads.tsv"
    echo "threaded round $round $scanner load: $load s" >&2
}

time_threaded_kind() {
    local round="$1" kind="$2" scanner="$3" copies="$4" total
    total="$("${scanner}_wall_seconds" "$corpus/$kind" "$copies")"
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$round" "$kind" "$scanner" "$copies" \
        "$(bytes_in "$corpus/$kind")" "$total" >> "$results/threaded-rounds.tsv"
    echo "threaded round $round $kind $scanner: $copies copies, $total s" >&2
}

race_threaded() {
    start_clamd
    echo "clamd: $(clamd --version)" >> "$results/machine.txt"
    echo "clamd configuration: $(grep -v '^\(LocalSocket\|DatabaseDirectory\|TemporaryDirectory\) ' "$clamd_configuration" | tr '\n' ' ')" >> "$results/machine.txt"
    declare -A clamd_copies debar_threaded_copies
    local kind round
    for kind in "${kinds[@]}"; do
        clamd_copies[$kind]="$(threaded_copies_to_fill_scan_seconds clamd "$corpus/$kind")"
        debar_threaded_copies[$kind]="$(threaded_copies_to_fill_scan_seconds debar_threaded "$corpus/$kind")"
        echo "$kind on $threads threads: clamd scans ${clamd_copies[$kind]} copies, Debar ${debar_threaded_copies[$kind]}" >&2
    done
    printf 'round\tscanner\tload_seconds\n' > "$results/threaded-loads.tsv"
    printf 'round\tkind\tscanner\tcopies\tbytes_per_copy\ttotal_seconds\n' > "$results/threaded-rounds.tsv"
    for ((round = 1; round <= rounds; round++)); do
        time_threaded_load "$round" clamd
        time_threaded_load "$round" debar_threaded
        for kind in "${kinds[@]}"; do
            if ((round % 2)); then
                time_threaded_kind "$round" "$kind" clamd "${clamd_copies[$kind]}"
                time_threaded_kind "$round" "$kind" debar_threaded "${debar_threaded_copies[$kind]}"
            else
                time_threaded_kind "$round" "$kind" debar_threaded "${debar_threaded_copies[$kind]}"
                time_threaded_kind "$round" "$kind" clamd "${clamd_copies[$kind]}"
            fi
        done
    done
    kill "$clamd_process"
    wait "$clamd_process" || true
}

prepare
{ cat "$results/run.txt"; describe; } > "$results/machine.txt"
describe_files > "$results/files.tsv"
cat "$results/machine.txt" "$results/files.tsv" >&2
declare -A detected_files reference_copies debar_copies
check_same_detections
for kind in "${kinds[@]}"; do
    reference_copies[$kind]="$(copies_to_fill_scan_seconds reference "$corpus/$kind")"
    debar_copies[$kind]="$(copies_to_fill_scan_seconds debar "$corpus/$kind")"
    echo "$kind: the reference scans ${reference_copies[$kind]} copies, Debar ${debar_copies[$kind]}" >&2
done
printf 'round\tscanner\tload_seconds\n' > "$results/loads.tsv"
printf 'round\tkind\tscanner\tcopies\tbytes_per_copy\ttotal_seconds\n' > "$results/rounds.tsv"
for ((round = 1; round <= rounds; round++)); do
    time_load "$round" reference
    time_load "$round" debar
    for kind in "${kinds[@]}"; do
        if ((round % 2)); then
            time_kind "$round" "$kind" reference "${reference_copies[$kind]}"
            time_kind "$round" "$kind" debar "${debar_copies[$kind]}"
        else
            time_kind "$round" "$kind" debar "${debar_copies[$kind]}"
            time_kind "$round" "$kind" reference "${reference_copies[$kind]}"
        fi
    done
done
if [ "$threads" -gt 0 ]; then
    race_threaded
fi
echo "loadavg at end: $(cat /proc/loadavg)" >> "$results/machine.txt"
