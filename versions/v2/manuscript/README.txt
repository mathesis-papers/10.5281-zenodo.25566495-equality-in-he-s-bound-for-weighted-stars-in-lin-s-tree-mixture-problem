Equality in He's bound for weighted stars in Lin's tree mixture problem
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 by running tectonic note.tex, or run
pdflatex note.tex twice. The references and table are in note.tex.

Theorem 1 characterizes equality in the bound of Zixuan He (WRS-P002715,
version 1). Section 3 links the Lean declarations for the observation and
the cutoff. The two tests, equality characterization, alternating basis
and corollaries have written proofs.

Run python3 check.py with Python 3.10 or later and the standard library.
Keep assertions enabled. Each column counts all n! orders of the labelled
leaves for one multiset. The rows are the complete span sequences. A common
factor n! leaves ranks unchanged. Elimination uses exact fractions.

For n = 3, 4, 5 and 1 <= m <= 2n the script prints the profile count and
nullities for 1,...,m and the first m nonnegative powers of two. In each
block the first palette has final two nullities 1 and n+1, preceded by
zeros. The second has full column rank throughout.

Four further lines cover all palettes starting at 1 with the indicated
successive gaps chosen independently. For (n,m) = (3,5), (3,6), (4,7),
(4,8), the respective numbers attaining the bound are 4 of 256, 3 of 243,
2 of 64 and 2 of 128. Exactly the constant gap lists attain it.

For each matrix the script checks (2), full rank after removing the
columns passing both tests, uniqueness of the support of each column,
and equal counts for orders of the same tail at a given total. For each
arithmetic progression in the progression and gap families it constructs
the alternating vectors and checks zero image, zero mass and basis rank.
