#!/usr/bin/env python
"""Benchmark Wagtail migration runtime (graph build + schema apply).

Each measurement runs in a *fresh* subprocess against a *fresh* file-based
SQLite database, and times only the migration work (graph build + apply) using
perf_counter *inside* the child, so interpreter startup / app-registry
population are excluded. System checks are skipped to isolate migration cost.

Usage:
    .venv/bin/python bench_migrations.py [reps]   # default reps=5
"""

import json
import os
import statistics
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PY = os.path.join(HERE, ".venv", "bin", "python")
REPS = int(sys.argv[1]) if len(sys.argv) > 1 else 5

# Child program: time graph build and full migrate separately, in one fresh
# process, against the DB pointed to by DATABASE_NAME (a fresh temp file).
CHILD = r"""
import os, time, json
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "wagtail.test.settings")
import django
django.setup()
from django.db import connections
from django.db.migrations.loader import MigrationLoader
from django.core.management import call_command

# 1) Graph build cost (parse all migration modules from disk + build graph).
conn = connections["default"]
t0 = time.perf_counter()
loader = MigrationLoader(conn, ignore_no_migrations=True)
t1 = time.perf_counter()
n_disk = len(loader.disk_migrations)
n_nodes = len(loader.graph.nodes)

# 2) Full apply cost to the (empty) database.
t2 = time.perf_counter()
call_command("migrate", verbosity=0, skip_checks=True, interactive=False)
t3 = time.perf_counter()

print(json.dumps({
    "graph_build": t1 - t0,
    "apply_total": t3 - t2,
    "n_disk": n_disk,
    "n_nodes": n_nodes,
}))
"""


def one_rep():
    fd, db = tempfile.mkstemp(suffix=".sqlite3")
    os.close(fd)
    os.unlink(db)  # ensure migrate creates it fresh
    env = dict(
        os.environ,
        DJANGO_SETTINGS_MODULE="wagtail.test.settings",
        DATABASE_ENGINE="django.db.backends.sqlite3",
        DATABASE_NAME=db,
    )
    try:
        proc = subprocess.run(
            [PY, "-c", CHILD], env=env, capture_output=True, text=True
        )
        if proc.returncode != 0:
            sys.stderr.write(proc.stdout + "\n" + proc.stderr + "\n")
            raise SystemExit(f"child failed (rc={proc.returncode})")
        return json.loads(proc.stdout.strip().splitlines()[-1])
    finally:
        if os.path.exists(db):
            os.unlink(db)


def main():
    # one warm-up (compiles .pyc, fills OS file cache); result discarded
    warm = one_rep()
    print(
        f"warmup: graph_build={warm['graph_build']:.3f}s "
        f"apply_total={warm['apply_total']:.3f}s "
        f"(disk={warm['n_disk']} nodes={warm['n_nodes']})",
        file=sys.stderr,
    )

    graph, apply = [], []
    for i in range(REPS):
        r = one_rep()
        graph.append(r["graph_build"])
        apply.append(r["apply_total"])
        print(
            f"rep {i + 1}/{REPS}: graph_build={r['graph_build']:.3f}s "
            f"apply_total={r['apply_total']:.3f}s",
            file=sys.stderr,
        )

    summary = {
        "reps": REPS,
        "n_disk_migrations": warm["n_disk"],
        "n_graph_nodes": warm["n_nodes"],
        "graph_build": {
            "median": statistics.median(graph),
            "min": min(graph),
            "max": max(graph),
        },
        "apply_total": {
            "median": statistics.median(apply),
            "min": min(apply),
            "max": max(apply),
        },
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
