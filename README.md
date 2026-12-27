# Random interactions in a single shell

For four identical fermions, does the probability of a spin-zero ground state tend to one third in the Gaussian two-body random ensemble as the half-integer shell spin grows? The number comes from the empirical fit of [Zhao, Arima and Yoshinaga, Eq. (36)](https://arxiv.org/abs/nucl-th/0311050v4). We ask about the true Gaussian spectrum, not the count of wins for one attractive channel at a time.

**Supporting results for expert review.** [26-page proof](proof.pdf) · [Text](proof.md) · [Work log](log.md). With $m=j+1/2$, the spin-zero minimum is within $O(1/\sqrt{\log m})$ of the four-body minimum with probability tending to one. The probability of exact equality is still open here. We also derive two-sided order estimates for the maximum-spin ground-state probabilities. Their powers of $m$ are $-8/45$ for three fermions and $-128/531$ for four, with logarithmic corrections. These are asymptotic statements, not quantitative approximations for ordinary finite nuclei. The polylogarithmic cutoffs in the proof are intentionally very large.

## Exact algebra checks

Tested with CPython 3.12.3 and SymPy 1.14.0. Run here with assertions enabled:

```sh
python3 -m pip install sympy==1.14.0
python3 -B checks.py
python3 -B stretched.py
python3 -B finite.py
python3 -B angular.py
```

* [checks.py](checks.py) verifies the symbolic tridiagonal identity including the unequal-spin correction, prints the endpoint polynomials and checks the small-deficit rational inequalities through 80. Section 24 controls the rest.
* [stretched.py](stretched.py) uses polynomial pair projectors at symbolic $2j$ and checks their limits against an independent expansion in relative coordinates. The two limiting variances are 45/8 and 531/32.
* [finite.py](finite.py) uses a magnetic basis and total raising kernels at $2j=7,9,11,13,15$. It compares exact characteristic polynomials for three interactions per shell and checks the stretched counts. It imports [stretched.py](stretched.py).
* [angular.py](angular.py) checks normalization, two moments and the trace bound from exact Wigner six-j values for nine combinations of spins. It imports the Casimir polynomial from [stretched.py](stretched.py).

These scripts verify algebra and finite cases. They do not certify the asymptotic probability argument. To rebuild the note using Pandoc, TeX and [layout.tex](layout.tex): `pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext`.

[Development excerpts](development.jsonl) are 66 selected records: 18 research checks (also [separately](trace.jsonl)), 16 public progress messages, six code excerpts and 26 manuscript sections. The section texts reproduce the note. These partial redacted records include an early failed test and its correction. Use the final scripts to check the statements.

## Roles and licensing

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST) are equal Physics Commons proposers, 50% each including supervision and computing resources. The empirical prediction is credited to the original authors. The supporting derivations are submitted for review.

Tools: OpenAI Codex (gpt-6.3-astra xhigh) for literature, derivations, code, checks and writing; Python, SymPy, NumPy, Ruff, Pandoc, TeX Live, Poppler, curl, Git, GitHub CLI, arXiv, Crossref, OpenAlex and DataCite.

Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). See Section 26 for sources of literature excerpts.
