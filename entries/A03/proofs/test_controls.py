"""Adversarial controls for the independent A03 proof checker. MIT license."""
from pathlib import Path
import json
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1] / "repro/sharing"
base = (root / "wp-ternary-certificate.json").read_bytes()
program = root / "verify-wp-ternary.py"
cases = ("valid", "q", "threshold", "root", "control", "clause", "variable", "word", "extra")


def make(case):
    data = json.loads(base)
    if case == "q":
        data["q"] = 2
    if case == "threshold":
        data["threshold"] = 2
    if case == "root":
        data["proof"] = {}
    if case == "control":
        data["positive_controls"]["quaternary_3_of_4"][0] = []
    if case == "clause":
        data["clauses"].pop()
    if case == "variable":
        data["proof"]["split"] = False
    if case == "word":
        data["positive_controls"]["ternary_2_of_3"][0][0][0] = 17
    if case == "extra":
        data["variables"] = 163
    return data


def main():
    import hashlib
    report = []
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "test.json"
        for option in ("", "-O", "-OO"):
            for key in cases:
                payload = (json.dumps(make(key), indent=2, ensure_ascii=False) + "\n").encode("utf-8")
                path.write_bytes(payload)
                command = [sys.executable, "-I", "-B"]
                if option:
                    command.append(option)
                proc = subprocess.run(command + [str(program), str(path)], cwd=work, capture_output=True)
                if (proc.returncode == 0) != (key == "valid" and not option):
                    raise RuntimeError((key, option, proc.stderr))
                if option and b"without -O" not in proc.stderr:
                    raise RuntimeError("Missing optimization guard")
                if not option and key != "valid" and b"AssertionError" not in proc.stderr:
                    raise RuntimeError((key, "Unexpected failure", proc.stderr))
                report.append(dict(mode=option or "ordinary", case=key, exit=proc.returncode,
                                   sha256=hashlib.sha256(payload).hexdigest()))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
