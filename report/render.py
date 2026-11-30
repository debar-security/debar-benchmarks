"""Write README.md, PERFORMANCE.md and the charts from every results file.

  render.py REPOSITORY_DIRECTORY

The latest results file (by date, then name) is the one published; every other one is history.
"""

import json
import statistics
import sys
from pathlib import Path

MEBIBYTE = 1 << 20
ARCHITECTURE_NAMES = {"x86_64": "x86_64", "aarch64": "arm64 (aarch64)"}
SCANNERS = {
    "reference": "ClamAV clamscan",
    "debar": "Debar",
    "clamd": "ClamAV clamd",
    "debar_threaded": "Debar",
}


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    repository = Path(sys.argv[1])
    history = sorted(
        (
            (json.loads(path.read_text(encoding="utf-8")), path.relative_to(repository).as_posix())
            for path in (repository / "results").glob("*.json")
        ),
        key=lambda entry: (entry[0]["date"], entry[1]),
    )
    if not history:
        raise SystemExit("no results file in results/")
    latest, latest_name = history[-1]
    use_repositories(latest["repositories"])
    (repository / "charts").mkdir(exist_ok=True)
    for architecture in latest["architectures"]:
        chart = chart_svg(architecture, latest)
        (repository / chart_path(architecture)).write_text(chart, encoding="utf-8")
    method = (repository / "report" / "method.md").read_text(encoding="utf-8")
    alternatives = (repository / "report" / "alternatives.md").read_text(encoding="utf-8")
    (repository / "README.md").write_text(readme(latest, latest_name), encoding="utf-8")
    (repository / "PERFORMANCE.md").write_text(
        performance(latest, latest_name, history, method, alternatives), encoding="utf-8"
    )


def use_repositories(repositories):
    global REPOSITORY, DEBAR, HARNESS, CORPUS
    REPOSITORY = repositories["race"]
    DEBAR = repositories["debar"]
    HARNESS = repositories["harness"]
    CORPUS = repositories["corpus"]


def observer_package(observer_image):
    name = observer_image.split("@")[0].rsplit("/", 1)[-1]
    return f"{HARNESS}/pkgs/container/{name}"


def package_link(image):
    path = image.split("@")[0].removeprefix("ghcr.io/")
    if "/" not in path:
        return f"https://{image.split('@')[0]}"
    owner, name = path.split("/", 1)
    organisation = DEBAR.rstrip("/").rsplit("/", 2)[-2]
    kind = "orgs" if owner == organisation else "users"
    return f"https://github.com/{kind}/{owner}/packages/container/package/{name}"


def pinned_inputs(record, record_name):
    corpus = record["corpus"]
    corpus_line = (
        f"[{CORPUS.rsplit('/', 1)[-1]}]({CORPUS}) release [{corpus}]({CORPUS}/releases/tag/{corpus})"
        if not is_synthetic(record)
        else f"synthetic slices written by Debar's `acceptance` crate at the Debar commit (the [{CORPUS.rsplit('/', 1)[-1]}]({CORPUS}) corpus replaces them)"
    )
    return "\n".join(
        [
            f"- Race code: [{REPOSITORY.rsplit('/', 1)[-1]}]({REPOSITORY}) at [{short(record['race_commit'])}]({REPOSITORY}/tree/{record['race_commit']})",
            f"- Debar: [{DEBAR.rsplit('/', 1)[-1]}]({DEBAR}) at [{short(record['debar_commit'])}]({DEBAR}/tree/{record['debar_commit']}), built in [`{record['debar_toolchain_image']}`]({package_link(record['debar_toolchain_image'])})",
            f"- ClamAV and its databases: [`{record['observer_image']}`]({package_link(record['observer_image'])}), from [{HARNESS.rsplit('/', 1)[-1]}]({HARNESS}) at [{short(record['harness_commit'])}]({HARNESS}/tree/{record['harness_commit']}), which also holds the positive control",
            f"- Corpus: {corpus_line}",
            f"- Results file: [`{record_name}`]({record_name}), run [{record['run_url'].rsplit('/', 1)[-1]}]({record['run_url']})",
        ]
    )


