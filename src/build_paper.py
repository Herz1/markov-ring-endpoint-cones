"""Compile the manuscript with Tectonic, keeping a stable deliverable filename."""
from pathlib import Path
import shutil,subprocess,hashlib,json
ROOT=Path(__file__).resolve().parents[1]
tex=shutil.which("tectonic")
if tex is None:
    candidates=list((ROOT/"tools"/"tectonic").glob("**/tectonic.exe"))
    if candidates:tex=str(candidates[0])
if tex is None:
    raise SystemExit("Install Tectonic 0.17.0 or put its executable under tools/tectonic.")
out=ROOT/"output"/"pdf";out.mkdir(parents=True,exist_ok=True)
result=subprocess.run([tex,"--keep-logs","--keep-intermediates","--outdir",str(out),"main.tex"],
    cwd=ROOT/"paper",text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,encoding="utf8",errors="replace")
(ROOT/"tmp").mkdir(exist_ok=True)
(ROOT/"tmp"/"build_stdout.txt").write_text(result.stdout,encoding="utf8")
if result.returncode:
    print(result.stdout[-10000:])
    raise SystemExit(result.returncode)
target=out/"markov-ring-endpoint-cones.pdf"
shutil.copy2(out/"main.pdf",target)
print(json.dumps({"pdf":str(target),"bytes":target.stat().st_size,
    "sha256":hashlib.sha256(target.read_bytes()).hexdigest(),
    "compiler_warnings":[x for x in result.stdout.splitlines() if "warning" in x.lower() or "error" in x.lower()]}))
