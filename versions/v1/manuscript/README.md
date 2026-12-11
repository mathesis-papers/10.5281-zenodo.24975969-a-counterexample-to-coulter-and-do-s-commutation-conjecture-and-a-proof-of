# Coulter and Do's commutation conjecture and characteristic identity

The note gives a counterexample to Conjecture 5.4(a) and a complete proof of Conjecture 5.8 in arXiv:2506.04002v1. The characteristic identity is identified with the earlier CJT cut-and-join action of Fesler, Hahn, Karev and Markwig (arXiv:2508.06188v1, §5.1 and Appendix B, equation (11)); the proof from the original matching weights is self-contained. The note also proves noncommutation in every degree at least six, the obstruction to a simultaneous diagonal basis, and polynomial intertwining for the operator sum with its Jack eigenvectors.

Build `note.tex` with Tectonic 0.17.0:

    tectonic note.tex

Alternatively, run `pdflatex note.tex` twice. The bibliography is contained in the main source. The source uses the Latin Modern, AMS, geometry, hyperref, xurl, microtype, mathtools, listings and needspace packages.

Run the exact integer certificate with Python 3:

    python3 certificate.py

Expected output: `78 81`. The certificate uses the graph charge rule of Coulter--Do Definition 4.1, integer arithmetic, and the output-weight operator convention of Definition 5.1.

Run the exact polynomial refinement of the same witness:

    python3 symbolic_coefficients.py

It prints the coefficients `8 + 7*b + 14*b^2` and `7 + 7*b + 15*b^2`, with difference `1 - b^2`. The integer certificate evaluates these polynomials at b=2.

The CJT comparison uses Fesler--Hahn--Karev--Markwig Definition 3.1, input cut=(1+b)/2, join=1, twist=b, following their printed substitution on p. 38. Each generator agrees with the original generator on full type indicators; arbitrary intermediate matching vectors need not be type indicators.

Run the finite coefficient checks:

    python3 verify_counts.py

They enumerate all 1,069 matchings in degrees 1 through 5 at b = 0, 1, 2 (3,207 matching/parameter cases), compare the literal matching action with the cut/join/diagonal row, expand the power-sum differential operator, and check the normalization with (1+b)^length z_lambda. These finite checks supplement the all-degree written proof.

The PDF links the declarations `DeformedJucysMurphyNoncommutation.result` and `DeformedJucysMurphyOccurrence.conjecture58` at one pinned source revision. The former covers the quantified commutation refutation and its 78/81 certificate in the matching model. The latter covers the unique common coefficient function for the literal operator sum and the normalized differential identity. The extension in degree, the simultaneous-diagonalization obstruction, and the polynomial/Jack consequences are written deductions.

Authors, in order: Haobo Ma (ChronoAI Pte Ltd, Singapore); Wenlin Zhang (National University of Singapore; ChronoAI Pte Ltd, Singapore).

License: Creative Commons Attribution 4.0 International (CC BY 4.0), https://creativecommons.org/licenses/by/4.0/.
