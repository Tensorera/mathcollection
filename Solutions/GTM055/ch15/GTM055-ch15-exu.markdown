# Chapter 15 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L234-L275)

**Status:** Solved

A compactly supported $C^1$ function has bounded derivative, and the fundamental theorem of calculus gives $(\varphi(s+h)-\varphi(s))/h=\int_0^1\varphi'(s+th)\,dt$. Its modulus is at most $\|\varphi'\|_\infty$ for every nonzero $h$, and it tends pointwise to $\varphi'(s)$. For fixed $s$ and $|h|<1$, the quotient with argument $s-t$ is supported in a common compact interval of $t$. Multiplication by $f(t)$ therefore gives an integrable majorant $\|\varphi'\|_\infty|f(t)|$ restricted to that interval. Dominated convergence gives the stated derivative of $g$.

(i) The same one-coordinate argument applied successively to derivatives of $\varphi_r$ gives $D^\alpha g(x)=\int f(y)D^\alpha\varphi_r(x-y)\,dy$ for every multi-index. For $x$ in a fixed compact neighborhood all integrands are dominated by a constant times $|f|$ on a common compact set. Dominated convergence also gives continuity of each derivative. The kernel is real, nonnegative, integrates to one and vanishes outside the radius-$r$ ball about $x$ in the integration variable. Hence real inputs give real outputs and the stated inequalities follow by integrating $c\leq f\leq d$. For complex inputs use $|g(x)-\lambda_0|\leq\int|f(y)-\lambda_0|\varphi_r(x-y)\,dy\leq a$. The constant case follows as well.

(ii) Choose $0<r<\varepsilon$ and set $\varphi=\chi_K*\varphi_r$. It is smooth, takes values between zero and one, and is supported in the compact closed $r$-neighborhood of $K$, contained in $U$. For $x\in F$ its radius-$r$ ball lies in $K$, so (i) gives $\varphi(x)=1$. This proves both bounds.

(iii) For each point of $K$ choose a ball whose concentric ball of three times the radius has closure in some $U_i$. Extract a finite cover by the smaller balls. For each such ball of radius $s$, convolve the indicator of its concentric closed radius-$2s$ ball with a nonnegative normalized smooth kernel of radius $s/2$. The resulting bump is one on the smaller ball, lies between zero and one and has compact support inside the corresponding $U_i$. Group these bumps by their assigned index and put $b_i=1-\prod_j(1-b_{ij})$ within each finite group, taking $b_i=0$ for an empty group. Thus $0\leq b_i\leq1$, each support is compactly contained in $U_i$, and at every point of $K$ some $b_i$ equals one. Define $\varphi_i=b_i\prod_{j<i}(1-b_j)$. Then $\sum_i\varphi_i=1-\prod_i(1-b_i)$ is at most one everywhere and one on $K$. All support, smoothness and positivity requirements follow from the construction.

The auxiliary $\psi_0$ of the printed hint need not be a test function, since its defining set can be unbounded. The construction above uses only compactly supported bumps.
