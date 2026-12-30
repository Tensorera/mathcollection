# GTM145 · Exercise II.1

- **Statement:** [back02-appendix-ii.tex](../../../ConvertedLatex%28EN%29/GTM145/chapters/back02-appendix-ii.tex)
- **Status:** Solved

Let $M$ be a compact topological $n$-manifold with boundary. We prove that $M$ can be imbedded in some $\mathbb R^k$ and that it is a retract of a neighborhood.

**The double.** Let $\hat M=M_1\cup M_2$ be the space obtained from two copies of $M$ by identifying corresponding boundary points. It is compact and Hausdorff. It is a manifold without boundary: at a point of $\partial M$ the two half balls $\lbrace |y|\lt 1,y_n\geq0\rbrace$ and $\lbrace |y|\lt 1,y_n\leq0\rbrace$ (the second copy reflected) fit together to an open ball. So $\hat M$ is a closed topological $n$-manifold. The map $\rho:\hat M\to M_1$ which is the identity on $M_1$ and maps each point of $M_2$ to the corresponding point of $M_1$ is a well-defined continuous retraction.

**Imbedding and retraction.** By Theorem II.1 there is an imbedding $i:\hat M\to\mathbb R^k$, and its restriction to $M=M_1$ is an imbedding of $M$. By Theorem II.6 there are a neighborhood $N$ of $i(\hat M)$ and a retraction $r:N\to i(\hat M)$. $N$ is a neighborhood of $i(M)$, and $i\rho i^{-1}r:N\to i(M)$ is a retraction.

**Direct modification of the proofs.** *Theorem II.1:* cover $M$ by proper open balls and proper open half balls $B_i$, that is, open sets whose closures are homeomorphic to $\lbrace |y|\leq1,y_n\geq0\rbrace$, with $B_i$ corresponding to $\lbrace |y|\lt 1,y_n\geq0\rbrace$. Collapsing $M-B_i$ to a point gives maps $h_i$ of $M$ into $\lbrace |y|\leq1,y_n\geq0\rbrace /\lbrace |y|=1\rbrace$, which is an $n$-ball and so imbedded in $\mathbb R^{n+1}$, and $(h_1,\ldots,h_m)$ is injective as before. *Theorem II.6:* the proof uses only that every point of $M$ has arbitrarily small neighborhoods in $M$ which are homeomorphic to a convex set (Lemma II.4 and Corollary II.5); $\lbrace |y|\lt 1,y_n\geq0\rbrace$ is convex. In (ii) replace "proper $n$-ball" by "proper $n$-ball or half ball". $\blacksquare$
