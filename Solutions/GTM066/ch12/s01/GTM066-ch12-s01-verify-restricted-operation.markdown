# Section 12.1, Restricted Lie algebra operation verification

**Label:** Section 12.1, Restricted Lie algebra operation verification

**Source:** [Invariant Operators and Lie Algebras, lines 29–35](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch12-s01-invariant-operators-and-lie-algebras.tex#L29)

**Status:** Solved

Assume $\operatorname{char}k=p>0$. Iterating the Leibniz rule gives $D^n(ab)=\sum_{j=0}^n\binom nj D^j(a)D^{n-j}(b)$ by induction using Pascal's identity. At $n=p$ the interior coefficients vanish. Thus $D^p$ is a derivation, and it is left-invariant because the invariant operators are closed under composition.

**(iv)** A scalar commutes with every $k$-linear operator, so $(\lambda D)^p=\lambda^pD^p$.

**(v)** On the associative algebra of endomorphisms let $L_X$ and $R_X$ denote left and right multiplication by $X$. They commute, and $\operatorname{ad}X=L_X-R_X$. The binomial theorem in characteristic $p$ gives $(\operatorname{ad}X)^p=L_X^p-R_X^p=\operatorname{ad}(X^p)$. Applying both sides to $Y$ proves the iterated bracket identity.

**(vi)** Introduce a central variable $t$ and put $Z=tX+Y$. Write $Z^p=t^pX^p+Y^p+\sum_{i=1}^{p-1}t^i s_i$. Formal differentiation in the associative polynomial algebra gives

```math
\sum_{i=1}^{p-1}i t^{i-1}s_i=\sum_{j=0}^{p-1}Z^{p-1-j}XZ^j=(\operatorname{ad}Z)^{p-1}(X).
```

For the last equality expand $(L_Z-R_Z)^{p-1}$ and use $(-1)^j\binom{p-1}{j}=1$ in $k$, which follows by reducing the numerator of the binomial coefficient modulo $p$. The right side is an iterated bracket of $tX+Y$ with $X$. Its coefficients are fixed linear combinations of brackets in $X,Y$. For $1\le i<p$ the scalar $i$ is invertible, so $s_i$ is $1/i$ times the coefficient of $t^{i-1}$ in that bracket expression. Putting $t=1$ yields $(X+Y)^p=X^p+Y^p+\sum_i s_i$, proving precisely the existence of the asserted universal bracket expression.
