# Proposition 4.6(a)–(b)

**Label:** Proposition 4.6(a)–(b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s04-a-parametrix-for-elliptic-differential-operators.tex#L95)

(a) Put $T=I-S$ and $N=\ker T$. On $N$ the compact operator $S$ is the identity. The closed unit ball of $N$ is therefore compact, since it is closed in the ambient Banach space and contained in the relatively compact image of the ambient unit ball. Riesz's lemma implies $N$ is finite dimensional.

(b) Choose a bounded projection onto $N$, possible by extending the coordinate functionals of a basis by Hahn–Banach. Let $M$ be its closed kernel. There is a constant $C$ with $\|u\|\le C\|Tu\|$ on $M$. Otherwise unit vectors $u_j\in M$ with $Tu_j\to0$ would have a subsequence on which $Su_j$ converges by compactness. Then $u_j=Tu_j+Su_j$ would converge to a unit vector in $M\cap N$, impossible.

If $Tx_j$ converges, replace $x_j$ by its $M$ component. The estimate makes these components Cauchy, proving the limit is in the range. Thus $T(B)$ is closed. Schauder's compactness theorem gives compactness of the Banach transpose $S'$, so (a) gives finite-dimensional $\ker(I-S')$. This is the annihilator of $T(B)$ and hence the continuous dual of $B/T(B)$. A normed space with finite-dimensional continuous dual is finite dimensional by Hahn–Banach. This establishes finite-dimensional cokernel.
