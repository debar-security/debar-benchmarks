# Debar benchmarks

How fast [Debar](https://github.com/debar-security/debar) scans compared with ClamAV, using the same signature databases and finding the same detections, measured with a stopwatch on GitHub's runners every week.

**Full detail:** [PERFORMANCE.md](PERFORMANCE.md): machine configurations, test cases and command lines, method, provenance and history.

> [!WARNING]
> **Synthetic, not representative.** These results scan small synthetic slices written by Debar's own tests,
> not real files. They overstate Debar's lead on some kinds (about 3× on tar and PDF). They are published
> to show the method working; no headline claim rests on them. The race moves to a corpus of real public
> files ([debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus)) as soon as its first version is released.

## Latest results, 2026-11-30

Corpus: synthetic slices of Debar's throughput ratchet. Debar [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) against ClamAV 1.5.4. Throughput is the median of 5 interleaved rounds, with the lowest and highest round beside it; higher is better. [Run](https://github.com/debar-security/debar-benchmarks/actions/runs/46351687496) · [results file](results/2026-11-30-46351687496.json).

**Like for like.** ClamAV is limited to the formats Debar supports today, and both must report the same detections on every file before anything is timed. These figures say how fast Debar does the same work with the same signatures; they are not a claim about ClamAV with every parser on. What Debar does not yet detect is listed in [PERFORMANCE.md](PERFORMANCE.md#what-debar-does-not-yet-detect).

### x86_64: one thread

Intel(R) Xeon(R) 6975P-C, 4 processors (2 cores × 2 threads per core), 15.3 GiB, virtual machine on KVM, GitHub runner ubuntu24 20261122.23.1.

![Throughput per kind on x86_64, ClamAV clamscan and Debar, one thread](charts/x86_64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| system | 7.58 (7.41–7.65) | 75.4 (75.0–76.6) | **10× faster** (9.9×–10×) |
| text | 8.15 (7.92–8.26) | 59.8 (58.8–60.0) | **7.4× faster** (7.2×–7.4×) |
| html | 6.55 (6.37–6.64) | 33.7 (33.6–33.8) | **5.2× faster** (5.1×–5.3×) |
| binary | 9.31 (8.58–10.0) | 65.9 (64.9–66.7) | **7.1× faster** (6.7×–7.6×) |
| pdf | 0.63 (0.61–0.65) | 28.5 (28.3–28.7) | **45× faster** (44×–47×) |
| ole2 | 11.2 (10.7–11.5) | 144 (143–145) | **13× faster** (13×–13×) |
| tar | 1.19 (1.16–1.22) | 36.3 (36.2–36.4) | **31× faster** (30×–31×) |

### x86_64: 4 threads, clamd against `debar measure-scan --threads 4`

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| system | 18.5 (17.9–19.0) | 217 (216–217) | **12× faster** (11×–12×) |
| text | 19.0 (19.0–19.2) | 178 (178–179) | **9.4× faster** (9.3×–9.4×) |
| html | 15.3 (15.3–15.4) | 86.4 (85.7–86.7) | **5.6× faster** (5.6×–5.6×) |
| binary | 22.6 (22.0–23.2) | 206 (206–207) | **9.1× faster** (8.9×–9.4×) |
| pdf | 1.33 (1.30–1.40) | 82.2 (81.3–82.5) | **62× faster** (59×–63×) |
| ole2 | 26.8 (26.3–27.9) | 405 (401–405) | **15× faster** (15×–15×) |
| tar | 2.60 (2.55–2.64) | 105 (104–105) | **40× faster** (40×–41×) |

### arm64 (aarch64): one thread

Neoverse-N2, 4 processors, 15.6 GiB, virtual machine (hypervisor not reported), GitHub runner ubuntu24-arm64 20261122.193.1.

![Throughput per kind on arm64 (aarch64), ClamAV clamscan and Debar, one thread](charts/aarch64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| system | 12.4 (12.0–13.4) | 107 (105–109) | **8.7× faster** (8.0×–8.8×) |
| text | 6.80 (6.48–7.13) | 63.0 (62.8–63.4) | **9.3× faster** (8.9×–9.7×) |
| html | 4.64 (4.59–4.96) | 26.3 (26.2–26.7) | **5.7× faster** (5.4×–5.7×) |
| binary | 7.60 (7.19–8.23) | 69.9 (69.1–72.0) | **9.1× faster** (8.7×–9.7×) |
| pdf | 0.50 (0.47–0.50) | 24.4 (23.8–24.9) | **49× faster** (48×–52×) |
| ole2 | 9.66 (8.64–10.2) | 128 (124–130) | **13× faster** (13×–14×) |
| tar | 0.92 (0.87–0.94) | 32.3 (32.2–32.6) | **35× faster** (35×–37×) |

### arm64 (aarch64): 4 threads, clamd against `debar measure-scan --threads 4`

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| system | 32.6 (32.0–37.4) | 392 (387–417) | **12× faster** (11×–12×) |
| text | 18.7 (17.9–19.7) | 244 (241–247) | **13× faster** (13×–13×) |
| html | 13.2 (12.7–13.7) | 98.9 (98.7–101) | **7.5× faster** (7.4×–7.7×) |
| binary | 20.6 (20.2–22.4) | 266 (257–273) | **13× faster** (12×–13×) |
| pdf | 1.14 (1.12–1.17) | 80.4 (79.6–82.3) | **70× faster** (70×–72×) |
| ole2 | 24.6 (23.8–26.0) | 460 (448–476) | **19× faster** (18×–19×) |
| tar | 2.21 (1.99–2.28) | 108 (103–113) | **51× faster** (49×–52×) |

## Reproduce a comparison

Every input of the results above is pinned:

- Race code: [debar-benchmarks](https://github.com/debar-security/debar-benchmarks) at [dce95c4](https://github.com/debar-security/debar-benchmarks/tree/dce95c4ff3af5a81fac1be625ce6fb33a75aac78)
- Debar: [debar](https://github.com/debar-security/debar) at [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e), built in [`ghcr.io/mkhanal/debar-toolchain@sha256:66314abde77154874b737df7275bd98d335310ff924edd40d3129a881af3f243`](https://github.com/users/mkhanal/packages/container/package/debar-toolchain)
- ClamAV and its databases: [`ghcr.io/mkhanal/debar-clamav-observer@sha256:5f3e8f94c79e014d25d92c33a4782d87551de84a46f0dbe5be1106f54921b829`](https://github.com/users/mkhanal/packages/container/package/debar-clamav-observer), from [debar-clamav-harness](https://github.com/debar-security/debar-clamav-harness) at [90a5ffe](https://github.com/debar-security/debar-clamav-harness/tree/90a5ffe8d6c1519dd8a59728e958712888d933e8), which also holds the positive control
- Corpus: synthetic slices written by Debar's `acceptance` crate at the Debar commit (the [debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus) corpus replaces them)
- Results file: [`results/2026-11-30-46351687496.json`](results/2026-11-30-46351687496.json), run [46351687496](https://github.com/debar-security/debar-benchmarks/actions/runs/46351687496)

Locally, with git, Python 3 and Docker (the corpus needs Python 3.12):

```sh
git clone https://github.com/debar-security/debar-benchmarks.git && cd debar-benchmarks
race/reproduce results/2026-11-30-46351687496.json ../reproduce-work
```

A quick check on a subset: `KINDS=text,pdf ROUNDS=1 SCAN_SECONDS=2 THREADS=0 race/reproduce results/2026-11-30-46351687496.json ../reproduce-work`.

On GitHub's runners, from a fork of this repository:

```sh
gh workflow run reproduce.yml -R YOUR_ACCOUNT/debar-benchmarks -f results-file=results/2026-11-30-46351687496.json -f runner=ubuntu-24.04
gh workflow run speed-race.yml -R YOUR_ACCOUNT/debar-benchmarks -f debar-ref=11ea816b352f0e83f97097b5cc5f378c6b891d9e \
  -f harness-ref=90a5ffe8d6c1519dd8a59728e958712888d933e8 -f corpus=synthetic -f publish=false
```

What the script does, step by step: [PERFORMANCE.md](PERFORMANCE.md#reproduce-a-comparison).

## Other scanners

A speed ratio is only honest between scanners that run the same signatures and find the same detections, so only ClamAV is raced. Why YARA, YARA-X and commercial engines are not: [PERFORMANCE.md](PERFORMANCE.md#market-alternatives).

## Licence

The code here is under the Mozilla Public License 2.0. The results files are data from the runs they name.
