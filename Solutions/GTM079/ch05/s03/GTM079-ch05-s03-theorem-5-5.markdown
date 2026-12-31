# Theorem 5.5

**Label:** Theorem 5.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s03-the-non-wandering-set.tex#L12-L24)

Put $F_N=\overline{\{T^nx:n\ge N\}}$. Then $\omega(x)=\bigcap_{N\ge0}F_N$. A subsequential limit belongs to every tail closure. Conversely, membership in all tail closures allows a recursive choice $n_j>n_{j-1}$ with $d(T^{n_j}x,y)<1/j$.

(i) The $F_N$ are nested nonempty compact sets, so their intersection is nonempty.

(ii) The intersection is closed.

(iii) If $T^{n_j}x\to y$ then $T^{n_j+1}x\to Ty$ by continuity, giving forward inclusion. For the reverse inclusion discard any zero index and pass to a convergent subsequence of $T^{n_j-1}x$ using compactness. Its limit $z$ belongs to $\omega(x)$ because the indices still tend to infinity. Continuity gives $Tz=y$. Thus $T\omega(x)=\omega(x)$ even without invertibility.
