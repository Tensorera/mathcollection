# Notes, Seifert–van Kampen for subcomplexes

**Label:** Notes, Seifert–van Kampen for subcomplexes

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s07-notes.tex#L6) · [Theorem 2.1](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s02-statement-and-proof-of-the-theorem-of-seifert-and-van-kampen.tex#L8) · [Lemma 3.2](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s04-examples.tex#L69)

**Status:** Solved

A simplicial formulation obtained from the stated results is the following. If $K=A\cup B$ is a union of subcomplexes and $|A|,|B|,|A\cap B|$ are path connected with a common base point, then $\pi(|K|)$ is the pushout of $\pi(|A|)\leftarrow\pi(|A\cap B|)\to\pi(|B|)$.

Pass to the barycentric subdivision, where the subdivisions of these subcomplexes are full subcomplexes. Partition its vertices into those belonging only to $A$, those belonging only to $B$, and those in both. For a point let $a,b,c$ be the sums of its barycentric coordinates in these three classes. They are continuous and $a+b+c=1$. No simplex contains vertices of both exclusive classes, since a simplex is a chain of faces whose largest face belongs to $A$ or $B$. Thus $ab=0$ everywhere.

Take $U=\{b<1/3\}$ and $V=\{a<1/3\}$. They form an open cover. On $U$ set the $B$-only coordinates to zero and renormalize the others by $1-b$, then interpolate linearly in the containing simplex. This deformation retracts $U$ onto $|A|$. The symmetric construction retracts $V$ onto $|B|$. On $U\cap V$, $c>0$, so retaining only the common coordinates and renormalizing retracts the intersection onto $|A\cap B|$. The homotopies preserve the inequalities defining their domains and agree on common faces. These formulas are continuous in the simplicial topology by the simplexwise construction. Lemma 3.2 now transfers Theorem 2.1 to the asserted subcomplex formulation. The external historical statement named in the note is not needed for this derivation.
