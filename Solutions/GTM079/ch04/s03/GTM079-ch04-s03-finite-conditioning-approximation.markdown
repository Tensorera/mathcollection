# Remarks after Theorem 4.7 (2)

**Label:** Remarks after Theorem 4.7 (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L32) · [Theorem 4.3](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L44-L70) · [Theorem 4.7](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L10-L24)

A countable basis makes the measure algebra separable in the symmetric-difference metric. Its subspace represented by $\mathcal D$ is also separable. Choose representatives $D_j\in\mathcal D$ of a countable dense family and put $\mathcal D_n=\sigma(D_1,\ldots,D_n)$. These are finite and increasing. Their join equals $\mathcal D$ modulo zero: for any $D\in\mathcal D$, take approximations with errors below $2^{-j}$ and apply Borel–Cantelli to their symmetric differences with $D$. Their set-theoretic lower limit agrees with $D$ almost everywhere.

Apply Theorem 4.3 to the finite conditioning algebras and pass to limits using Theorem 4.7. In (i), both $\mathcal D_n$ and $\mathcal A\vee\mathcal D_n$ increase to the respective desired conditioning algebras modulo zero. The same argument gives (iii), (vi) and (vii). In (v), when the smaller algebra $\mathcal C$ is finite and contained in $\mathcal D$ modulo zero, adjoining its representatives to every $\mathcal D_n$ retains finite approximants with the necessary inclusion modulo zero. If both conditioning algebras are arbitrary, use finite approximants $\mathcal C_n$ and $\mathcal D_n\vee\mathcal C_n$ to preserve the inclusion. For (ix), inverse images commute with the generated sigma-algebras and preserve null equivalence, so the same limit works for the pulled-back family. Parts (ii), (iv), (viii) and (x) already involve only finite algebras.

Equality of the limiting join with $\mathcal D$ is needed only modulo zero. Literal countable generation of a completed sigma-algebra does not follow from separability of its measure algebra.
