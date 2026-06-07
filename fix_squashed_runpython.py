#!/usr/bin/env python
"""Post-process a squashed migration to fix RunPython/RunSQL references to
functions defined inside numeric-prefixed migration modules.

`squashmigrations` serializes such a reference as e.g.

    code=wagtail.migrations.0001_initial.initial_data

which is invalid Python (a module component may not start with a digit). The
original migration files are kept on disk (standard squash workflow), so we can
bind each offending module via importlib at the top of the file and rewrite the
references to use that binding.

Usage:
    python fix_squashed_runpython.py <squashed_migration.py> [...]
"""

import re
import sys

# Matches a dotted attribute access whose path contains a `.migrations.<NNNN…>`
# component (a migration module name that starts with a digit), followed by the
# referenced attribute. Group `mod` is the full importable module path; group
# `attr` is the function/attribute on it.
REF = re.compile(
    r"(?P<mod>(?:[A-Za-z_]\w*\.)+migrations\.\d\w*)\.(?P<attr>[A-Za-z_]\w*)"
)


def alias_for(module_path):
    return "_sqfn_" + re.sub(r"\W", "_", module_path)


def fix(path):
    src = open(path).read()
    modules = {}  # module_path -> alias
    for m in REF.finditer(src):
        mod = m.group("mod")
        modules.setdefault(mod, alias_for(mod))
    if not modules:
        return 0

    # Rewrite references: replace each `<module_path>.<attr>` with
    # `<alias>.<attr>` by swapping the (invalid) module path for its alias.
    def repl(m):
        return f"{modules[m.group('mod')]}.{m.group('attr')}"

    src = REF.sub(repl, src)

    # Inject the importlib bindings just after the last import line of the
    # generated header (before the `class Migration` definition).
    bindings = ["from importlib import import_module as _import_module"]
    for mod, alias in modules.items():
        bindings.append(f'{alias} = _import_module("{mod}")')
    binding_block = "\n".join(bindings)

    marker = "\nclass Migration("
    idx = src.index(marker)
    src = src[:idx] + "\n" + binding_block + "\n\n" + src[idx:]

    open(path, "w").write(src)
    return len(modules)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        n = fix(p)
        print(f"{p}: bound {n} migration-module function reference(s)")
