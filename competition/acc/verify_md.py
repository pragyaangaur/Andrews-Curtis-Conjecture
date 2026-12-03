"""Regenerate submission/VERIFY.md from the part files on disk.

Each part is verified with the official verifier and its output pasted verbatim,
together with the sha256 of the exact bytes tested.
"""
import glob
import hashlib
import os
import subprocess
import sys

TOOLS = "upstream/competition/tools"
MANIFEST = TOOLS + "/verifier/data/manifest.json"


def main():
    out = ["# Verification receipts\n\n",
           "Every part file below was checked locally against the official manifest with the official verifier, exactly as the rules prescribe:\n\n",
           "```\nPYTHONPATH=upstream/competition/tools python3 -m verifier "
           "--manifest upstream/competition/tools/verifier/data/manifest.json "
           "--submission <file> --pretty\n```\n\n",
           "An exit code of 0 means every solution line in the file replayed to its required target. "
           "The output is pasted verbatim. These are local checks only and they register nothing on SAIR.\n\n",
           "The submission rule is at most 500 solution lines per file, so the table is split into parts of that size. "
           "Parts are ordered so that the ids most likely to be the unique shortest come first: proved-optimal ids first, then increasing path length.\n\n"]
    allok = True
    env = dict(os.environ)
    env["PYTHONPATH"] = TOOLS
    files = sorted(glob.glob("submission/ac/part-*.txt")) + sorted(glob.glob("submission/stable/part-*.txt"))
    for path in files:
        p = subprocess.run([sys.executable, "-m", "verifier", "--manifest", MANIFEST,
                            "--submission", path, "--pretty"],
                           capture_output=True, text=True, env=env)
        h = hashlib.sha256(open(path, "rb").read()).hexdigest()
        n = sum(1 for l in open(path) if l.strip() and not l.strip().startswith("#"))
        if p.returncode != 0:
            allok = False
        out.append("## `%s`\n\nSolution lines: %d. Bytes: %d. sha256: `%s`. Exit code: %d.\n\n```json\n%s```\n\n"
                   % (path, n, os.path.getsize(path), h, p.returncode, p.stdout))
    out.append("\nAll part files passed: %s\n" % ("yes" if allok else "NO"))
    open("submission/VERIFY.md", "w").write("".join(out))
    print("wrote VERIFY.md for %d part files; all exit 0: %s" % (len(files), allok))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
