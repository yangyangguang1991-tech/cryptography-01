"""Replay the local proof examples in temporary directories."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")
base = Path(__file__).resolve().parent
programs = sorted(p for p in base.glob("*/*") if p.suffix in {".py", ".cjs"})
for path in programs:
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as scratch:
        print("Running", path.relative_to(base).as_posix(), flush=True)
        shutil.copyfile(path, Path(scratch) / path.name)
        interpreter = ["node"] if path.suffix == ".cjs" else [sys.executable, "-B", "-X", "utf8"]
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OPENBLAS_NUM_THREADS="1")
        env.pop("PYTHONOPTIMIZE", None)
        subprocess.run(interpreter + [path.name], env=env, cwd=scratch, check=True)
print("Passed", len(programs), "supplementary checks.")
