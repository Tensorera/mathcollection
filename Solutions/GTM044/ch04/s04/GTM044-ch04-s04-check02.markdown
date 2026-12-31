# Chapter IV, Theorem 4.1 — The graph contradiction

**Label:** Theorem 4.1, final graph contradiction

[Source](../../../../ConvertedLatex%28EN%29/GTM044/chapters/ch04-s04-a-jacobian-criterion-for-nonsingularity.tex#L75)

**Status:** Solved

The proof has obtained a reduced hypersurface $q(X,Y_1)=0$ which is locally a single continuous graph over $X$, with $q(0,0)=0$ and all its first derivatives vanishing there. Write $Y=Y_1$. The polynomial $q(0,Y)$ cannot vanish identically, since the graph contains only one point over $X=0$ locally. Its root at zero therefore has a finite order $m\ge2$.

Choose a small circle $|Y|=\rho$ enclosing no other root of $q(0,Y)$ and contained in the graph neighborhood. Uniform continuity and Rouché's theorem show that for all sufficiently small $X$, the polynomial $q(X,Y)$ has exactly $m$ roots counted with multiplicity in $|Y|<\rho$.

Discard factors independent of $Y$ that are units near the origin. None can vanish at the origin, since such a factor would supply an entire vertical fiber. The remaining squarefree polynomial is relatively prime to its $Y$-derivative over $\mathbb C(X)$ by characteristic zero and Gauss's lemma. Its leading coefficient and discriminant are nonzero polynomials in $X$. Hence there are arbitrarily small $X$ at which the specialized roots are distinct. At such an $X$ the disk contains $m\ge2$ distinct roots, contradicting the graph property. This supplies the final step of the proof.