def reproduce_commands(record, record_name):
    race_name = REPOSITORY.rsplit("/", 1)[-1]
    return "\n".join(
        [
            "Locally, with git, Python 3 and Docker (the corpus needs Python 3.12):",
            "",
            "```sh",
            f"git clone {REPOSITORY}.git && cd {race_name}",
            f"race/reproduce {record_name} ../reproduce-work",
            "```",
            "",
            "A quick check on a subset: `KINDS=text,pdf ROUNDS=1 SCAN_SECONDS=2 THREADS=0 race/reproduce "
            + record_name
            + " ../reproduce-work`.",
            "",
            "On GitHub's runners, from a fork of this repository:",
            "",
            "```sh",
            f"gh workflow run reproduce.yml -R YOUR_ACCOUNT/{race_name} -f results-file={record_name} -f runner=ubuntu-24.04",
            f"gh workflow run speed-race.yml -R YOUR_ACCOUNT/{race_name} -f debar-ref={record['debar_commit']} \\",
            f"  -f harness-ref={record['harness_commit']} -f corpus={record['corpus']} -f publish=false",
            "```",
        ]
    )


REPRODUCE_STEPS = """`race/reproduce` reads every commit, digest and the corpus from the results file, then:

1. clones the race code, Debar and the harness at the recorded commits;
2. builds Debar's `debar` and `debar-compiler` in the recorded toolchain image (`./in-toolchain cargo build --release --locked`);
3. writes the corpus: the synthetic slices with Debar's `acceptance` crate, or the recorded debar-speed-corpus release, fetched and checked file by file against its manifests and `SHA256SUMS`;
4. builds the positive control with the harness's fixture scripts;
5. runs `race/race`, which starts the recorded observer image with no network and both scanners inside, checks the detections are identical and times the interleaved rounds;
6. writes the machine record and every timing to `WORK_DIRECTORY/output`, and prints its ratios beside the published ones for the same architecture.

A full rerun of the real corpus on one machine takes many hours (the published run splits the kinds over several runners); `KINDS` picks a subset. `OBSERVER_IMAGE` and `DEBAR_TOOLCHAIN_IMAGE` take a copy of the same image under another name. A different machine gives different MiB/s; the ratios are what should agree. The `reproduce.yml` workflow runs the same script on a GitHub runner, and `speed-race.yml` with `publish=false` runs the whole race at the recorded inputs with the race code of the branch it runs on."""


def kind_order():
    order = {}
    race = Path(__file__).resolve().parent.parent / "race"
    for name in ("kinds-corpus.tsv", "kinds-synthetic.tsv"):
        for line in (race / name).read_text(encoding="utf-8").splitlines():
            order.setdefault(line.split("\t")[0], len(order))
    return order


KIND_ORDER = kind_order()


def chart_path(architecture):
    return f"charts/{architecture['architecture']}.svg"


def is_synthetic(record):
    return record["corpus"] == "synthetic"


def corpus_name(record):
    if is_synthetic(record):
        return "synthetic slices of Debar's throughput ratchet"
    return f"debar-speed-corpus {record['corpus']}"


def corpus_link(record):
    if is_synthetic(record):
        return f"[synthetic slices]({DEBAR}/blob/{record['debar_commit']}/acceptance/src/scan_speed.rs), written by Debar's `acceptance` crate at the Debar commit"
    version = record["corpus"]
    sums = f"{CORPUS}/releases/download/{version}/SHA256SUMS"
    pinned = record.get("corpus_commit")
    tree = f"{CORPUS}/tree/{pinned}" if pinned else f"{CORPUS}/tree/{version}"
    text = f"[debar-speed-corpus {version}]({CORPUS}/releases/tag/{version}) ([source at {short(pinned) if pinned else version}]({tree}), [SHA256SUMS]({sums})"
    if record.get("corpus_sha256sums_sha256"):
        text += f", sha256 `{record['corpus_sha256sums_sha256']}`"
    fetcher = record.get("corpus_fetcher_commit")
    if fetcher:
        text += f", fetched with [`corpus.py` at {short(fetcher)}]({CORPUS}/blob/{fetcher}/corpus.py)"
    return text + ")"


