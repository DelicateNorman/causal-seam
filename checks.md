# Reproduction and scope

[Manuscript](proof.pdf) · [Combined text](submission/proof.md) · [Output](check_output.txt)

Run in this directory with Python 3.12 and SymPy 1.14.0, without optimization. The last command regenerates the 15-page PDF and combined text with Pandoc and pdfLaTeX.

~~~sh
python3 -B submission/modes.py
python3 -B submission/critical.py
python3 -B render.py
~~~

**Canonical relations.** [modes.py](submission/modes.py) pairs the cutoff source with both fundamental oscillator solutions by integration of a total derivative. It checks the time-zero sign against the retarded-minus-advanced convention, and rejects cross-term coefficients 1 and 3. The pointwise two-slot form is symplectic for either arc permutation. Switching only positions or only velocities fails. Identifying both sheets instead of permuting them changes the cross commutator.

**Endpoint test.** [critical.py](submission/critical.py) checks the one-sided signal by the massive wave recurrence through degree 63, rejects an incorrect mass and bounds the alternating series on a rational grid. At all arguments used in the proof, the ratio of successive absolute terms is at most $1/12$. It evaluates 18 squared Fourier envelope sums with exact infinite tails, tests the strict determinant obstruction with three different choices of constants, and computes the growing squared dual cost for a step using circle sine modes through cutoff 4096. Here the unnormalized sine moments are $(1-(-1)^k)/k$, the homogeneous test weight is $1/k$, and the optimizing coefficients are 2 on odd modes and 0 otherwise. This last calculation illustrates the critical jump. The proof uses actual smooth tests away from both seams; Fourier truncation alone would not exclude seam-supported corrections.

**Boundary cases.** An observable on the other sheet on the positive time half commutes by causal separation even if the two projections coincide. At exactly $t=d(x)>0$ the closed footprint reaches a seam but not the other open arc. A test with support extending strictly past this inequality is needed for the signal. The chosen sphere mode is constant only in the past observable; the future test can have arbitrarily small support in every coordinate. A state on a smaller algebra need not define any positive mixed moment including that future observable.

The assertions on all states, all qualifying algebras and the domain of dependence are written arguments. There is no official machine checker. The paper neither assumes the earlier algebra must be excluded by F-locality nor asserts genericity over metrics.
