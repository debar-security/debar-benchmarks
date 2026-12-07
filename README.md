# Debar benchmarks

How fast [Debar](https://github.com/debar-security/debar) scans compared with ClamAV, using the same signature databases and finding the same detections, measured with a stopwatch on GitHub's runners every week.

**Full detail:** [PERFORMANCE.md](PERFORMANCE.md): machine configurations, test cases and command lines, method, provenance and history.

## Latest results, 2026-12-07

Corpus: debar-speed-corpus v1. Debar [c04bc51](https://github.com/debar-security/debar/tree/c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b) against ClamAV 1.5.4. Throughput is the median of 3 interleaved rounds, with the lowest and highest round beside it; higher is better. [Run](https://github.com/debar-security/debar-benchmarks/actions/runs/47857053619) · [results file](results/2026-12-07-47857053619.json).

**Like for like.** ClamAV is limited to the formats Debar supports today, and both must report the same detections on every file before anything is timed. These figures say how fast Debar does the same work with the same signatures; they are not a claim about ClamAV with every parser on. What Debar does not yet detect is listed in [PERFORMANCE.md](PERFORMANCE.md#what-debar-does-not-yet-detect).

### x86_64: one thread

- bzip2, zip, mail: Intel(R) Xeon(R) 6975P-C, 4 processors (2 cores × 2 threads per core), 15.3 GiB, virtual machine on KVM, GitHub runner ubuntu24 20261129.29.1.
- text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: Intel(R) Xeon(R) 6973P-C, 4 processors (2 cores × 2 threads per core), 15.6 GiB, virtual machine on Microsoft, GitHub runner ubuntu24 20261129.29.1.

![Throughput per kind on x86_64, ClamAV clamscan and Debar, one thread](charts/x86_64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 8.82 (7.90–9.39) | 46.4 (44.0–50.2) | **5.3× faster** (5.3×–5.6×) |
| html | 4.11 (3.94–4.68) | 23.1 (22.8–24.5) | **5.6× faster** (5.2×–5.8×) |
| pdf | 0.80 (0.79–0.86) | 16.7 (16.5–18.1) | **21× faster** (21×–21×) |
| ole2 | 2.42 (2.38–2.51) | 52.1 (50.8–54.7) | **22× faster** (21×–22×) |
| gzip | 1.52 (1.50–1.58) | 15.6 (15.2–16.5) | **10× faster** (10×–10×) |
| ooxml | 0.74 (0.72–0.75) | 16.8 (16.8–17.8) | **24× faster** (23×–24×) |
| zip | 0.37 (0.37–0.38) | 7.24 (7.19–7.33) | **19× faster** (19×–19×) |
| tar-gzip | 0.38 (0.37–0.38) | 5.78 (5.66–6.12) | **15× faster** (15×–16×) |
| tar | 1.20 (1.14–1.26) | 22.7 (22.1–24.0) | **19× faster** (19×–19×) |
| bzip2 | 0.28 (0.28–0.28) | 2.61 (2.61–2.62) | **9.3× faster** (9.3×–9.3×) |
| mail | 0.17 (0.17–0.17) | 7.32 (7.32–7.40) | **43× faster** (42×–43×) |
| system | 3.07 (3.00–3.25) | 39.1 (38.3–41.0) | **13× faster** (13×–13×) |

### x86_64: 4 threads, clamd against `debar measure-scan --threads 4`

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 21.7 (21.4–22.1) | 135 (133–136) | **6.2× faster** (6.2×–6.3×) |
| html | 10.9 (10.9–11.3) | 68.0 (67.5–68.5) | **6.2× faster** (6.0×–6.3×) |
| pdf | 1.97 (1.95–2.05) | 49.4 (48.8–49.6) | **25× faster** (24×–25×) |
| ole2 | 5.71 (5.70–5.83) | 159 (148–161) | **28× faster** (25×–28×) |
| gzip | 2.09 (2.06–2.11) | 43.1 (40.0–43.4) | **21× faster** (19×–21×) |
| ooxml | 1.88 (1.83–1.90) | 50.7 (50.3–54.1) | **28× faster** (27×–28×) |
| zip | 0.85 (0.84–0.85) | 18.6 (18.6–18.6) | **22× faster** (22×–22×) |
| tar-gzip | 0.93 (0.92–0.94) | 16.0 (15.8–16.2) | **17× faster** (17×–17×) |
| tar | 3.00 (2.95–3.03) | 67.0 (65.4–67.2) | **22× faster** (22×–23×) |
| bzip2 | 0.65 (0.65–0.65) | 6.04 (6.04–6.08) | **9.3× faster** (9.3×–9.4×) |
| mail | 0.40 (0.39–0.40) | 19.5 (19.5–19.6) | **49× faster** (49×–49×) |
| system | 8.12 (7.92–8.15) | 118 (114–119) | **15× faster** (14×–15×) |

### arm64 (aarch64): one thread

- bzip2, zip, mail: Neoverse-N2, 4 processors, 15.6 GiB, virtual machine (hypervisor not reported), GitHub runner ubuntu24-arm64 20261129.199.1.
- text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: Neoverse-V3, 4 processors, 15.6 GiB, virtual machine (hypervisor not reported), GitHub runner ubuntu24-arm64 20261129.199.1.

![Throughput per kind on arm64 (aarch64), ClamAV clamscan and Debar, one thread](charts/aarch64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 9.97 (9.92–10.1) | 53.5 (53.2–53.8) | **5.4× faster** (5.3×–5.4×) |
| html | 5.33 (5.02–5.49) | 26.4 (26.3–26.5) | **4.9× faster** (4.8×–5.2×) |
| pdf | 0.98 (0.97–0.99) | 18.9 (18.9–19.2) | **19× faster** (19×–19×) |
| ole2 | 2.74 (2.72–2.74) | 62.0 (61.9–62.4) | **23× faster** (23×–23×) |
| gzip | 1.78 (1.77–1.79) | 17.3 (17.2–17.5) | **9.7× faster** (9.7×–9.8×) |
| ooxml | 0.86 (0.86–0.86) | 20.5 (20.5–20.9) | **24× faster** (24×–24×) |
| zip | 0.29 (0.28–0.29) | 6.25 (6.20–6.30) | **22× faster** (21×–23×) |
| tar-gzip | 0.45 (0.43–0.45) | 6.80 (6.69–6.81) | **15× faster** (15×–15×) |
| tar | 1.44 (1.43–1.45) | 26.9 (26.8–27.1) | **19× faster** (19×–19×) |
| bzip2 | 0.19 (0.18–0.19) | 2.23 (2.22–2.27) | **12× faster** (12×–12×) |
| mail | 0.12 (0.12–0.12) | 5.57 (5.53–5.69) | **48× faster** (45×–48×) |
| system | 3.51 (3.46–3.69) | 45.8 (45.7–46.0) | **13× faster** (12×–13×) |

### arm64 (aarch64): 4 threads, clamd against `debar measure-scan --threads 4`

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 29.9 (29.8–30.1) | 214 (214–215) | **7.1× faster** (7.1×–7.2×) |
| html | 15.8 (15.6–15.8) | 105 (105–105) | **6.7× faster** (6.6×–6.7×) |
| pdf | 2.82 (2.81–2.83) | 75.0 (75.0–75.2) | **27× faster** (27×–27×) |
| ole2 | 7.92 (7.84–8.04) | 248 (247–249) | **31× faster** (31×–32×) |
| gzip | 2.48 (2.48–2.49) | 59.6 (59.4–59.7) | **24× faster** (24×–24×) |
| ooxml | 2.52 (2.50–2.54) | 83.4 (82.4–83.5) | **33× faster** (33×–33×) |
| zip | 0.77 (0.77–0.80) | 21.1 (20.5–21.1) | **27× faster** (26×–27×) |
| tar-gzip | 1.27 (1.27–1.28) | 23.9 (23.9–23.9) | **19× faster** (19×–19×) |
| tar | 4.15 (4.09–4.15) | 107 (106–107) | **26× faster** (26×–26×) |
| bzip2 | 0.53 (0.52–0.53) | 6.11 (6.06–6.12) | **12× faster** (11×–12×) |
| mail | 0.34 (0.33–0.35) | 19.2 (19.1–19.8) | **57× faster** (55×–58×) |
| system | 11.0 (11.0–11.1) | 183 (183–183) | **17× faster** (16×–17×) |

## Reproduce a comparison

Every input of the results above is pinned:

- Race code: [debar-benchmarks](https://github.com/debar-security/debar-benchmarks) at [8f4f47f](https://github.com/debar-security/debar-benchmarks/tree/8f4f47f1c58a1166c80476654c8eab5dbdc79f09)
- Debar: [debar](https://github.com/debar-security/debar) at [c04bc51](https://github.com/debar-security/debar/tree/c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b), built in [`ghcr.io/debar-security/debar-toolchain@sha256:0fb34cb2b3c52959679c78dadef4d3365f70c3fc7e79fc0d037b371ea0129f0e`](https://github.com/orgs/debar-security/packages/container/package/debar-toolchain)
- ClamAV and its databases: [`ghcr.io/debar-security/debar-clamav-observer@sha256:2b03054759acce91266c05c680f1a13af691f31c4f560df46f1861af02b78f52`](https://github.com/orgs/debar-security/packages/container/package/debar-clamav-observer), from [debar-clamav-harness](https://github.com/debar-security/debar-clamav-harness) at [83db69d](https://github.com/debar-security/debar-clamav-harness/tree/83db69df37ac7ff732e1009e39a6bca761fded63), which also holds the positive control
- Corpus: [debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus) release [v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1)
- Results file: [`results/2026-12-07-47857053619.json`](results/2026-12-07-47857053619.json), run [47857053619](https://github.com/debar-security/debar-benchmarks/actions/runs/47857053619)

Locally, with git, Python 3 and Docker (the corpus needs Python 3.12):

```sh
git clone https://github.com/debar-security/debar-benchmarks.git && cd debar-benchmarks
race/reproduce results/2026-12-07-47857053619.json ../reproduce-work
```

A quick check on a subset: `KINDS=text,pdf ROUNDS=1 SCAN_SECONDS=2 THREADS=0 race/reproduce results/2026-12-07-47857053619.json ../reproduce-work`.

On GitHub's runners, from a fork of this repository:

```sh
gh workflow run reproduce.yml -R YOUR_ACCOUNT/debar-benchmarks -f results-file=results/2026-12-07-47857053619.json -f runner=ubuntu-24.04
gh workflow run speed-race.yml -R YOUR_ACCOUNT/debar-benchmarks -f debar-ref=c04bc513e6ab5f5b37913d728bcc17e1f09c3e6b \
  -f harness-ref=83db69df37ac7ff732e1009e39a6bca761fded63 -f corpus=v1 -f publish=false
```

What the script does, step by step: [PERFORMANCE.md](PERFORMANCE.md#reproduce-a-comparison).

## Other scanners

A speed ratio is only honest between scanners that run the same signatures and find the same detections, so only ClamAV is raced. Why YARA, YARA-X and commercial engines are not: [PERFORMANCE.md](PERFORMANCE.md#market-alternatives).

## Licence

The code here is under the Mozilla Public License 2.0. The results files are data from the runs they name.
