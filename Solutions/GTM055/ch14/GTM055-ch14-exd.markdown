# Chapter 14 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L22-L32)

**Status:** Solved

(i) For a functional $f$ let $f_j=f\circ J_j$, where $J_j$ is the coordinate inclusion. Then $f(x)=\sum_jf_j(x_j)$. Put $a_j=\|f_j\|$. Hölder gives $|f(x)|\leq\|a\|_q\|x\|_p$, with $q=\infty$ for $p=1$. Conversely choose nonnegative $t_j$ of $p$-norm one maximizing $\sum_jt_ja_j=\|a\|_q$ by finite-dimensional duality. For each nonzero $a_j$ choose a unit vector $u_j$ and adjust its phase so that $f_j(u_j)>a_j-\varepsilon$ is real. For zero components take $u_j=0$. The vector with coordinates $t_ju_j$ has norm at most one, giving $\|f\|\geq\|a\|_q-\varepsilon\sum_jt_j$. Let $\varepsilon$ decrease to zero. This proves the natural isometric identification, including the maximum norm for $p=1$.

(ii) The same restriction to any finite set $A\subset\Gamma$ gives $\|(\|f_\gamma\|)_{\gamma\in A}\|_q\leq\|f\|$. Thus the full family of norms is bounded for $p=1$, and is $q$-summable for $1<p<\infty$. Conversely such a family defines $f(x)=\sum_\gamma f_\gamma(x_\gamma)$ by absolute convergence and Hölder on finite sets. Its norm is bounded by the corresponding family norm, and finite restrictions give equality by taking suprema. Finite-support families are dense in $\mathcal K_p$ for finite $p$, since the sum of the omitted $p$th powers can be made arbitrarily small. Hence every functional agrees with its coordinate formula everywhere. The dual is the bounded product of the $E_\gamma^*$ for $p=1$ and their $q$-sum otherwise.
