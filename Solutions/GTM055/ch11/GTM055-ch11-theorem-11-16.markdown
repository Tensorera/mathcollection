# Chapter 11 · Theorem 11.16.

**Label:** Theorem 11.16.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L492-L526)

**Status:** Solved

Let $q$ be the given quasinorm. For a fixed scalar $a$ choose an integer $m\ge\max(1,|a|)$. Writing $az$ as a sum of $m$ copies of $(a/m)z$ gives $q(az)\le m q(z)$. Thus termwise scalar multiples and sums of Cauchy sequences are Cauchy. The reverse triangle inequality $|q(x_n)-q(x_j)|\le q(x_n-x_j)$ makes the numerical sequence Cauchy. Its limit $v_0(x)$ is nonnegative, and passage to limits gives $v_0(x+y)\le v_0(x)+v_0(y)$ and $v_0(ax)\le v_0(x)$ for $|a|\le1$. In the normed case the exact identity $v_0(ax)=|a|v_0(x)$ passes to the limit as well.

The bound for arbitrary $a$ and subadditivity show that $M=\{x:v_0(x)=0\}$ is a linear manifold in the sequence space $\mathcal C$ (the source incorrectly says in $E$). The reverse triangle inequality for $v_0$ makes it constant on cosets of $M$. Its quotient value is definite. For a scalar null sequence $a_k$ choose $N$ with $q(x_n-x_N)<\varepsilon/2$ for $n\ge N$. Eventually $|a_k|\le1$ and $q(a_kx_N)<\varepsilon/2$. Then $q(a_kx_n)\le q(x_n-x_N)+q(a_kx_N)<\varepsilon$ for all such $n$. Passing to the limit in $n$ gives the remaining quasinorm axiom.

Constant sequences give a linear isometry $j:E\to\mathcal C/M$. For a Cauchy sequence $x_n$, $q_0([x]-j(x_m))=\lim_n q(x_n-x_m)\to0$, proving density. For any Cauchy sequence $u_m$ in the quotient choose $y_m\in E$ with $q_0(u_m-j(y_m))<1/m$. Then $y_m$ is Cauchy and $u_m\to[(y_m)]$. This proves completeness. For two completions the identification of their dense copies extends by Cauchy limits to an onto isometry. Continuity of addition and scalar multiplication passes linearity to the extension and density forces uniqueness.
