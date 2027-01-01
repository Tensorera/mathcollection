# Chapter 9 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L50-L94)

**Status:** Solved

(i) Decompose $\zeta$ into a linear combination of the four finite positive Jordan measures of its real and imaginary parts. Problem C applied to those measures gives measurability of $\zeta(G_x)$, and the same argument gives measurability of $\xi(G^y)$. The section-integrability domain is $A=\{x:\int|f(x,y)|\,d|\zeta|(y)<\infty\}$, measurable by C. On $A$, simple approximants $s_n\to f$ with $|s_n|\le|f|$ have measurable section integrals converging to $g$ by complex dominated convergence. This proves the assertion for $g$ and, reversing the roles, for $h$.

(ii) Define $\eta(G)=\int\zeta(G_x)\,d\xi(x)$. The integrand is bounded by $|\zeta|(Y)$. For disjoint $G_j$ the section masses of the finite unions converge to the section mass of the union and have this same bound. Dominated convergence proves additivity over the sequence. The rectangle identity follows directly and 8A gives uniqueness. For every $G$, $|\eta(G)|\le\int|\zeta|(G_x)\,d|\xi|(x)=(|\xi|\times|\zeta|)(G)$. Taking partition sums gives the same bound for $|\eta|$. On $E\times F$ use the grid partition from arbitrary finite partitions $E_i,F_j$ of the sides. Its absolute mass sum is $(\sum_i|\xi(E_i)|)(\sum_j|\zeta(F_j)|)$. Taking suprema gives the reverse inequality on rectangles. Uniqueness for finite measures extends equality everywhere.

(iii) By (ii) and Tonelli, $H(x)=\int|f(x,y)|\,d|\zeta|(y)$ is integrable against $|\xi|$. Hence $g$ exists almost everywhere, and its zero extension on the exceptional measurable null set is measurable with $|g|\le H$. For the approximants of (i) the identity holds by the definition of $\eta$ and linearity. Their section integrals converge almost everywhere to $g$ and are bounded by $H$. Dominated convergence in the outer integral and in the product integral proves the first equality. The reversed construction gives the same product by rectangle uniqueness and proves the second equality.
