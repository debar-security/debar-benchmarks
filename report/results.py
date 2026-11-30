"""Turn one race's raw output into the results JSON this repository keeps.

  results.py collect RESULTS_DIRECTORY KINDS_FILE OUT.json
      one shard's race output (machine.txt, files.tsv, *.tsv) as JSON: the kinds one runner raced
  results.py assemble OUT.json SHARD.json... (environment: RUN_URL, RUN_DATE,
      CORPUS_COMMIT, CORPUS_SHA256SUMS_SHA256, and GitHub's GITHUB_SERVER_URL, GITHUB_REPOSITORY,
      GITHUB_REPOSITORY_OWNER)
      the run's record: every shard, grouped by architecture, and the provenance they share

A results file is written once and never rewritten.
"""

import csv
import json
import os
import sys
from pathlib import Path

SCHEMA = 2
SHARED_PROVENANCE = {
    "race commit": "race_commit",
    "harness commit": "harness_commit",
    "Debar commit": "debar_commit",
    "Debar built in": "debar_toolchain_image",
    "observer image": "observer_image",
    "corpus": "corpus",
}


def main():
    if len(sys.argv) >= 5 and sys.argv[1] == "collect":
        collect(Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]))
    elif len(sys.argv) >= 4 and sys.argv[1] == "assemble":
        assemble(Path(sys.argv[2]), [Path(path) for path in sys.argv[3:]])
    else:
        raise SystemExit(__doc__)


def collect(results, kinds_file, out):
    machine = read_machine(results / "machine.txt")
    kinds = read_kinds(kinds_file)
    files = {row["kind"]: row for row in read_tsv(results / "files.tsv")}
    record = {
        "architecture": machine["architecture"],
        "shard": kinds[0][3],
        "machine": machine,
        "kinds": [
            {
                "kind": kind,
                "holds": holds,
                "source": source,
                "files": int(files[kind]["files"]),
                "bytes": int(files[kind]["bytes"]),
                "smallest_bytes": int(files[kind]["smallest"]),
                "largest_bytes": int(files[kind]["largest"]),
            }
            for kind, holds, source, _ in kinds
        ],
        "detection_check": (results / "detections.txt").read_text(encoding="utf-8").strip(),
        "single_thread": timings(results / "loads.tsv", results / "rounds.tsv", 1),
        "threaded": None,
    }
    if (results / "threaded-rounds.tsv").exists():
        record["threaded"] = timings(
            results / "threaded-loads.tsv", results / "threaded-rounds.tsv", int(machine["race threads"])
        )
    out.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def read_machine(path):
    machine = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        key, separator, value = line.partition(": ")
        if separator:
            machine[key] = value.strip()
    return machine


def read_kinds(path):
    kinds = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line:
            kind, holds, source, shard = line.split("\t")
            kinds.append((kind, holds, source, shard))
    return kinds


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as table:
        return list(csv.DictReader(table, delimiter="\t"))


def timings(loads, rounds, threads):
    return {
        "threads": threads,
        "loads": [
            {"round": int(row["round"]), "scanner": row["scanner"], "seconds": float(row["load_seconds"])}
            for row in read_tsv(loads)
        ],
        "rounds": [
            {
                "round": int(row["round"]),
                "kind": row["kind"],
                "scanner": row["scanner"],
                "copies": int(row["copies"]),
                "bytes_per_copy": int(row["bytes_per_copy"]),
                "seconds": float(row["total_seconds"]),
            }
            for row in read_tsv(rounds)
        ],
    }


def repositories():
    server = os.environ["GITHUB_SERVER_URL"]
    owner = os.environ["GITHUB_REPOSITORY_OWNER"]
    return {
        "race": f"{server}/{os.environ['GITHUB_REPOSITORY']}",
        "debar": f"{server}/{owner}/debar",
        "harness": f"{server}/{owner}/debar-clamav-harness",
        "corpus": f"{server}/{owner}/debar-speed-corpus",
    }


def assemble(out, shard_files):
    shards = [json.loads(path.read_text(encoding="utf-8")) for path in shard_files]
    provenance = {}
    for machine_key, field in SHARED_PROVENANCE.items():
        values = {shard["machine"][machine_key] for shard in shards}
        if len(values) != 1:
            raise SystemExit(f"the architectures disagree on {machine_key}: {sorted(values)}")
        provenance[field] = values.pop()
    record = {
        "schema": SCHEMA,
        "date": os.environ["RUN_DATE"],
        "run_url": os.environ["RUN_URL"],
        **provenance,
        "corpus_commit": os.environ.get("CORPUS_COMMIT") or None,
        "corpus_sha256sums_sha256": os.environ.get("CORPUS_SHA256SUMS_SHA256") or None,
        "corpus_fetcher_commit": (os.environ.get("CORPUS_FETCHER_COMMIT") or None) if os.environ.get("CORPUS_COMMIT") else None,
        "repositories": repositories(),
        "architectures": [
            {
                "architecture": name,
                "shards": sorted(
                    (shard for shard in shards if shard["architecture"] == name), key=lambda shard: shard["shard"]
                ),
            }
            for name in sorted({shard["architecture"] for shard in shards}, reverse=True)
        ],
    }
    if out.exists():
        raise SystemExit(f"{out} exists, and a results file is never rewritten")
    out.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
