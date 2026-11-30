# Debar benchmarks

How fast [Debar](https://github.com/debar-security/debar) scans compared with ClamAV, using the same signature databases and finding the same detections, measured with a stopwatch on GitHub's runners every week.

**Full detail:** [PERFORMANCE.md](PERFORMANCE.md): machine configurations, test cases and command lines, method, provenance and history.

## Latest results, 2026-11-30

Corpus: debar-speed-corpus v1. Debar [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493) against ClamAV 1.5.4. Throughput is the median of 3 interleaved rounds, with the lowest and highest round beside it; higher is better. [Run](https://github.com/debar-security/debar-benchmarks/actions/runs/46453494128) · [results file](results/2026-11-30-46453494128.json).

**Like for like.** ClamAV is limited to the formats Debar supports today, and both must report the same detections on every file before anything is timed. These figures say how fast Debar does the same work with the same signatures; they are not a claim about ClamAV with every parser on. What Debar does not yet detect is listed in [PERFORMANCE.md](PERFORMANCE.md#what-debar-does-not-yet-detect).

### x86_64: one thread

- bzip2: Intel(R) Xeon(R) 6975P-C, 4 processors (2 cores × 2 threads per core), 15.3 GiB, virtual machine on KVM, GitHub runner ubuntu24 20261122.23.1.
- zip, mail: Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz, 4 processors (2 cores × 2 threads per core), 15.6 GiB, virtual machine on Microsoft, GitHub runner ubuntu24 20261122.23.1.
- text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: AMD EPYC 9V74 80-Core Processor, 4 processors (2 cores × 2 threads per core), 15.6 GiB, virtual machine on Microsoft, GitHub runner ubuntu24 20261122.23.1.

![Throughput per kind on x86_64, ClamAV clamscan and Debar, one thread](charts/x86_64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 8.07 (7.95–8.09) | 41.2 (41.1–41.6) | **5.1× faster** (5.1×–5.2×) |
| html | 4.01 (3.52–4.28) | 20.6 (20.2–21.1) | **5.3× faster** (4.8×–5.7×) |
| pdf | 0.81 (0.78–0.86) | 15.0 (15.0–15.2) | **18× faster** (18×–19×) |
| ole2 | 2.11 (2.01–2.16) | 44.3 (43.5–44.4) | **21× faster** (20×–22×) |
| gzip | 1.49 (1.47–1.56) | 13.6 (13.4–13.7) | **9.1× faster** (8.7×–9.3×) |
| ooxml | 0.75 (0.73–0.76) | 16.4 (16.4–16.5) | **22× faster** (22×–22×) |
| zip | 0.29 (0.29–0.29) | 5.62 (5.59–5.65) | **19× faster** (19×–19×) |
| tar-gzip | 0.39 (0.38–0.39) | 3.47 (3.45–3.48) | **9.0× faster** (8.9×–9.2×) |
| tar | 1.22 (1.16–1.24) | 20.2 (20.2–20.3) | **17× faster** (16×–17×) |
| bzip2 | 0.29 (0.28–0.29) | 0.11 (0.11–0.11) | **2.5× slower** (2.5×–2.5× slower) |
| mail | 0.13 (0.13–0.13) | 5.53 (5.50–5.54) | **43× faster** (42×–43×) |
| system | 2.91 (2.74–3.19) | 34.9 (34.0–36.5) | **12× faster** (11×–13×) |

### x86_64: 4 threads, clamd against `debar measure-scan --threads 4`

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 19.2 (18.7–19.7) | 112 (111–113) | **5.8× faster** (5.7×–6.0×) |
| html | 9.97 (9.60–10.2) | 55.5 (55.0–55.9) | **5.6× faster** (5.5×–5.7×) |
| pdf | 1.88 (1.81–1.94) | 42.8 (41.8–42.9) | **23× faster** (22×–23×) |
| ole2 | 5.06 (4.61–5.08) | 129 (127–131) | **26× faster** (25×–28×) |
| gzip | 2.16 (2.04–2.20) | 38.8 (38.2–38.9) | **18× faster** (18×–19×) |
| ooxml | 1.71 (1.69–1.72) | 45.7 (45.4–45.8) | **27× faster** (27×–27×) |
| zip | 0.56 (0.56–0.59) | 12.0 (12.0–12.0) | **21× faster** (20×–21×) |
| tar-gzip | 0.88 (0.86–0.88) | 8.41 (8.38–8.41) | **9.6× faster** (9.5×–9.7×) |
| tar | 2.70 (2.68–2.74) | 56.1 (56.0–56.5) | **21× faster** (20×–21×) |
| bzip2 | 0.66 (0.65–0.66) | 0.29 (0.29–0.30) | **2.2× slower** (2.2×–2.3× slower) |
| mail | 0.24 (0.24–0.24) | 12.3 (12.2–12.4) | **51× faster** (50×–51×) |
| system | 7.09 (6.96–7.18) | 99.0 (97.9–99.2) | **14× faster** (14×–14×) |

### arm64 (aarch64): one thread

Neoverse-N2, 4 processors, 15.6 GiB, virtual machine (hypervisor not reported), GitHub runner ubuntu24-arm64 20261122.193.1, one runner per shard of kinds (3 runners).

![Throughput per kind on arm64 (aarch64), ClamAV clamscan and Debar, one thread](charts/aarch64.svg)

| Kind | ClamAV clamscan, MiB/s | Debar, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 6.69 (6.13–6.89) | 42.2 (41.3–42.3) | **6.3× faster** (6.1×–6.7×) |
| html | 2.87 (2.72–2.99) | 18.3 (18.1–18.5) | **6.4× faster** (6.2×–6.7×) |
| pdf | 0.62 (0.59–0.63) | 14.9 (14.4–15.0) | **24× faster** (24×–24×) |
| ole2 | 1.62 (1.59–1.64) | 45.9 (45.1–46.4) | **28× faster** (28×–28×) |
| gzip | 1.14 (1.10–1.16) | 13.6 (13.5–13.9) | **12× faster** (12×–12×) |
| ooxml | 0.59 (0.59–0.62) | 15.9 (15.7–16.1) | **26× faster** (26×–27×) |
| zip | 0.30 (0.30–0.31) | 6.44 (6.35–6.51) | **21× faster** (21×–21×) |
| tar-gzip | 0.27 (0.27–0.28) | 3.14 (3.13–3.15) | **11× faster** (11×–12×) |
| tar | 0.87 (0.84–0.90) | 19.7 (19.6–19.8) | **23× faster** (22×–23×) |
| bzip2 | 0.21 (0.20–0.21) | 0.11 (0.10–0.11) | **2.0× slower** (1.9×–2.0× slower) |
| mail | 0.13 (0.13–0.13) | 5.89 (5.88–5.98) | **46× faster** (45×–46×) |
| system | 2.23 (2.23–2.31) | 35.1 (33.9–35.5) | **15× faster** (15×–16×) |

### arm64 (aarch64): 4 threads, clamd against `debar measure-scan --threads 4`

| Kind | ClamAV clamd, MiB/s | Debar `--threads 4`, MiB/s | Debar against ClamAV |
| --- | ---: | ---: | ---: |
| text | 19.0 (18.7–19.4) | 160 (159–162) | **8.5× faster** (8.3×–8.5×) |
| html | 8.15 (8.00–8.34) | 68.4 (68.3–69.3) | **8.4× faster** (8.3×–8.6×) |
| pdf | 1.66 (1.63–1.76) | 52.5 (51.4–54.2) | **31× faster** (31×–32×) |
| ole2 | 4.37 (4.17–4.50) | 171 (169–172) | **39× faster** (38×–41×) |
| gzip | 1.53 (1.52–1.53) | 53.2 (52.7–53.4) | **35× faster** (34×–35×) |
| ooxml | 1.72 (1.71–1.75) | 59.7 (59.7–59.8) | **35× faster** (34×–35×) |
| zip | 0.85 (0.85–0.86) | 22.3 (22.2–22.4) | **26× faster** (26×–26×) |
| tar-gzip | 0.79 (0.76–0.79) | 9.31 (9.21–9.37) | **12× faster** (12×–12×) |
| tar | 2.41 (2.29–2.51) | 72.1 (70.4–72.2) | **30× faster** (29×–31×) |
| bzip2 | 0.60 (0.60–0.61) | 0.34 (0.34–0.34) | **1.8× slower** (1.8×–1.8× slower) |
| mail | 0.38 (0.37–0.38) | 21.8 (21.6–21.9) | **58× faster** (57×–58×) |
| system | 6.27 (5.85–6.34) | 129 (126–130) | **21× faster** (20×–22×) |

## Reproduce a comparison

Every input of the results above is pinned:

- Race code: [debar-benchmarks](https://github.com/debar-security/debar-benchmarks) at [5f6eb3e](https://github.com/debar-security/debar-benchmarks/tree/5f6eb3e6407277f936594c6b58f23fb2751676c3)
- Debar: [debar](https://github.com/debar-security/debar) at [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493), built in [`ghcr.io/debar-security/debar-toolchain@sha256:0fb34cb2b3c52959679c78dadef4d3365f70c3fc7e79fc0d037b371ea0129f0e`](https://github.com/orgs/debar-security/packages/container/package/debar-toolchain)
- ClamAV and its databases: [`ghcr.io/debar-security/debar-clamav-observer@sha256:6d0689f9ad6d5f1fcc727537cc1ec9beb53bc86cf1bfd22454ed598b2691c0eb`](https://github.com/orgs/debar-security/packages/container/package/debar-clamav-observer), from [debar-clamav-harness](https://github.com/debar-security/debar-clamav-harness) at [95cf2a3](https://github.com/debar-security/debar-clamav-harness/tree/95cf2a324f9bcb4ce6ee230fe2c28bf3b60ef263), which also holds the positive control
- Corpus: [debar-speed-corpus](https://github.com/debar-security/debar-speed-corpus) release [v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1)
- Results file: [`results/2026-11-30-46453494128.json`](results/2026-11-30-46453494128.json), run [46453494128](https://github.com/debar-security/debar-benchmarks/actions/runs/46453494128)

Locally, with git, Python 3 and Docker (the corpus needs Python 3.12):

```sh
git clone https://github.com/debar-security/debar-benchmarks.git && cd debar-benchmarks
race/reproduce results/2026-11-30-46453494128.json ../reproduce-work
```

A quick check on a subset: `KINDS=text,pdf ROUNDS=1 SCAN_SECONDS=2 THREADS=0 race/reproduce results/2026-11-30-46453494128.json ../reproduce-work`.

On GitHub's runners, from a fork of this repository:

```sh
gh workflow run reproduce.yml -R YOUR_ACCOUNT/debar-benchmarks -f results-file=results/2026-11-30-46453494128.json -f runner=ubuntu-24.04
gh workflow run speed-race.yml -R YOUR_ACCOUNT/debar-benchmarks -f debar-ref=f54e11e73557f958b83835a2bb05b3e508fc0493 \
  -f harness-ref=95cf2a324f9bcb4ce6ee230fe2c28bf3b60ef263 -f corpus=v1 -f publish=false
```

What the script does, step by step: [PERFORMANCE.md](PERFORMANCE.md#reproduce-a-comparison).

## Other scanners

A speed ratio is only honest between scanners that run the same signatures and find the same detections, so only ClamAV is raced. Why YARA, YARA-X and commercial engines are not: [PERFORMANCE.md](PERFORMANCE.md#market-alternatives).

## Licence

The code here is under the Mozilla Public License 2.0. The results files are data from the runs they name.