def manifest_link(record, kind):
    if is_synthetic(record):
        return "generated, no manifest"
    return f"[{kind}.tsv]({CORPUS}/releases/download/{record['corpus']}/{kind}.tsv)"


def short(sha):
    return sha[:7]


def median_load(timing, scanner):
    return statistics.median(load["seconds"] for load in timing["loads"] if load["scanner"] == scanner)


def throughputs(timing, kind, scanner):
    load = median_load(timing, scanner)
    by_round = {}
    for row in timing["rounds"]:
        if row["kind"] == kind and row["scanner"] == scanner:
            scanning = row["seconds"] - load
            if scanning <= 0:
                raise SystemExit(f"{kind} {scanner} round {row['round']}: no time left after the load")
            by_round[row["round"]] = row["copies"] * row["bytes_per_copy"] / scanning / MEBIBYTE
    return by_round


def kind_figures(timing, kind, reference, debar):
    reference_rounds = throughputs(timing, kind, reference)
    debar_rounds = throughputs(timing, kind, debar)
    ratios = [debar_rounds[round] / reference_rounds[round] for round in sorted(reference_rounds)]
    return {
        "kind": kind,
        "reference": spread(reference_rounds.values()),
        "debar": spread(debar_rounds.values()),
        "ratio": spread(ratios),
        "rounds": len(ratios),
    }


def spread(values):
    values = sorted(values)
    return {"median": statistics.median(values), "lowest": values[0], "highest": values[-1]}


def shards_of(architecture):
    return architecture.get("shards") or [architecture]


def first_machine(architecture):
    return shards_of(architecture)[0]["machine"]


def threads_of(architecture):
    return next(shard["threaded"]["threads"] for shard in shards_of(architecture) if shard["threaded"])


def figures(architecture, threaded=False):
    rows = []
    for shard in shards_of(architecture):
        timing = shard["threaded"] if threaded else shard["single_thread"]
        if timing is None:
            continue
        reference, debar = ("clamd", "debar_threaded") if threaded else ("reference", "debar")
        rows += [kind_figures(timing, kind["kind"], reference, debar) for kind in shard["kinds"]]
    return sorted(rows, key=lambda row: KIND_ORDER.get(row["kind"], len(KIND_ORDER))) or None


def mib(value):
    if value >= 100:
        return f"{value:.0f}"
    if value >= 10:
        return f"{value:.1f}"
    return f"{value:.2f}"


def times(value):
    return f"{value:.0f}×" if value >= 10 else f"{value:.1f}×"


def ratio_spread(ratio):
    lowest, highest = ratio["lowest"], ratio["highest"]
    if lowest >= 1:
        return f"({times(lowest)}–{times(highest)})"
    if highest < 1:
        return f"({times(1 / highest)}–{times(1 / lowest)} slower)"
    return f"({verdict(lowest)} to {verdict(highest)})"


def verdict(ratio):
    if ratio >= 1:
        return f"{times(ratio)} faster"
    return f"{times(1 / ratio)} slower"


def machine_line(architecture):
    machines = {}
    for shard in shards_of(architecture):
        machines.setdefault(describe_machine(shard["machine"]), []).extend(kind["kind"] for kind in shard["kinds"])
    if len(machines) == 1:
        description = next(iter(machines))
        runners = len(shards_of(architecture))
        return description + (f", one runner per shard of kinds ({runners} runners)." if runners > 1 else ".")
    return "\n".join(f"- {', '.join(kinds)}: {description}." for description, kinds in machines.items())


def describe_machine(machine):
    cores = machine.get("cores per socket", "not reported")
    layout = (
        f" ({cores} cores × {machine['threads per core']} threads per core)" if cores != "not reported" else ""
    )
    return (
        f"{machine['processor']}, {machine['processors']} processors{layout}, "
        f"{machine['memory']}, {virtual_machine(machine)}, "
        f"GitHub runner {machine['runner image']}"
    )


