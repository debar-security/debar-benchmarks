# Debar benchmarks: the detail

[Back to the summary](README.md).

## Latest run, 2026-11-30

### Provenance

| What | Exactly |
| --- | --- |
| Race code | [5f6eb3e](https://github.com/debar-security/debar-benchmarks/tree/5f6eb3e6407277f936594c6b58f23fb2751676c3) |
| Debar | [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493), built in `ghcr.io/debar-security/debar-toolchain@sha256:0fb34cb2b3c52959679c78dadef4d3365f70c3fc7e79fc0d037b371ea0129f0e` |
| ClamAV (observer image) | `ghcr.io/debar-security/debar-clamav-observer@sha256:6d0689f9ad6d5f1fcc727537cc1ec9beb53bc86cf1bfd22454ed598b2691c0eb`, [package](https://github.com/debar-security/debar-clamav-harness/pkgs/container/debar-clamav-observer), [built from](https://github.com/debar-security/debar-clamav-harness/blob/95cf2a324f9bcb4ce6ee230fe2c28bf3b60ef263/observer/Dockerfile) |
| ClamAV version and databases | ClamAV 1.5.4/28165/Mon Oct 26 06:27:07 2026; bytecode.cvd version 339, 80 signatures, built 11 Sep 2025 08-29 -0400; daily.cvd version 28165, 355788 signatures, built 26 Oct 2026 06-27 +0000; main.cvd version 63, 3287027 signatures, built 16 Dec 2025 23-18 +0000 |
| Positive control | [harness fixtures at 95cf2a3](https://github.com/debar-security/debar-clamav-harness/tree/95cf2a324f9bcb4ce6ee230fe2c28bf3b60ef263/fixtures) |
| Corpus | [debar-speed-corpus v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1) ([source at 71265e6](https://github.com/debar-security/debar-speed-corpus/tree/71265e64cc74ff66b799aa4d05fac4ae02be53bc), [SHA256SUMS](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/SHA256SUMS), sha256 `cfc54730f9b8afbe7dfd5f0212bbd2ff70b696d934570ac868852384a79ebcc3`, fetched with [`corpus.py` at 0d80dcc](https://github.com/debar-security/debar-speed-corpus/blob/0d80dcc33b10a9ce6ed8ee6d3a4ac54ea65d6ccc/corpus.py)) |
| Run | [https://github.com/debar-security/debar-benchmarks/actions/runs/46453494128](https://github.com/debar-security/debar-benchmarks/actions/runs/46453494128) |
| Date | 2026-11-30 |
| Results file | [results/2026-11-30-46453494128.json](results/2026-11-30-46453494128.json) |
| Observer image digest | `sha256:6d0689f9ad6d5f1fcc727537cc1ec9beb53bc86cf1bfd22454ed598b2691c0eb` |

### Machine configurations

| | x86_64: bzip2 | x86_64: zip, mail | x86_64: text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system | arm64 (aarch64): bzip2 | arm64 (aarch64): zip, mail | arm64 (aarch64): text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system |
| --- | --- | --- | --- | --- | --- | --- |
| Processor | Intel(R) Xeon(R) 6975P-C | Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz | AMD EPYC 9V74 80-Core Processor | Neoverse-N2 | Neoverse-N2 | Neoverse-N2 |
| Vendor | GenuineIntel | GenuineIntel | AuthenticAMD | ARM | ARM | ARM |
| Processors (nproc) | 4 | 4 | 4 | 4 | 4 | 4 |
| Cores per socket | 2 | 2 | 2 | not reported | not reported | not reported |
| Threads per core | 2 | 2 | 2 | 1 | 1 | 1 |
| Sockets | 1 | 1 | 1 | - | - | - |
| Maximum clock, MHz | not reported | 2800.0000 | not reported | not reported | not reported | not reported |
| BogoMIPS | 5400.00 | 5586.87 | 5192.27 | 2000.00 | 2000.00 | 2000.00 |
| Memory | 15.3 GiB | 15.6 GiB | 15.6 GiB | 15.6 GiB | 15.6 GiB | 15.6 GiB |
| Hypervisor | KVM | Microsoft | Microsoft | not reported | not reported | not reported |
| Virtualisation | full | full | full | not reported | not reported | not reported |
| Kernel | 7.0.0-1018-aws | 7.0.0-1020-azure | 7.0.0-1020-azure | 7.0.0-1020-azure | 7.0.0-1020-azure | 7.0.0-1020-azure |
| Runner image | ubuntu24 20261122.23.1 | ubuntu24 20261122.23.1 | ubuntu24 20261122.23.1 | ubuntu24-arm64 20261122.193.1 | ubuntu24-arm64 20261122.193.1 | ubuntu24-arm64 20261122.193.1 |
| Host operating system | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS | Ubuntu 24.04.5 LTS |
| Container operating system | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) | Debian GNU/Linux 13 (trixie) |
| Docker | 28.0.4 | 28.0.4 | 28.0.4 | 28.0.4 | 28.0.4 | 28.0.4 |
| Work directory filesystem (corpus, image, databases) | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs |
| ClamAV temporary files filesystem | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs | tmpfs |
| Load average at start | 1.48 0.82 0.34 1/309 137 | 0.82 0.56 0.28 1/282 179 | 1.51 0.85 0.34 1/295 166 | 1.52 0.71 0.27 1/272 146 | 0.91 0.57 0.28 1/285 170 | 1.16 0.76 0.33 1/270 168 |
| Load average at end | 2.25 3.08 3.12 1/301 7919 | 3.47 3.13 3.04 1/278 611975 | 3.33 3.15 3.01 1/278 114794 | 2.10 2.99 3.02 1/274 8270 | 3.41 3.16 2.96 1/291 611619 | 3.29 3.09 2.95 1/275 115496 |

### Test cases

Corpus: [debar-speed-corpus v1](https://github.com/debar-security/debar-speed-corpus/releases/tag/v1) ([source at 71265e6](https://github.com/debar-security/debar-speed-corpus/tree/71265e64cc74ff66b799aa4d05fac4ae02be53bc), [SHA256SUMS](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/SHA256SUMS), sha256 `cfc54730f9b8afbe7dfd5f0212bbd2ff70b696d934570ac868852384a79ebcc3`, fetched with [`corpus.py` at 0d80dcc](https://github.com/debar-security/debar-speed-corpus/blob/0d80dcc33b10a9ce6ed8ee6d3a4ac54ea65d6ccc/corpus.py)).

Files as scanned on x86_64:

| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| bzip2 | upstream source tarballs, .orig.tar.bz2 | Debian 13 trixie (licence `debian-main`) | 206 | 128.4 MiB | 1.3 KiB | 5.8 MiB | [bzip2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/bzip2.tsv) |
| zip | ZIP archives (Deflate) of office documents and PDFs | NapierOne (licence `napierone-ogl`) | 98 | 129.5 MiB | 25.6 KiB | 6.2 MiB | [zip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/zip.tsv) |
| mail | single email messages, RFC 822, no attachments | Enron email corpus (licence `enron-cmu`), built from source | 50410 | 128.0 MiB | 418 B | 251.4 KiB | [mail.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/mail.tsv) |
| text | plain-text documents | govdocs1 (licence `govdocs1`) | 579 | 130.4 MiB | 25 B | 6.0 MiB | [text.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/text.tsv) |
| html | web pages | govdocs1 (licence `govdocs1`) | 2551 | 128.4 MiB | 97 B | 5.4 MiB | [html.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/html.tsv) |
| pdf | PDF documents | govdocs1 (licence `govdocs1`) | 247 | 129.0 MiB | 2.2 KiB | 6.0 MiB | [pdf.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/pdf.tsv) |
| ole2 | Word, Excel and PowerPoint 97-2003 documents | govdocs1 (licence `govdocs1`) | 299 | 128.0 MiB | 9.5 KiB | 6.3 MiB | [ole2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ole2.tsv) |
| gzip | gzip files as found on the web | govdocs1 (licence `govdocs1`) | 285 | 128.5 MiB | 1.4 KiB | 6.0 MiB | [gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/gzip.tsv) |
| ooxml | Word, Excel and PowerPoint 2007+ documents | NapierOne (licence `napierone-ogl`) | 217 | 128.1 MiB | 10.1 KiB | 6.4 MiB | [ooxml.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ooxml.tsv) |
| tar-gzip | upstream source tarballs, .orig.tar.gz | Debian 13 trixie (licence `debian-main`) | 397 | 128.4 MiB | 2.6 KiB | 4.8 MiB | [tar-gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar-gzip.tsv) |
| tar | upstream source tarballs, decompressed | Debian 13 trixie (licence `debian-main`) | 178 | 131.3 MiB | 8.0 KiB | 6.2 MiB | [tar.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar.tsv) |
| system | regular files under /usr of buildpack-deps:trixie, linux/amd64, the same files on every architecture | buildpack-deps:trixie (licence `debian-binaries`), built from source | 4108 | 128.0 MiB | 7 B | 4.7 MiB | [system.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/system.tsv) |

Files as scanned on arm64 (aarch64):

| Kind | What it holds | Source | Files | Total | Smallest | Largest | Manifest |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| bzip2 | upstream source tarballs, .orig.tar.bz2 | Debian 13 trixie (licence `debian-main`) | 206 | 128.4 MiB | 1.3 KiB | 5.8 MiB | [bzip2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/bzip2.tsv) |
| zip | ZIP archives (Deflate) of office documents and PDFs | NapierOne (licence `napierone-ogl`) | 98 | 129.5 MiB | 25.6 KiB | 6.2 MiB | [zip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/zip.tsv) |
| mail | single email messages, RFC 822, no attachments | Enron email corpus (licence `enron-cmu`), built from source | 50410 | 128.0 MiB | 418 B | 251.4 KiB | [mail.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/mail.tsv) |
| text | plain-text documents | govdocs1 (licence `govdocs1`) | 579 | 130.4 MiB | 25 B | 6.0 MiB | [text.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/text.tsv) |
| html | web pages | govdocs1 (licence `govdocs1`) | 2551 | 128.4 MiB | 97 B | 5.4 MiB | [html.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/html.tsv) |
| pdf | PDF documents | govdocs1 (licence `govdocs1`) | 247 | 129.0 MiB | 2.2 KiB | 6.0 MiB | [pdf.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/pdf.tsv) |
| ole2 | Word, Excel and PowerPoint 97-2003 documents | govdocs1 (licence `govdocs1`) | 299 | 128.0 MiB | 9.5 KiB | 6.3 MiB | [ole2.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ole2.tsv) |
| gzip | gzip files as found on the web | govdocs1 (licence `govdocs1`) | 285 | 128.5 MiB | 1.4 KiB | 6.0 MiB | [gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/gzip.tsv) |
| ooxml | Word, Excel and PowerPoint 2007+ documents | NapierOne (licence `napierone-ogl`) | 217 | 128.1 MiB | 10.1 KiB | 6.4 MiB | [ooxml.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/ooxml.tsv) |
| tar-gzip | upstream source tarballs, .orig.tar.gz | Debian 13 trixie (licence `debian-main`) | 397 | 128.4 MiB | 2.6 KiB | 4.8 MiB | [tar-gzip.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar-gzip.tsv) |
| tar | upstream source tarballs, decompressed | Debian 13 trixie (licence `debian-main`) | 178 | 131.3 MiB | 8.0 KiB | 6.2 MiB | [tar.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/tar.tsv) |
| system | regular files under /usr of buildpack-deps:trixie, linux/amd64, the same files on every architecture | buildpack-deps:trixie (licence `debian-binaries`), built from source | 4108 | 128.0 MiB | 7 B | 4.7 MiB | [system.tsv](https://github.com/debar-security/debar-speed-corpus/releases/download/v1/system.tsv) |

Each source's licence, and why `mail` and `system` are built from their sources rather than redistributed: [the corpus README at 71265e6](https://github.com/debar-security/debar-speed-corpus/blob/71265e64cc74ff66b799aa4d05fac4ae02be53bc/README.md#sources-and-licences).

Both scanners also scan a positive control, files that the databases detect, so a check that both found nothing proves nothing is impossible. Detection check, on each runner:

- x86_64, bzip2: 238 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- x86_64, zip, mail: 50540 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 26 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- x86_64, text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: 8893 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), bzip2: 238 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), zip, mail: 50540 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 26 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.
- arm64 (aarch64), text, html, pdf, ole2, gzip, ooxml, tar-gzip, tar, system: 8893 files scanned with every match on both sides, 0 with different detections; 24 of 32 positive-control files detected by both, 25 detection names in all.
Scanned as the race times them, stopping at the first detection, both scanners found the same 24 positive-control files detected.

#### Command lines

Race code: [5f6eb3e](https://github.com/debar-security/debar-benchmarks/tree/5f6eb3e6407277f936594c6b58f23fb2751676c3/race). ClamAV's engine switch file, beside its databases: `ARCHIVE:0x40018E DOCUMENT:0x7DD MAIL:0x1` ([parsers-debar-has.cfg](https://github.com/debar-security/debar-benchmarks/blob/5f6eb3e6407277f936594c6b58f23fb2751676c3/race/parsers-debar-has.cfg)).

```sh
# ClamAV, one thread: the reference options, then the kind's folder named COPIES times
clamscan --disable-cache --bytecode=no --heuristic-alerts=no --scan-pe=no --scan-elf=no --scan-swf=no --scan-xmldocs=no --scan-hwp3=no --scan-onenote=no --scan-image=no --scan-image-fuzzy-hash=no --max-embeddedpe=1 --max-filesize=100M --max-scansize=400M --max-files=10000 --max-recursion=17 --max-scantime=120000 --tempdir=/tmp/reference-temporary-files -r -d DATABASES FOLDER ...
# Debar, one thread: its defaults, the same limits
debar measure-scan --image IMAGE FOLDER ...
# ClamAV, 4 threads: clamd with this configuration, then one MULTISCAN of a folder of COPIES hard-linked copies
#   Foreground yes MaxThreads 4 DisableCache yes Bytecode no HeuristicAlerts no ScanPE no ScanELF no ScanSWF no ScanXMLDOCS no ScanHWP3 no ScanOneNote no ScanImage no ScanImageFuzzyHash no MaxEmbeddedPE 1 MaxFileSize 100M MaxScanSize 400M MaxFiles 10000 MaxRecursion 17 MaxScanTime 120000
clamdscan --multiscan --no-summary FARM
# Debar, 4 threads
debar measure-scan --image IMAGE --threads 4 FARM
```

### Numbers

Median of the rounds, lowest and highest round in brackets. MiB/s is higher-is-better.

#### x86_64, one thread

![Throughput per kind on x86_64](charts/x86_64.svg)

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

#### x86_64, 4 threads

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

<details><summary>Every round, x86_64</summary>

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 6.645 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamscan | 1 | 134630997 | 455.036 |
| 1 | bzip2 | Debar | 1 | 134630997 | 1125.381 |
| 2 | bzip2 | Debar | 1 | 134630997 | 1118.950 |
| 2 | bzip2 | ClamAV clamscan | 1 | 134630997 | 461.632 |
| 3 | bzip2 | ClamAV clamscan | 1 | 134630997 | 456.704 |
| 3 | bzip2 | Debar | 1 | 134630997 | 1122.549 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 8.136 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamscan | 1 | 135809906 | 449.480 |
| 1 | zip | Debar | 1 | 135809906 | 23.186 |
| 1 | mail | ClamAV clamscan | 1 | 134218107 | 990.577 |
| 1 | mail | Debar | 1 | 134218107 | 23.163 |
| 2 | zip | Debar | 1 | 135809906 | 22.941 |
| 2 | zip | ClamAV clamscan | 1 | 135809906 | 450.720 |
| 2 | mail | Debar | 1 | 134218107 | 23.273 |
| 2 | mail | ClamAV clamscan | 1 | 134218107 | 1002.184 |
| 3 | zip | ClamAV clamscan | 1 | 135809906 | 453.316 |
| 3 | zip | Debar | 1 | 135809906 | 23.034 |
| 3 | mail | ClamAV clamscan | 1 | 134218107 | 1010.671 |
| 3 | mail | Debar | 1 | 134218107 | 23.095 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.142 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamscan | 1 | 136714813 | 23.257 |
| 1 | text | Debar | 4 | 136714813 | 12.534 |
| 1 | html | ClamAV clamscan | 1 | 134606187 | 39.178 |
| 1 | html | Debar | 2 | 134606187 | 12.176 |
| 1 | pdf | ClamAV clamscan | 1 | 135291123 | 157.303 |
| 1 | pdf | Debar | 2 | 135291123 | 16.981 |
| 1 | ole2 | ClamAV clamscan | 1 | 134239741 | 66.360 |
| 1 | ole2 | Debar | 4 | 134239741 | 11.560 |
| 1 | gzip | ClamAV clamscan | 1 | 134734357 | 89.736 |
| 1 | gzip | Debar | 2 | 134734357 | 18.903 |
| 1 | ooxml | ClamAV clamscan | 1 | 134306773 | 175.361 |
| 1 | ooxml | Debar | 2 | 134306773 | 15.630 |
| 1 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 339.893 |
| 1 | tar-gzip | Debar | 1 | 134639571 | 36.950 |
| 1 | tar | ClamAV clamscan | 1 | 137692672 | 113.274 |
| 1 | tar | Debar | 2 | 137692672 | 12.914 |
| 1 | system | ClamAV clamscan | 1 | 134267211 | 47.335 |
| 1 | system | Debar | 3 | 134267211 | 10.526 |
| 2 | text | Debar | 4 | 136714813 | 12.652 |
| 2 | text | ClamAV clamscan | 1 | 136714813 | 23.293 |
| 2 | html | Debar | 2 | 134606187 | 12.690 |
| 2 | html | ClamAV clamscan | 1 | 134606187 | 43.619 |
| 2 | pdf | Debar | 2 | 135291123 | 17.209 |
| 2 | pdf | ClamAV clamscan | 1 | 135291123 | 173.127 |
| 2 | ole2 | Debar | 4 | 134239741 | 11.763 |
| 2 | ole2 | ClamAV clamscan | 1 | 134239741 | 67.806 |
| 2 | gzip | Debar | 2 | 134734357 | 18.697 |
| 2 | gzip | ClamAV clamscan | 1 | 134734357 | 93.647 |
| 2 | ooxml | Debar | 2 | 134306773 | 15.652 |
| 2 | ooxml | ClamAV clamscan | 1 | 134306773 | 182.467 |
| 2 | tar-gzip | Debar | 1 | 134639571 | 36.963 |
| 2 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 346.001 |
| 2 | tar | Debar | 2 | 137692672 | 12.978 |
| 2 | tar | ClamAV clamscan | 1 | 137692672 | 115.120 |
| 2 | system | Debar | 3 | 134267211 | 11.292 |
| 2 | system | ClamAV clamscan | 1 | 134267211 | 51.187 |
| 3 | text | ClamAV clamscan | 1 | 136714813 | 23.552 |
| 3 | text | Debar | 4 | 136714813 | 12.704 |
| 3 | html | ClamAV clamscan | 1 | 134606187 | 37.102 |
| 3 | html | Debar | 2 | 134606187 | 12.440 |
| 3 | pdf | ClamAV clamscan | 1 | 135291123 | 165.642 |
| 3 | pdf | Debar | 2 | 135291123 | 17.148 |
| 3 | ole2 | ClamAV clamscan | 1 | 134239741 | 70.939 |
| 3 | ole2 | Debar | 4 | 134239741 | 11.532 |
| 3 | gzip | ClamAV clamscan | 1 | 134734357 | 94.388 |
| 3 | gzip | Debar | 2 | 134734357 | 19.165 |
| 3 | ooxml | ClamAV clamscan | 1 | 134306773 | 177.150 |
| 3 | ooxml | Debar | 2 | 134306773 | 15.536 |
| 3 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 337.083 |
| 3 | tar-gzip | Debar | 1 | 134639571 | 37.249 |
| 3 | tar | ClamAV clamscan | 1 | 137692672 | 120.004 |
| 3 | tar | Debar | 2 | 137692672 | 12.991 |
| 3 | system | ClamAV clamscan | 1 | 134267211 | 53.841 |
| 3 | system | Debar | 3 | 134267211 | 10.993 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.003 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamd | 1 | 134630997 | 198.462 |
| 1 | bzip2 | Debar | 1 | 134630997 | 436.113 |
| 2 | bzip2 | Debar | 1 | 134630997 | 436.654 |
| 2 | bzip2 | ClamAV clamd | 1 | 134630997 | 193.110 |
| 3 | bzip2 | ClamAV clamd | 1 | 134630997 | 193.190 |
| 3 | bzip2 | Debar | 1 | 134630997 | 431.709 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamd | 1 | 135809906 | 218.474 |
| 1 | zip | Debar | 1 | 135809906 | 10.814 |
| 1 | mail | ClamAV clamd | 1 | 134218107 | 525.619 |
| 1 | mail | Debar | 2 | 134218107 | 20.913 |
| 2 | zip | Debar | 1 | 135809906 | 10.818 |
| 2 | zip | ClamAV clamd | 1 | 135809906 | 230.905 |
| 2 | mail | Debar | 2 | 134218107 | 20.818 |
| 2 | mail | ClamAV clamd | 1 | 134218107 | 527.087 |
| 3 | zip | ClamAV clamd | 1 | 135809906 | 231.971 |
| 3 | zip | Debar | 1 | 135809906 | 10.834 |
| 3 | mail | ClamAV clamd | 1 | 134218107 | 530.562 |
| 3 | mail | Debar | 2 | 134218107 | 20.703 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamd | 2 | 136714813 | 13.270 |
| 1 | text | Debar | 9 | 136714813 | 10.424 |
| 1 | html | ClamAV clamd | 1 | 134606187 | 12.541 |
| 1 | html | Debar | 5 | 134606187 | 11.484 |
| 1 | pdf | ClamAV clamd | 1 | 135291123 | 66.386 |
| 1 | pdf | Debar | 4 | 135291123 | 12.051 |
| 1 | ole2 | ClamAV clamd | 1 | 134239741 | 25.222 |
| 1 | ole2 | Debar | 11 | 134239741 | 10.754 |
| 1 | gzip | ClamAV clamd | 1 | 134734357 | 59.460 |
| 1 | gzip | Debar | 3 | 134734357 | 9.936 |
| 1 | ooxml | ClamAV clamd | 1 | 134306773 | 75.013 |
| 1 | ooxml | Debar | 4 | 134306773 | 11.206 |
| 1 | tar-gzip | ClamAV clamd | 1 | 134639571 | 145.954 |
| 1 | tar-gzip | Debar | 1 | 134639571 | 15.277 |
| 1 | tar | ClamAV clamd | 1 | 137692672 | 49.059 |
| 1 | tar | Debar | 5 | 137692672 | 11.721 |
| 1 | system | ClamAV clamd | 1 | 134267211 | 18.393 |
| 1 | system | Debar | 8 | 134267211 | 10.464 |
| 2 | text | Debar | 9 | 136714813 | 10.548 |
| 2 | text | ClamAV clamd | 2 | 136714813 | 13.975 |
| 2 | html | Debar | 5 | 134606187 | 11.665 |
| 2 | html | ClamAV clamd | 1 | 134606187 | 13.374 |
| 2 | pdf | Debar | 4 | 135291123 | 12.347 |
| 2 | pdf | ClamAV clamd | 1 | 135291123 | 71.324 |
| 2 | ole2 | Debar | 11 | 134239741 | 11.091 |
| 2 | ole2 | ClamAV clamd | 1 | 134239741 | 27.746 |
| 2 | gzip | Debar | 3 | 134734357 | 10.100 |
| 2 | gzip | ClamAV clamd | 1 | 134734357 | 63.086 |
| 2 | ooxml | Debar | 4 | 134306773 | 11.276 |
| 2 | ooxml | ClamAV clamd | 1 | 134306773 | 75.578 |
| 2 | tar-gzip | Debar | 1 | 134639571 | 15.277 |
| 2 | tar-gzip | ClamAV clamd | 1 | 134639571 | 148.708 |
| 2 | tar | Debar | 5 | 137692672 | 11.700 |
| 2 | tar | ClamAV clamd | 1 | 137692672 | 47.867 |
| 2 | system | Debar | 8 | 134267211 | 10.328 |
| 2 | system | ClamAV clamd | 1 | 134267211 | 17.829 |
| 3 | text | ClamAV clamd | 2 | 136714813 | 13.558 |
| 3 | text | Debar | 9 | 136714813 | 10.522 |
| 3 | html | ClamAV clamd | 1 | 134606187 | 12.877 |
| 3 | html | Debar | 5 | 134606187 | 11.564 |
| 3 | pdf | ClamAV clamd | 1 | 135291123 | 68.812 |
| 3 | pdf | Debar | 4 | 135291123 | 12.041 |
| 3 | ole2 | ClamAV clamd | 1 | 134239741 | 25.297 |
| 3 | ole2 | Debar | 11 | 134239741 | 10.925 |
| 3 | gzip | ClamAV clamd | 1 | 134734357 | 58.452 |
| 3 | gzip | Debar | 3 | 134734357 | 9.919 |
| 3 | ooxml | ClamAV clamd | 1 | 134306773 | 74.625 |
| 3 | ooxml | Debar | 4 | 134306773 | 11.200 |
| 3 | tar-gzip | ClamAV clamd | 1 | 134639571 | 145.227 |
| 3 | tar-gzip | Debar | 1 | 134639571 | 15.331 |
| 3 | tar | ClamAV clamd | 1 | 137692672 | 48.685 |
| 3 | tar | Debar | 5 | 137692672 | 11.618 |
| 3 | system | ClamAV clamd | 1 | 134267211 | 18.065 |
| 3 | system | Debar | 8 | 134267211 | 10.351 |

</details>

#### arm64 (aarch64), one thread

![Throughput per kind on arm64 (aarch64)](charts/aarch64.svg)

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

#### arm64 (aarch64), 4 threads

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

<details><summary>Every round, arm64 (aarch64)</summary>

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.250 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamscan | 1 | 134630997 | 634.523 |
| 1 | bzip2 | Debar | 1 | 134630997 | 1244.564 |
| 2 | bzip2 | Debar | 1 | 134630997 | 1158.969 |
| 2 | bzip2 | ClamAV clamscan | 1 | 134630997 | 618.800 |
| 3 | bzip2 | ClamAV clamscan | 1 | 134630997 | 613.422 |
| 3 | bzip2 | Debar | 1 | 134630997 | 1200.185 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 6.908 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamscan | 1 | 135809906 | 438.988 |
| 1 | zip | Debar | 1 | 135809906 | 20.116 |
| 1 | mail | ClamAV clamscan | 1 | 134218107 | 987.673 |
| 1 | mail | Debar | 1 | 134218107 | 21.752 |
| 2 | zip | Debar | 1 | 135809906 | 19.886 |
| 2 | zip | ClamAV clamscan | 1 | 135809906 | 428.385 |
| 2 | mail | Debar | 1 | 134218107 | 21.400 |
| 2 | mail | ClamAV clamscan | 1 | 134218107 | 996.170 |
| 3 | zip | ClamAV clamscan | 1 | 135809906 | 437.033 |
| 3 | zip | Debar | 1 | 135809906 | 20.391 |
| 3 | mail | ClamAV clamscan | 1 | 134218107 | 1015.120 |
| 3 | mail | Debar | 1 | 134218107 | 21.727 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamscan 7.234 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamscan | 1 | 136714813 | 26.731 |
| 1 | text | Debar | 4 | 136714813 | 12.363 |
| 1 | html | ClamAV clamscan | 1 | 134606187 | 51.910 |
| 1 | html | Debar | 2 | 134606187 | 14.015 |
| 1 | pdf | ClamAV clamscan | 1 | 135291123 | 214.603 |
| 1 | pdf | Debar | 2 | 135291123 | 17.248 |
| 1 | ole2 | ClamAV clamscan | 1 | 134239741 | 86.320 |
| 1 | ole2 | Debar | 4 | 134239741 | 11.148 |
| 1 | gzip | ClamAV clamscan | 1 | 134734357 | 119.571 |
| 1 | gzip | Debar | 2 | 134734357 | 18.842 |
| 1 | ooxml | ClamAV clamscan | 1 | 134306773 | 222.526 |
| 1 | ooxml | Debar | 2 | 134306773 | 16.329 |
| 1 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 477.123 |
| 1 | tar-gzip | Debar | 1 | 134639571 | 40.772 |
| 1 | tar | ClamAV clamscan | 1 | 137692672 | 164.471 |
| 1 | tar | Debar | 2 | 137692672 | 13.396 |
| 1 | system | ClamAV clamscan | 1 | 134267211 | 64.638 |
| 1 | system | Debar | 3 | 134267211 | 11.336 |
| 2 | text | Debar | 4 | 136714813 | 12.620 |
| 2 | text | ClamAV clamscan | 1 | 136714813 | 28.515 |
| 2 | html | Debar | 2 | 134606187 | 14.195 |
| 2 | html | ClamAV clamscan | 1 | 134606187 | 54.468 |
| 2 | pdf | Debar | 2 | 135291123 | 17.907 |
| 2 | pdf | ClamAV clamscan | 1 | 135291123 | 225.465 |
| 2 | ole2 | Debar | 4 | 134239741 | 11.358 |
| 2 | ole2 | ClamAV clamscan | 1 | 134239741 | 87.748 |
| 2 | gzip | Debar | 2 | 134734357 | 19.009 |
| 2 | gzip | ClamAV clamscan | 1 | 134734357 | 124.218 |
| 2 | ooxml | Debar | 2 | 134306773 | 15.958 |
| 2 | ooxml | ClamAV clamscan | 1 | 134306773 | 224.146 |
| 2 | tar-gzip | Debar | 1 | 134639571 | 40.987 |
| 2 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 461.570 |
| 2 | tar | Debar | 2 | 137692672 | 13.298 |
| 2 | tar | ClamAV clamscan | 1 | 137692672 | 152.908 |
| 2 | system | Debar | 3 | 134267211 | 10.808 |
| 2 | system | ClamAV clamscan | 1 | 134267211 | 62.600 |
| 3 | text | ClamAV clamscan | 1 | 136714813 | 26.170 |
| 3 | text | Debar | 4 | 136714813 | 12.330 |
| 3 | html | ClamAV clamscan | 1 | 134606187 | 50.211 |
| 3 | html | Debar | 2 | 134606187 | 13.887 |
| 3 | pdf | ClamAV clamscan | 1 | 135291123 | 212.836 |
| 3 | pdf | Debar | 2 | 135291123 | 17.306 |
| 3 | ole2 | ClamAV clamscan | 1 | 134239741 | 85.149 |
| 3 | ole2 | Debar | 4 | 134239741 | 11.046 |
| 3 | gzip | ClamAV clamscan | 1 | 134734357 | 118.361 |
| 3 | gzip | Debar | 2 | 134734357 | 18.453 |
| 3 | ooxml | ClamAV clamscan | 1 | 134306773 | 215.205 |
| 3 | ooxml | Debar | 2 | 134306773 | 16.073 |
| 3 | tar-gzip | ClamAV clamscan | 1 | 134639571 | 475.702 |
| 3 | tar-gzip | Debar | 1 | 134639571 | 40.890 |
| 3 | tar | ClamAV clamscan | 1 | 137692672 | 158.460 |
| 3 | tar | Debar | 2 | 137692672 | 13.340 |
| 3 | system | ClamAV clamscan | 1 | 134267211 | 64.706 |
| 3 | system | Debar | 3 | 134267211 | 10.954 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | bzip2 | ClamAV clamd | 1 | 134630997 | 214.795 |
| 1 | bzip2 | Debar | 1 | 134630997 | 379.638 |
| 2 | bzip2 | Debar | 1 | 134630997 | 373.407 |
| 2 | bzip2 | ClamAV clamd | 1 | 134630997 | 210.681 |
| 3 | bzip2 | ClamAV clamd | 1 | 134630997 | 212.671 |
| 3 | bzip2 | Debar | 1 | 134630997 | 377.214 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | zip | ClamAV clamd | 1 | 135809906 | 150.357 |
| 1 | zip | Debar | 2 | 135809906 | 11.618 |
| 1 | mail | ClamAV clamd | 1 | 134218107 | 336.306 |
| 1 | mail | Debar | 2 | 134218107 | 11.834 |
| 2 | zip | Debar | 2 | 135809906 | 11.680 |
| 2 | zip | ClamAV clamd | 1 | 135809906 | 151.583 |
| 2 | mail | Debar | 2 | 134218107 | 11.747 |
| 2 | mail | ClamAV clamd | 1 | 134218107 | 341.378 |
| 3 | zip | ClamAV clamd | 1 | 135809906 | 152.449 |
| 3 | zip | Debar | 2 | 135809906 | 11.558 |
| 3 | mail | ClamAV clamd | 1 | 134218107 | 337.150 |
| 3 | mail | Debar | 2 | 134218107 | 11.677 |

Median start and database load, over an empty folder, subtracted from every round: ClamAV clamd 0.004 s, Debar 0.001 s.

| Round | Kind | Scanner | Copies | Bytes per copy | Wall seconds |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | text | ClamAV clamd | 2 | 136714813 | 13.924 |
| 1 | text | Debar | 13 | 136714813 | 10.633 |
| 1 | html | ClamAV clamd | 1 | 134606187 | 15.389 |
| 1 | html | Debar | 6 | 134606187 | 11.108 |
| 1 | pdf | ClamAV clamd | 1 | 135291123 | 73.247 |
| 1 | pdf | Debar | 4 | 135291123 | 9.521 |
| 1 | ole2 | ClamAV clamd | 1 | 134239741 | 28.469 |
| 1 | ole2 | Debar | 14 | 134239741 | 10.395 |
| 1 | gzip | ClamAV clamd | 1 | 134734357 | 83.914 |
| 1 | gzip | Debar | 5 | 134734357 | 12.042 |
| 1 | ooxml | ClamAV clamd | 1 | 134306773 | 73.095 |
| 1 | ooxml | Debar | 5 | 134306773 | 10.729 |
| 1 | tar-gzip | ClamAV clamd | 1 | 134639571 | 161.808 |
| 1 | tar-gzip | Debar | 1 | 134639571 | 13.707 |
| 1 | tar | ClamAV clamd | 1 | 137692672 | 52.361 |
| 1 | tar | Debar | 6 | 137692672 | 10.913 |
| 1 | system | ClamAV clamd | 1 | 134267211 | 20.433 |
| 1 | system | Debar | 10 | 134267211 | 9.849 |
| 2 | text | Debar | 13 | 136714813 | 10.491 |
| 2 | text | ClamAV clamd | 2 | 136714813 | 13.411 |
| 2 | html | Debar | 6 | 134606187 | 11.257 |
| 2 | html | ClamAV clamd | 1 | 134606187 | 16.045 |
| 2 | pdf | Debar | 4 | 135291123 | 9.827 |
| 2 | pdf | ClamAV clamd | 1 | 135291123 | 79.223 |
| 2 | ole2 | Debar | 14 | 134239741 | 10.602 |
| 2 | ole2 | ClamAV clamd | 1 | 134239741 | 29.330 |
| 2 | gzip | Debar | 5 | 134734357 | 12.079 |
| 2 | gzip | ClamAV clamd | 1 | 134734357 | 84.656 |
| 2 | ooxml | Debar | 5 | 134306773 | 10.715 |
| 2 | ooxml | ClamAV clamd | 1 | 134306773 | 74.729 |
| 2 | tar-gzip | Debar | 1 | 134639571 | 13.947 |
| 2 | tar-gzip | ClamAV clamd | 1 | 134639571 | 169.410 |
| 2 | tar | Debar | 6 | 137692672 | 10.929 |
| 2 | tar | ClamAV clamd | 1 | 137692672 | 54.468 |
| 2 | system | Debar | 10 | 134267211 | 9.895 |
| 2 | system | ClamAV clamd | 1 | 134267211 | 20.197 |
| 3 | text | ClamAV clamd | 2 | 136714813 | 13.759 |
| 3 | text | Debar | 13 | 136714813 | 10.578 |
| 3 | html | ClamAV clamd | 1 | 134606187 | 15.749 |
| 3 | html | Debar | 6 | 134606187 | 11.287 |
| 3 | pdf | ClamAV clamd | 1 | 135291123 | 77.551 |
| 3 | pdf | Debar | 4 | 135291123 | 10.045 |
| 3 | ole2 | ClamAV clamd | 1 | 134239741 | 30.691 |
| 3 | ole2 | Debar | 14 | 134239741 | 10.468 |
| 3 | gzip | ClamAV clamd | 1 | 134734357 | 83.781 |
| 3 | gzip | Debar | 5 | 134734357 | 12.182 |
| 3 | ooxml | ClamAV clamd | 1 | 134306773 | 74.385 |
| 3 | ooxml | Debar | 5 | 134306773 | 10.725 |
| 3 | tar-gzip | ClamAV clamd | 1 | 134639571 | 162.047 |
| 3 | tar-gzip | Debar | 1 | 134639571 | 13.799 |
| 3 | tar | ClamAV clamd | 1 | 137692672 | 57.259 |
| 3 | tar | Debar | 6 | 137692672 | 11.187 |
| 3 | system | ClamAV clamd | 1 | 134267211 | 21.901 |
| 3 | system | Debar | 10 | 134267211 | 10.145 |

</details>

## Reproduce a comparison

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

`race/reproduce` reads every commit, digest and the corpus from the results file, then:

1. clones the race code, Debar and the harness at the recorded commits;
2. builds Debar's `debar` and `debar-compiler` in the recorded toolchain image (`./in-toolchain cargo build --release --locked`);
3. writes the corpus: the synthetic slices with Debar's `acceptance` crate, or the recorded debar-speed-corpus release, fetched and checked file by file against its manifests and `SHA256SUMS`;
4. builds the positive control with the harness's fixture scripts;
5. runs `race/race`, which starts the recorded observer image with no network and both scanners inside, checks the detections are identical and times the interleaved rounds;
6. writes the machine record and every timing to `WORK_DIRECTORY/output`, and prints its ratios beside the published ones for the same architecture.

A full rerun of the real corpus on one machine takes many hours (the published run splits the kinds over several runners); `KINDS` picks a subset. `OBSERVER_IMAGE` and `DEBAR_TOOLCHAIN_IMAGE` take a copy of the same image under another name. A different machine gives different MiB/s; the ratios are what should agree. The `reproduce.yml` workflow runs the same script on a GitHub runner, and `speed-race.yml` with `publish=false` runs the whole race at the recorded inputs with the race code of the branch it runs on.

## Method

Written for a sceptic. Everything here is in [`race/`](race) and [the workflow](.github/workflows/speed-race.yml); the results file of each run holds every raw timing.

### What is timed

- **Wall time of the scanner's whole process**, from just before it starts to just after it exits, read from bash's `EPOCHREALTIME` (microseconds). For one kind, the scanner is given the kind's folder named many times over (COPIES), enough for several seconds of scanning, so the timer's resolution and process start do not matter.
- **Start and database load are subtracted.** Each round, each scanner also scans an empty folder; the median of those times is subtracted from every timing of that scanner. ClamAV spends about seven seconds loading its databases; Debar maps its compiled image in about a millisecond. Leaving load in would flatter Debar far more than any scan does, so it is taken out.
- **Throughput** is COPIES × the kind's bytes ÷ the remaining seconds, in MiB/s (2²⁰ bytes per second). **Times faster** is Debar's throughput over ClamAV's in the same round, and the published figure is the median of the rounds, with the lowest and highest round beside it.

### Like for like

- **The same signatures.** Both scanners load the same database files, taken from the observer image: ClamAV reads them as shipped; Debar compiles the same files into its image before the race.
- **ClamAV limited to the formats Debar supports today.** ClamAV runs with the parsers Debar lacks turned off, by its options (`--scan-pe=no`, `--scan-elf=no`, `--bytecode=no` and the rest, listed with each run) and an engine switch file beside its databases ([`race/parsers-debar-has.cfg`](race/parsers-debar-has.cfg)). Without this, ClamAV would be doing work Debar does not do, and the ratio would mean nothing.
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

- Executables: PE and ELF parsing, with Authenticode and icon matching (`--scan-pe=no`, `--scan-elf=no`).
- Signature programs, ClamAV's bytecode signatures (`--bytecode=no`).
- Heuristic alerts (`--heuristic-alerts=no`).
- Flash (SWF), XML documents, Hangul Word Processor, OneNote and images, with image fuzzy hashes (`--scan-swf=no`, `--scan-xmldocs=no`, `--scan-hwp3=no`, `--scan-onenote=no`, `--scan-image=no`, `--scan-image-fuzzy-hash=no`).
- ClamAV's archive, document and mail parsers that Debar does not have, turned off by the switch file. Debar's roadmap lists as not yet built: xz, 7z, RAR, CAB, CPIO and other archives; OLE2 macro readers, the XLM listing and decryption; PDF decryption; normalised scripts and `data:` URIs in web pages.

Debar's own roadmap says what each piece is waiting on.

## Market alternatives

A speed ratio is only honest between scanners that run the same signatures and must find the same detections: otherwise the faster scanner may simply be doing less work, or different work. Nothing below is claimed without a measurement in this repository.

| Scanner | Raced here | Why |
| --- | --- | --- |
| ClamAV `clamscan` | Yes, one thread | Debar reads ClamAV's signature databases unchanged, so both do the same work and the race proves they find the same detections. |
| ClamAV `clamd` | Yes, at equal threads, where a run has a threaded section | The same engine as `clamscan`, kept loaded, scanning many files at once: how most servers run ClamAV. Raced against `debar measure-scan --threads N` at the same thread count. |
| YARA, YARA-X | No | They run YARA rules, not ClamAV databases. A rule set and a ClamAV database look for different things in different ways, so a ratio would compare the rules, not the scanners. |
| Commercial engines (for example Microsoft Defender, Sophos, ESET, Kaspersky, Bitdefender) | No | Their signatures are their own and not published, so neither the work done nor the detections can be made equal; their licences may also restrict publishing benchmarks. |

## History

Every run's results file, never rewritten. Debar against ClamAV, medians of one thread.

| Date | Corpus | Debar | Architecture | Ratio per kind |
| --- | --- | --- | --- | --- |
| [2026-11-30](results/2026-11-30-46453494128.json) | v1 | [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493) | x86_64 | text 5.1× faster, html 5.3× faster, pdf 18× faster, ole2 21× faster, gzip 9.1× faster, ooxml 22× faster, zip 19× faster, tar-gzip 9.0× faster, tar 17× faster, bzip2 2.5× slower, mail 43× faster, system 12× faster |
| [2026-11-30](results/2026-11-30-46453494128.json) | v1 | [f54e11e](https://github.com/debar-security/debar/tree/f54e11e73557f958b83835a2bb05b3e508fc0493) | aarch64 | text 6.3× faster, html 6.4× faster, pdf 24× faster, ole2 28× faster, gzip 12× faster, ooxml 26× faster, zip 21× faster, tar-gzip 11× faster, tar 23× faster, bzip2 2.0× slower, mail 46× faster, system 15× faster |
| [2026-11-30](results/2026-11-30-46351687496.json) | synthetic | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) | x86_64 | text 7.4× faster, html 5.2× faster, pdf 45× faster, ole2 13× faster, tar 31× faster, system 10× faster, binary 7.1× faster |
| [2026-11-30](results/2026-11-30-46351687496.json) | synthetic | [11ea816](https://github.com/debar-security/debar/tree/11ea816b352f0e83f97097b5cc5f378c6b891d9e) | aarch64 | text 9.3× faster, html 5.7× faster, pdf 49× faster, ole2 13× faster, tar 35× faster, system 8.7× faster, binary 9.1× faster |
