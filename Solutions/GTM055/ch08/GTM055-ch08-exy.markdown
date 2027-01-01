# Chapter 8 · Y.

**Label:** Y.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L292-L304)

**Status:** Solved

Let $K$ be a Lipschitz constant. On any $[u,v]$ the variation is bounded by $K(v-u)$ by summing the increment bounds. Thus $\alpha$ is continuous and of bounded variation, and Proposition 8.14 gives an almost everywhere derivative. Define $\beta$ to be this derivative where it exists and zero elsewhere, using a measurable representative from the limits of difference quotients. Its modulus is bounded by $K$. For fixed $t>a$, take nested partitions of $[a,t]$ of mesh tending to zero. Their interval slopes, set to zero on the finitely many nodes, have modulus at most $K$. At each differentiability point outside all nodes a slope is the convex combination of the left and right difference quotients based there, hence tends to $\alpha'$. The integrals of the slopes telescope to $\alpha(t)-\alpha(a)$. Bounded convergence yields (11), also trivial at $a$.

Conversely (11) gives $|\alpha(t)-\alpha(s)|\le\|\beta\|_\infty|t-s|$. By the first part the same representation holds with $\alpha'$ in place of $\beta$. Thus $h=\beta-\alpha'$ has integral zero on every interval. The finite complex measure $E\mapsto\int_E h\,du$ vanishes on all Borel sets by A, then on all Lebesgue measurable sets by completion and absolute continuity. Taking the positive and negative level sets of the real and imaginary parts gives $h=0$ almost everywhere.
