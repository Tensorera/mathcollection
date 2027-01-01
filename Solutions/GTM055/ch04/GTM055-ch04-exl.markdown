# Chapter 4 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L146-L162)

**Status:** Solved

By [Problem K](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L141), $\sigma((x_n),(y_n))=\lim_n\rho(x_n,y_n)$ is a pseudometric on the Cauchy sequences. Its zero-distance relation is precisely equiconvergence. Reflexivity and symmetry follow from the pseudometric axioms, and transitivity follows from its triangle inequality. By the quotient construction of [Problem G](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L109-L115), $\widetilde\rho([x_n],[y_n])=\lim_n\rho(x_n,y_n)$ is a well-defined metric.

For constant sequences the limit distance is $\rho(x,y)$, so $\varphi$ is an isometry. Given $p=[x_n]$, we have $\widetilde\rho(\varphi(x_k),p)=\lim_n\rho(x_k,x_n)$. For every $\varepsilon>0$, the Cauchy condition bounds this limit by $\varepsilon/2$ for all sufficiently large $k$. Thus $\varphi(x_k)\to p$, proving density.

If $p_k$ is Cauchy in the quotient, choose $a_k\in X$ with $\widetilde\rho(p_k,\varphi(a_k))<1/k$. The triangle inequality shows that $\varphi(a_k)$ and hence $a_k$ are Cauchy. The preceding paragraph gives $\varphi(a_k)\to[a_k]$, and the approximation gives $p_k\to[a_k]$. This proves completeness. The isometry fixing the dense original space is unique by [Problem I](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L125). If $X$ was complete, every Cauchy sequence is equiconvergent with its constant limit sequence, so $\varphi$ is onto. The empty space gives the empty completion directly.
