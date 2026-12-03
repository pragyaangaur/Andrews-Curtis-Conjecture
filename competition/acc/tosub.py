"""Turn engine output into a submission file and check it with the official verifier."""
import json
import subprocess
import sys


def out_to_submission(resfile, subfile):
    lines = []
    with open(resfile) as f:
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 2 or parts[1] == "-1":
                continue
            cid, ln = parts[0], parts[1]
            moves = parts[3]
            assert moves.startswith("[") and moves.endswith("]")
            lines.append("%s: %s" % (cid, moves))
    with open(subfile, "w") as f:
        f.write("\n".join(lines) + "\n")
    return len(lines)


def verify(manifest, subfile, pretty=False):
    cmd = [sys.executable, "-m", "verifier", "--manifest", manifest, "--submission", subfile]
    if pretty:
        cmd.append("--pretty")
    p = subprocess.run(cmd, capture_output=True, text=True,
                       env={"PYTHONPATH": "upstream/competition/tools", "PATH": "/usr/bin:/bin"})
    return p.returncode, p.stdout, p.stderr


if __name__ == "__main__":
    n = out_to_submission(sys.argv[1], sys.argv[2])
    rc, so, se = verify(sys.argv[3], sys.argv[2])
    print("lines", n, "exit", rc)
    try:
        d = json.loads(so)
        bad = [r for r in d["results"] if not r.get("ok")]
        print("accepted", d["accepted"], "ok", len(d["results"]) - len(bad), "failed", len(bad))
        for r in bad[:5]:
            print("  FAIL", r)
    except Exception:
        print(so[:2000], se[:2000])
