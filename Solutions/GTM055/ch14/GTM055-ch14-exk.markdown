# Chapter 14 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L125-L127)

**Status:** Solved

(i) Suppose $\varphi$ is positive and $\varphi(e)=1$. Decomposing real sequences into positive and negative parts shows that $\varphi$ is real on real sequences. Given $x$, choose a unit scalar $u$ with $u\varphi(x)=|\varphi(x)|$. Then $|\varphi(x)|=\varphi(\operatorname{Re}(ux))\leq\|x\|_\infty$, by order preservation. Evaluation on $e$ gives norm one.

Conversely suppose the norm is one. A closed disc containing all coordinates of $x$ with center $a$ and radius $r$ satisfies $|\varphi(x)-a|\leq\|x-ae\|_\infty\leq r$. For a real sequence $y$, use centers $it$ with real $t$ to get $|\varphi(y)-it|^2\leq\|y\|_\infty^2+t^2$. Letting $t$ tend to both infinities forces $\operatorname{Im}\varphi(y)=0$. If $0\leq y\leq Me$, use the disc with center $M/2$ and radius $M/2$ to conclude $\varphi(y)\geq0$. Thus $\varphi$ is positive.

(ii) A Banach generalized limit has ordinary norm one and fixes $e$, so (i) shows that its restriction $\varphi_0$ is real-valued. Complex linearity gives $\varphi(x+iy)=\varphi_0(x)+i\varphi_0(y)$ for real $x,y$. Shift invariance restricts to (13). Moreover for every shift average $A$, positivity gives $\varphi_0(x)=\varphi_0(Ax)\leq\sup_n(Ax)_n$, so $\varphi_0\leq p_0$.

The converse as printed with (13) alone is false. The zero functional is shift invariant and its complexification has norm zero. The intended condition is (19) of J, as indicated by the final parenthesis. With this correction J gives positivity, normalization, agreement with ordinary limits and shift invariance. The complexification $\Phi$ is positive with $\Phi(e)=1$, hence has norm one by (i). For every average $A$, $|\Phi(z)|=|\Phi(Az)|\leq\|Az\|_\infty$. Taking the infimum gives $|\Phi(z)|\leq\sigma(z)$, with equality at $e$. Thus it is a Banach generalized limit, and the asserted correspondence holds with (19).
