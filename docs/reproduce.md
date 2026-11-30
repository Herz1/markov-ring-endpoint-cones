# Reproducing the research artifact

## Mathematical evidence

The proof is in the LaTeX manuscript. None of the universal claims is inferred from a finite numerical search. The scripts perform algebraic audits and numerical diagnostics that can expose sign, indexing, normalization, and precision mistakes.

## Python environment

Use Python 3.10 or later. Create a fresh virtual environment:

~~~bash
python -m venv .venv
~~~

In every command below, `python` means the virtual environment's interpreter: `.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux and macOS. Substitute that path for `python`, or activate the environment first. Install the pinned requirements with that interpreter:

~~~bash
python -m pip install -r requirements.txt
~~~

Run the mathematical checks with the same interpreter:

~~~bash
python src/check_exact.py
python -O src/check_exact.py
python src/run_numerics.py
python src/make_figures.py
~~~

The exact audit has no assert-based acceptance decisions. Its JSON output is deterministic with the pinned SymPy version. The normal and optimized-Python runs should give the same exact audit.

## Outputs

| Output | Meaning |
|---|---|
| audit/exact_audit.json | Exact rational/symbolic checks of the finite construction instances |
| data/floating_grid.json | 660 illustrative floating-point endpoint samples |
| data/high_precision.json | 60 endpoint cases at 90 decimal-digit working precision |
| data/multiscale.json | Nine hierarchical twelve-state cases |
| data/numerical_summary.json | Case counts and runtime of the most recent numerical invocation |
| audit/numerical_report.json | Data-derived residual/error summary and figure digests |
| paper/generated_summary.tex | The same measured diagnostics for inclusion in the paper |
| paper/figures | Vector PDF and PNG figures |

Decimal working precision and a small eigenpair residual do not constitute rigorous interval enclosures of every reported decimal digit.

The numerical program accepts --part grid, --part high, or --part multiscale for focused reruns. A partial run rewrites numerical_summary.json for that invocation; use the default all-parts run to reproduce the aggregate summary.

## Building the paper

Install Tectonic 0.17.0 from its official release, or use a compatible LaTeX distribution. The initial Windows binary archive and its SHA-256 digest are recorded in audit/build_tool.json. Downloaded executables and third-party source PDFs are excluded from the repository.

After generating figures:

~~~bash
python src/build_paper.py
~~~

The script locates Tectonic on PATH or in the local tools/tectonic directory. It writes output/pdf/markov-ring-endpoint-cones.pdf and preserves the compiler log for inspection. Tectonic may download its standard TeX resources on the first build.

For local rendering and extraction checks, install requirements-pdf.txt and run:

~~~bash
python -m pip install -r requirements-pdf.txt
python src/render_paper.py
~~~

The rendered contact sheets are for visual review. The PDF remains the deliverable.

## Precision stress case

The twelve-state family has six strong dimers. Its first trace still has several rate scales. At power p=5 and epsilon=1e-4, the small eigenvalue magnitude is about 1.98e-32, whereas the trace escape scale is about 1.00e-4. Thus an error merely of order the square of that trace scale would overwhelm the eigenvalue. The quantitative proof instead controls relative angular error without an inverse minimum-stationary-weight factor.

## CI scope

CI runs the exact audit under ordinary and optimized Python, checks the committed exact record, and runs the numerical assertions. It does not mechanically verify the universal theorem or substitute for expert review.
