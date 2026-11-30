"""Record selected public-source hashes and the relevant runtime versions."""
from pathlib import Path
import json,hashlib,platform
import numpy,sympy,mpmath,matplotlib
ROOT=Path(__file__).resolve().parents[1]
environment={"python":platform.python_version(),"system":platform.system(),
    "numpy":numpy.__version__,"sympy":sympy.__version__,"mpmath":mpmath.__version__,
    "matplotlib":matplotlib.__version__}
try:
    import pymupdf
    environment["pymupdf"]=pymupdf.__version__
except ImportError:pass
(ROOT/"audit"/"environment.json").write_text(json.dumps(environment,indent=2,sort_keys=True)+"\n")
sources=[
 {"name":"Ohga-Ito-Kolchinsky 2023, arXiv v4","file":"ohga_ito_kolchinsky_2023.pdf",
  "url":"https://arxiv.org/pdf/2303.13116v4","role":"published all-observable sector input"},
 {"name":"Xu-Meng 2026, arXiv v2 main text","file":"xu_meng_2026_v2.pdf",
  "url":"https://arxiv.org/pdf/2608.22934v2","role":"nearby kinetic spectral bounds; six main-text pages inspected"},
 {"name":"Prior public odd-ring slope question","file":"prior_manuscript.md",
  "url":"https://raw.githubusercontent.com/ipitchford/markov-ring-karpelevich-parity/41525a2c9f6a17ebd8029424467e9c46fdf6693c/manuscript.md",
  "role":"Section 7.2 open quantity and prior dimer lower bound"}
]
for s in sources:
    p=ROOT/"sources"/s.pop("file")
    if p.exists():
        s["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
        s["bytes"]=p.stat().st_size
    s["redistributed"]=False
(ROOT/"audit"/"sources.json").write_text(json.dumps(sources,indent=2,sort_keys=True)+"\n")
print(json.dumps({"environment":environment,"source_records":len(sources)}))
