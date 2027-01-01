# 5.17

**Label:** 5.17

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L133)

## Solution

**(a)** For $\alpha\in\overline{\mathbb Q}_p$ let $P$ be its monic minimal polynomial over $\mathbb Q_p$. If its degree exceeds one, choose $\epsilon$ strictly smaller than every distance from $\alpha$ to another conjugate. Approximate the coefficients by rationals to obtain a monic $Q\in\mathbb Q[X]$ of the same degree $d$ with $|Q(\alpha)|_p<\epsilon^d$. Factoring $Q$ shows some root $\beta$ satisfies $|\alpha-\beta|_p<\epsilon$. Krasner's lemma gives $\mathbb Q_p(\alpha)\subseteq\mathbb Q_p(\beta)$. The degree-one case needs no approximation. The set of roots of rational polynomials is countable, and each corresponding extension has finite dimension, so the algebraic closure is countably spanned. Its dimension cannot be finite because $X^n-p$ is Eisenstein for every $n$.

**(b)** Enumerate a basis and let $V_n$ be the span of its first $n$ elements. Each $V_n$ is complete and hence closed, since finite-dimensional spaces over $\mathbb Q_p$ are complete. Its interior is empty: an open ball around zero in a linear subspace would, by scaling, contain a scalar multiple of every vector and force the subspace to be the entire space. Thus the complements of the $V_n$ are dense and open, yet their intersection is empty because every vector is a finite linear combination. Baire's theorem rules out completeness.