def virtual_machine(machine):
    hypervisor = machine.get("hypervisor", "not reported")
    if hypervisor == "not reported":
        return "virtual machine (hypervisor not reported)"
    return f"virtual machine on {hypervisor}"


def reference_version(architecture):
    return first_machine(architecture)["reference"].split("/")[0]


def headline_table(architecture, rows, threaded=False):
    threads = threads_of(architecture) if threaded else 1
    reference = "ClamAV clamd" if threaded else "ClamAV clamscan"
    lines = [
        f"| Kind | {reference}, MiB/s | Debar{' `--threads ' + str(threads) + '`' if threaded else ''}, MiB/s | Debar against ClamAV |",
        "| --- | ---: | ---: | ---: |",
    ]
    for row in rows:
        lines.append(
            f"| {row['kind']} | {mib(row['reference']['median'])} ({mib(row['reference']['lowest'])}–{mib(row['reference']['highest'])}) "
            f"| {mib(row['debar']['median'])} ({mib(row['debar']['lowest'])}–{mib(row['debar']['highest'])}) "
            f"| **{verdict(row['ratio']['median'])}** {ratio_spread(row['ratio'])} |"
        )
    return "\n".join(lines)


def synthetic_banner():
    return """> [!WARNING]
> **Synthetic, not representative.** These results scan small synthetic slices written by Debar's own tests,
> not real files. They overstate Debar's lead on some kinds (about 3× on tar and PDF). They are published
> to show the method working; no headline claim rests on them. The race moves to a corpus of real public
> files ([debar-speed-corpus]({corpus})) as soon as its first version is released.
""".format(corpus=CORPUS)


QUALIFIER = (
    "**Like for like.** ClamAV is limited to the formats Debar supports today, and both must report the same "
    "detections on every file before anything is timed. These figures say how fast Debar does the same work "
    "with the same signatures; they are not a claim about ClamAV with every parser on. "
    "What Debar does not yet detect is listed in [PERFORMANCE.md](PERFORMANCE.md#what-debar-does-not-yet-detect)."
)


def readme(record, record_name):
    parts = [
        "# Debar benchmarks",
        "",
        f"How fast [Debar]({DEBAR}) scans compared with ClamAV, using the same signature "
        "databases and finding the same detections, measured with a stopwatch on GitHub's runners every week.",
        "",
        "**Full detail:** [PERFORMANCE.md](PERFORMANCE.md): machine configurations, test cases and command lines, "
        "method, provenance and history.",
        "",
    ]
    if is_synthetic(record):
        parts += [synthetic_banner()]
    parts += [
        f"## Latest results, {record['date']}",
        "",
        f"Corpus: {corpus_name(record)}. Debar [{short(record['debar_commit'])}]({DEBAR}/tree/{record['debar_commit']}) "
        f"against {reference_version(record['architectures'][0])}. Throughput is the median of "
        f"{figures(record['architectures'][0])[0]['rounds']} interleaved rounds, with the lowest and highest round beside it; "
        "higher is better. [Run]({run}) · [results file]({file}).".format(run=record["run_url"], file=record_name),
        "",
        QUALIFIER,
        "",
    ]
    for architecture in record["architectures"]:
        name = ARCHITECTURE_NAMES.get(architecture["architecture"], architecture["architecture"])
        parts += [
            f"### {name}: one thread",
            "",
            machine_line(architecture),
            "",
            f"![Throughput per kind on {name}, ClamAV clamscan and Debar, one thread]({chart_path(architecture)})",
            "",
            headline_table(architecture, figures(architecture)),
            "",
        ]
        threaded = figures(architecture, threaded=True)
        if threaded:
            parts += [
                f"### {name}: {threads_of(architecture)} threads, clamd against `debar measure-scan --threads {threads_of(architecture)}`",
                "",
                headline_table(architecture, threaded, threaded=True),
                "",
            ]
    parts += [
        "## Reproduce a comparison",
        "",
        "Every input of the results above is pinned:",
        "",
        pinned_inputs(record, record_name),
        "",
        reproduce_commands(record, record_name),
        "",
        "What the script does, step by step: [PERFORMANCE.md](PERFORMANCE.md#reproduce-a-comparison).",
        "",
        "## Other scanners",
        "",
        "A speed ratio is only honest between scanners that run the same signatures and find the same detections, "
        "so only ClamAV is raced. Why YARA, YARA-X and commercial engines are not: "
        "[PERFORMANCE.md](PERFORMANCE.md#market-alternatives).",
        "",
        "## Licence",
        "",
        "The code here is under the Mozilla Public License 2.0. The results files are data from the runs they name.",
        "",
    ]
    return "\n".join(parts)


