#!/usr/bin/env python
"""Benchmark migration runtime for whatever DJANGO_SETTINGS_MODULE is set
(default: realapp_settings, i.e. a real Wagtail app with no test scaffolding).

Same method as bench_migrations.py: fresh subprocess, fresh file-based SQLite DB
per rep, timing the migration work in-process (graph build + apply), excluding
interpreter/app-registry startup. Reports median of N reps.

Usage:
    DJANGO_SETTINGS_MODULE=realapp_settings .venv/bin/python bench_realapp.py [reps]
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
SETTINGS = os.environ.get("DJANGO_SETTINGS_MODULE", "realapp_settings")

CHILD = r"""
import os, time, json
import django
django.setup()
from django.db import connections
from django.db.migrations.loader import MigrationLoader
from django.core.management import call_command

conn = connections["default"]
t0 = time.perf_counter()
loader = MigrationLoader(conn, ignore_no_migrations=True)
t1 = time.perf_counter()
n_disk = len(loader.disk_migrations)
n_nodes = len(loader.graph.nodes)

t2 = time.perf_counter()
call_command("migrate", verbosity=0, skip_checks=True, interactive=False)
t3 = time.perf_counter()

import sqlite3
db = conn.settings_dict["NAME"]
n_tables = len(sqlite3.connect(db).execute(
    "select name from sqlite_master where type='table'").fetchall())

print(json.dumps({
    "graph_build": t1 - t0,
    "apply_total": t3 - t2,
    "n_disk": n_disk,
    "n_nodes": n_nodes,
    "n_tables": n_tables,
}))
"""


def one_rep():
    fd, db = tempfile.mkstemp(suffix=".sqlite3")
    os.close(fd)
    os.unlink(db)
    env = dict(
        os.environ,
        DJANGO_SETTINGS_MODULE=SETTINGS,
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
    warm = one_rep()
    print(
        f"settings={SETTINGS} warmup: apply_total={warm['apply_total']:.3f}s "
        f"(disk={warm['n_disk']} nodes={warm['n_nodes']} tables={warm['n_tables']})",
        file=sys.stderr,
    )
    graph, apply = [], []
    for i in range(REPS):
        r = one_rep()
        graph.append(r["graph_build"])
        apply.append(r["apply_total"])
        print(
            f"rep {i + 1}/{REPS}: apply_total={r['apply_total']:.3f}s",
            file=sys.stderr,
        )
    print(json.dumps({
        "settings": SETTINGS,
        "reps": REPS,
        "n_disk_migrations": warm["n_disk"],
        "n_graph_nodes": warm["n_nodes"],
        "n_tables": warm["n_tables"],
        "graph_build_median": statistics.median(graph),
        "apply_total_median": statistics.median(apply),
        "apply_total_min": min(apply),
        "apply_total_max": max(apply),
    }, indent=2))


if __name__ == "__main__":
    main()
