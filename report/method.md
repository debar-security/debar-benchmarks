## Method

Written for a sceptic. Everything here is in [`race/`](race) and [the workflow](.github/workflows/speed-race.yml); the results file of each run holds every raw timing.

### What is timed

- **Wall time of the scanner's whole process**, from just before it starts to just after it exits, read from bash's `EPOCHREALTIME` (microseconds). For one kind, the scanner is given the kind's folder named many times over (COPIES), enough for several seconds of scanning, so the timer's resolution and process start do not matter.
- **Start and database load are subtracted.** Each round, each scanner also scans an empty folder; the median of those times is subtracted from every timing of that scanner. ClamAV spends about seven seconds loading its databases; Debar maps its compiled image in about a millisecond. Leaving load in would flatter Debar far more than any scan does, so it is taken out.
- **Throughput** is COPIES × the kind's bytes ÷ the remaining seconds, in MiB/s (2²⁰ bytes per second). **Times faster** is Debar's throughput over ClamAV's in the same round, and the published figure is the median of the rounds, with the lowest and highest round beside it.

### Like for like

- **The same signatures.** Both scanners load the same database files, taken from the observer image: ClamAV reads them as shipped; Debar compiles the same files into its image before the race.
- **ClamAV limited to the formats Debar supports today.** ClamAV runs with the parsers Debar lacks turned off, by its options (`--scan-elf=no`, `--bytecode=no` and the rest, listed with each run) and an engine switch file beside its databases ([`race/parsers-debar-has.cfg`](race/parsers-debar-has.cfg)). Without this, ClamAV would be doing work Debar does not do, and the ratio would mean nothing.
- **The same limits.** ClamAV is given Debar's default scan limits: 100 MiB per file, 400 MiB per scan, 10,000 files, 17 levels of recursion, 120 seconds of scan time.
- **One thread, one file at a time, no result cache** (`--disable-cache`). Neither scanner remembers a clean file, though every round scans the same files many times.
- **Temporary files on tmpfs.** ClamAV writes what it extracts to a temporary directory; that directory is a tmpfs, so ClamAV is not slowed by a disk. The corpus, the databases and Debar's image are also on tmpfs, and are read once before timing, so neither side waits on a disk.
- **One container, both scanners.** Both run in the same container on the same runner, with no network.

### Identical detections, proved before timing

Before anything is timed, both scanners scan every file of every kind and the positive control asking for every detection (`clamscan --allmatch`, `debar comparison-report --every-match`), and the run stops if any file's set of detection names differs. The positive control is a set of files the databases detect (among them the EICAR test file, alone and inside containers), so "both found nothing" cannot pass for agreement. Every timed scan then checks that it scanned every file it was given and detected exactly the files the check said it would, so neither side can be fast by skipping work.

### Interleaving and spread

The rounds are interleaved: each round times every kind once on each side, and the order of the two sides alternates from round to round, so a runner that slows down part-way through slows both. Three rounds by default. The spread shown is the lowest and highest single round.

### Runners and shards

On the real corpus one pass over every kind costs ClamAV most of an hour, more than one hosted runner's six hours allow for the detection check, the calibration and the rounds together. So each architecture's kinds are split into shards (the fourth column of [`race/kinds-corpus.tsv`](race/kinds-corpus.tsv)), each raced on its own GitHub-hosted runner, a shared virtual machine. Both scanners of a kind always run on the same runner, interleaved, so every ratio compares like with like; different kinds may have run on different processors, and the machine table lists each runner with the kinds it raced.

### Threads

Where a run has a threaded section, ClamAV's daemon `clamd` runs with `MaxThreads` set to the runner's processor count and the same settings as `clamscan`, and is timed for one `clamdscan --multiscan` of a folder holding COPIES hard-linked copies of the kind's files, against `debar measure-scan --threads N` over the same folder. clamd's database load happens once, before timing; the time of the same command over an empty folder is subtracted, as above.

### Why not hyperfine

[hyperfine](https://github.com/sharkdp/hyperfine) is the timing tool most Rust and command-line benchmarks use, and its exported tables are the model for the tables here. It is not used to take the timings because it runs every repetition of one command before starting the next command, so a runner that slows down part-way through would slow one scanner and not the other; this race interleaves the two scanners round by round. It also cannot subtract one command's median time (the empty-folder load) from another's, and it would have to be installed into the observer image, which runs with no network. The race keeps hyperfine's practices that matter here: a warm-up (every file is read once before timing and both scanners scan everything in the detection check), many repetitions, and every raw timing exported.

### Why this chart

A grouped bar chart per architecture, one pair of bars per kind, bars from zero on a linear axis, whiskers from the lowest to the highest round: the form benchmark write-ups in the Rust and systems communities use and readers expect. A logarithmic axis would make ClamAV's bars easier to see but would make bar length meaningless, so the axis stays linear and every bar carries its value. It is SVG written by [`report/render.py`](report/render.py) from the results file, with no plotting library, so the chart is exactly the data. Mermaid charts render on GitHub without an image, but have no error bars.

### What Debar does not yet detect

These are turned off in ClamAV for the race, and are what a user of ClamAV gets that Debar does not yet give:

- Executables: ELF parsing (`--scan-elf=no`), and every PE step but the header parse and section hashes: unpackers, the import-table hash, Authenticode and icon matching (`PE:0x10` in the switch file, which keeps section hashes alone). With PE scanning on, `--max-embeddedpe=1` is what keeps ClamAV's search for a PE embedded inside another off; Debar does no embedded-PE search, so this is like for like.
- Signature programs, ClamAV's bytecode signatures (`--bytecode=no`).
- Heuristic alerts (`--heuristic-alerts=no`).
- Flash (SWF), XML documents, Hangul Word Processor, OneNote and images, with image fuzzy hashes (`--scan-swf=no`, `--scan-xmldocs=no`, `--scan-hwp3=no`, `--scan-onenote=no`, `--scan-image=no`, `--scan-image-fuzzy-hash=no`).
- ClamAV's archive, document and mail parsers that Debar does not have, turned off by the switch file. Debar's roadmap lists as not yet built: xz, 7z, RAR, CAB, CPIO and other archives; OLE2 macro readers, the XLM listing and decryption; PDF decryption; normalised scripts and `data:` URIs in web pages.

Debar's own roadmap says what each piece is waiting on.