def kind_table(record, architecture):
    lines = [
        "| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |",
        "| --- | --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for kind in (kind for shard in shards_of(architecture) for kind in shard["kinds"]):
        lines.append(
            f"| {kind['kind']} | {kind['holds']} | {kind['source']} | {kind['files']} | {size(kind['bytes'])} "
            f"| {size(kind['smallest_bytes'])} | {size(kind['largest_bytes'])} | {manifest_link(record, kind['kind'])} |"
        )
    return "\n".join(lines)


def size(count):
    if count >= MEBIBYTE:
        return f"{count / MEBIBYTE:.1f} MiB"
    if count >= 1024:
        return f"{count / 1024:.1f} KiB"
    return f"{count} B"


MACHINE_FIELDS = [
    ("Processor", "processor"),
    ("Vendor", "processor vendor"),
    ("Processors (nproc)", "processors"),
    ("Cores per socket", "cores per socket"),
    ("Threads per core", "threads per core"),
    ("Sockets", "sockets"),
    ("Maximum clock, MHz", "processor max MHz"),
    ("BogoMIPS", "processor BogoMIPS"),
    ("Memory", "memory"),
    ("Hypervisor", "hypervisor"),
    ("Virtualisation", "virtualisation"),
    ("Kernel", "kernel"),
    ("Runner image", "runner image"),
    ("Host operating system", "host operating system"),
    ("Container operating system", "container operating system"),
    ("Docker", "docker"),
    ("Work directory filesystem (corpus, image, databases)", "work directory filesystem"),
    ("ClamAV temporary files filesystem", "reference temporary files filesystem"),
    ("Load average at start", "loadavg at start"),
    ("Load average at end", "loadavg at end"),
]


def machine_table(architectures):
    columns = []
    for architecture in architectures:
        name = ARCHITECTURE_NAMES.get(architecture["architecture"], architecture["architecture"])
        shards = shards_of(architecture)
        for shard in shards:
            label = name if len(shards) == 1 else f"{name}: {', '.join(kind['kind'] for kind in shard['kinds'])}"
            columns.append((label, shard["machine"]))
    lines = ["| | " + " | ".join(label for label, _ in columns) + " |", "| --- |" + " --- |" * len(columns)]
    for label, key in MACHINE_FIELDS:
        lines.append(f"| {label} | " + " | ".join(machine.get(key, "not recorded") for _, machine in columns) + " |")
    return "\n".join(lines)


def command_lines(architecture):
    machine = first_machine(architecture)
    lines = [
        "```sh",
        "# ClamAV, one thread: the reference options, then the kind's folder named COPIES times",
        f"clamscan {machine['reference options']} -r -d DATABASES FOLDER ...",
        "# Debar, one thread: its defaults, the same limits",
        "debar measure-scan --image IMAGE FOLDER ...",
    ]
    if figures(architecture, threaded=True):
        threads = threads_of(architecture)
        machine = next(shard["machine"] for shard in shards_of(architecture) if shard["threaded"])
        lines += [
            f"# ClamAV, {threads} threads: clamd with this configuration, then one MULTISCAN of a folder of COPIES hard-linked copies",
            f"#   {machine['clamd configuration']}",
            "clamdscan --multiscan --no-summary FARM",
            f"# Debar, {threads} threads",
            f"debar measure-scan --image IMAGE --threads {threads} FARM",
        ]
    lines += ["```"]
    return "\n".join(lines)


def raw_rounds(architecture, threaded=False):
    return "\n\n".join(shard_rounds(shard, threaded) for shard in shards_of(architecture) if not threaded or shard["threaded"])


def shard_rounds(shard, threaded):
    timing = shard["threaded"] if threaded else shard["single_thread"]
    lines = ["| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |", "| ---: | --- | --- | ---: | ---: | ---: |"]
    for row in timing["rounds"]:
        lines.append(
            f"| {row['round']} | {row['kind']} | {SCANNERS[row['scanner']]} | {row['copies']} | {row['bytes_per_copy']} | {row['seconds']:.3f} |"
        )
    loads = ", ".join(
        f"{SCANNERS[scanner]} {median_load(timing, scanner):.3f} s"
        for scanner in dict.fromkeys(load["scanner"] for load in timing["loads"])
    )
    return f"Median start and database load, over an empty folder, subtracted from every round: {loads}.\n\n" + "\n".join(lines)


def provenance(record, record_name):
    observer = record["observer_image"]
    digest = observer.split("@")[-1]
    return "\n".join(
        [
            "| What | Exactly |",
            "| --- | --- |",
            f"| Race code | [{short(record['race_commit'])}]({REPOSITORY}/tree/{record['race_commit']}) |",
            f"| Debar | [{short(record['debar_commit'])}]({DEBAR}/tree/{record['debar_commit']}), built in `{record['debar_toolchain_image']}` |",
            f"| ClamAV (observer image) | `{observer}`, [package]({observer_package(observer)}), [built from]({HARNESS}/blob/{record['harness_commit']}/observer/Dockerfile) |",
            f"| ClamAV version and databases | {first_machine(record['architectures'][0])['reference']}; "
            + "; ".join(
                f"{key.removeprefix('database ')} {value}"
                for key, value in first_machine(record["architectures"][0]).items()
                if key.startswith("database ")
            )
            + " |",
            f"| Positive control | [harness fixtures at {short(record['harness_commit'])}]({HARNESS}/tree/{record['harness_commit']}/fixtures) |",
            f"| Corpus | {corpus_link(record)} |",
            f"| Run | [{record['run_url']}]({record['run_url']}) |",
            f"| Date | {record['date']} |",
            f"| Results file | [{record_name}]({record_name}) |",
            f"| Observer image digest | `{digest}` |",
        ]
    )


def performance(record, record_name, history, method, alternatives):
    parts = ["# Debar benchmarks: the detail", "", "[Back to the summary](README.md).", ""]
    if is_synthetic(record):
        parts += [synthetic_banner()]
    parts += [
        f"## Latest run, {record['date']}",
        "",
        "### Provenance",
        "",
        provenance(record, record_name),
        "",
        "### Machine configurations",
        "",
        machine_table(record["architectures"]),
        "",
        "### Test cases",
        "",
        f"Corpus: {corpus_link(record)}.",
        "",
    ]
    for architecture in record["architectures"]:
        name = ARCHITECTURE_NAMES.get(architecture["architecture"], architecture["architecture"])
        parts += [f"Files as scanned on {name}:", "", kind_table(record, architecture), ""]
    if not is_synthetic(record):
        parts += [
            f"Each source's licence, and why `mail` and `system` are built from their sources rather than "
            f"redistributed: [the corpus README at {short(record['corpus_commit'])}]({CORPUS}/blob/{record['corpus_commit']}/README.md#sources-and-licences).",
            "",
        ]
    parts += [
        "Both scanners also scan a positive control, files that the databases detect, so a check that both found "
        "nothing proves nothing is impossible. Detection check, on each runner:",
        "",
        "\n".join(
            f"- {ARCHITECTURE_NAMES.get(architecture['architecture'], architecture['architecture'])}, "
            f"{', '.join(kind['kind'] for kind in shard['kinds'])}: {shard['detection_check']}"
            for architecture in record["architectures"]
            for shard in shards_of(architecture)
        ),
        "",
        "#### Command lines",
        "",
        f"Race code: [{short(record['race_commit'])}]({REPOSITORY}/tree/{record['race_commit']}/race). "
        f"ClamAV's engine switch file, beside its databases: `{first_machine(record['architectures'][0])['reference switch file']}` "
        f"([parsers-debar-has.cfg]({REPOSITORY}/blob/{record['race_commit']}/race/parsers-debar-has.cfg)).",
        "",
        command_lines(record["architectures"][0]),
        "",
        "### Numbers",
        "",
        "Median of the rounds, lowest and highest round in brackets. MiB/s is higher-is-better.",
        "",
    ]
    for architecture in record["architectures"]:
        name = ARCHITECTURE_NAMES.get(architecture["architecture"], architecture["architecture"])
        parts += [
            f"#### {name}, one thread",
            "",
            f"![Throughput per kind on {name}]({chart_path(architecture)})",
            "",
            headline_table(architecture, figures(architecture)),
            "",
        ]
        threaded = figures(architecture, threaded=True)
        if threaded:
            parts += [
                f"#### {name}, {threads_of(architecture)} threads",
                "",
                headline_table(architecture, threaded, threaded=True),
                "",
            ]
        parts += [
            "<details><summary>Every round, " + name + "</summary>",
            "",
            raw_rounds(architecture),
            "",
        ]
        if threaded:
            parts += [raw_rounds(architecture, threaded=True), ""]
        parts += ["</details>", ""]
    parts += [
        "## Reproduce a comparison",
        "",
        pinned_inputs(record, record_name),
        "",
        reproduce_commands(record, record_name),
        "",
        REPRODUCE_STEPS,
        "",
    ]
    parts += [method.strip(), "", alternatives.strip(), "", "## History", ""]
    parts += [
        "Every run's results file, never rewritten. Debar against ClamAV, medians of one thread.",
        "",
        "| Date | Corpus | Debar | Architecture | " + "Ratio per kind |",
        "| --- | --- | --- | --- | --- |",
    ]
    for entry, name in reversed(history):
        for architecture in entry["architectures"]:
            ratios = ", ".join(f"{row['kind']} {verdict(row['ratio']['median'])}" for row in figures(architecture))
            parts.append(
                f"| [{entry['date']}]({name}) | {entry['corpus']} | [{short(entry['debar_commit'])}]({entry['repositories']['debar']}/tree/{entry['debar_commit']}) "
                f"| {architecture['architecture']} | {ratios} |"
            )
    parts.append("")
    return "\n".join(parts)


LIGHT = {"surface": "#fcfcfb", "text": "#0b0b0b", "muted": "#52514e", "grid": "#e4e3df", "debar": "#2a78d6", "reference": "#eb6834"}
DARK = {"surface": "#1a1a19", "text": "#f0efec", "muted": "#c3c2b7", "grid": "#3a3936", "debar": "#3987e5", "reference": "#d95926"}


def chart_svg(architecture, record):
    rows = figures(architecture)
    name = ARCHITECTURE_NAMES.get(architecture["architecture"], architecture["architecture"])
    left, right, top, bar, gap, group_gap = 84, 120, 64, 14, 2, 18
    plot_width = 520
    width = left + plot_width + right
    group = 2 * bar + gap
    height = top + len(rows) * (group + group_gap) + 40
    highest = max(row["debar"]["highest"] for row in rows) * 1.08
    highest = max(highest, max(row["reference"]["highest"] for row in rows) * 1.08)
    step = nice_step(highest / 5)
    scale = plot_width / (step * (int(highest / step) + 1))
    axis_end = step * (int(highest / step) + 1)

    def x(value):
        return left + value * scale

    def style(colours):
        return (
            f".surface{{fill:{colours['surface']}}}.text{{fill:{colours['text']}}}.muted{{fill:{colours['muted']}}}"
            f".grid{{stroke:{colours['grid']}}}.debar{{fill:{colours['debar']}}}.reference{{fill:{colours['reference']}}}"
            f".whisker{{stroke:{colours['text']}}}"
        )

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="12" role="img">',
        f"<title>Throughput per kind on {name}: ClamAV clamscan and Debar, one thread, MiB/s, median with lowest and highest round</title>",
        f"<style>{style(LIGHT)}@media (prefers-color-scheme: dark){{{style(DARK)}}}</style>",
        f'<rect class="surface" width="{width}" height="{height}" rx="6"/>',
        f'<text class="text" x="{left}" y="22" font-size="14" font-weight="600">Throughput on {name}, one thread (MiB/s, higher is better)</text>',
    ]
    legend_y = 42
    out += [
        f'<rect class="reference" x="{left}" y="{legend_y - 10}" width="12" height="12" rx="2"/>',
        f'<text class="muted" x="{left + 18}" y="{legend_y}">{reference_version(architecture)} clamscan</text>',
        f'<rect class="debar" x="{left + 190}" y="{legend_y - 10}" width="12" height="12" rx="2"/>',
        f'<text class="muted" x="{left + 208}" y="{legend_y}">Debar {short(record["debar_commit"])}</text>',
        f'<text class="muted" x="{left + 320}" y="{legend_y}">bars: median · whiskers: lowest–highest round</text>',
    ]
    bottom = top + len(rows) * (group + group_gap)
    tick = 0.0
    while tick <= axis_end + 1e-9:
        out.append(f'<line class="grid" x1="{x(tick):.1f}" y1="{top - 6}" x2="{x(tick):.1f}" y2="{bottom}" stroke-width="1"/>')
        out.append(f'<text class="muted" x="{x(tick):.1f}" y="{bottom + 16}" text-anchor="middle">{tick:g}</text>')
        tick += step
    out.append(f'<text class="muted" x="{left + plot_width / 2}" y="{bottom + 32}" text-anchor="middle">MiB/s</text>')
    out.append(f'<text class="muted" x="{width - 8}" y="{top - 10}" text-anchor="end">Debar is</text>')
    for index, row in enumerate(rows):
        y = top + index * (group + group_gap)
        out.append(f'<text class="text" x="{left - 8}" y="{y + group / 2 + 4}" text-anchor="end">{row["kind"]}</text>')
        for offset, scanner in ((0, "reference"), (bar + gap, "debar")):
            values = row[scanner]
            bar_width = max(x(values["median"]) - left, 1)
            out.append(
                f'<rect class="{scanner}" x="{left}" y="{y + offset}" width="{bar_width:.1f}" height="{bar}" rx="2">'
                f'<title>{SCANNERS[scanner]} {row["kind"]}: {mib(values["median"])} MiB/s (lowest {mib(values["lowest"])}, highest {mib(values["highest"])})</title></rect>'
            )
            middle = y + offset + bar / 2
            out.append(
                f'<line class="whisker" x1="{x(values["lowest"]):.1f}" y1="{middle}" x2="{x(values["highest"]):.1f}" y2="{middle}" stroke-width="1.5"/>'
            )
            for end in (values["lowest"], values["highest"]):
                out.append(
                    f'<line class="whisker" x1="{x(end):.1f}" y1="{middle - 4}" x2="{x(end):.1f}" y2="{middle + 4}" stroke-width="1.5"/>'
                )
            out.append(
                f'<text class="muted" x="{x(values["highest"]) + 6:.1f}" y="{middle + 4}" font-size="11">{mib(values["median"])}</text>'
            )
        out.append(
            f'<text class="text" x="{width - 8}" y="{y + group / 2 + 4}" text-anchor="end" font-weight="600">{verdict(row["ratio"]["median"])}</text>'
        )
    out.append("</svg>")
    return "\n".join(out) + "\n"


def nice_step(rough):
    magnitude = 10 ** len(str(int(rough))) / 10 if rough >= 1 else 0.1
    for factor in (1, 2, 2.5, 5, 10):
        if rough <= factor * magnitude:
            return factor * magnitude
    return 10 * magnitude


if __name__ == "__main__":
    main()
