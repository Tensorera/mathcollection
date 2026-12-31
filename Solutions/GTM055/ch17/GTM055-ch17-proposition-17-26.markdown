# Chapter 17 · Proposition 17.26.

**Label:** Proposition 17.26.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L1219-L1229)

**Status:** Solved

Choose an envelope $\gamma$ of $\sigma(x_0)$ in $U$ and let $V$ be the open set in $U$ off its trace on which $w_\gamma=1$. This contains $\sigma(x_0)$. Choose $R$ larger than all $\|x_n\|$ and $\|x_0\|$ and large enough to contain the trace in the disk. The compact set $D=\{|z|\le R\}\setminus V$ lies in the resolvent set of $x_0$. Write $M=\max_D\|R_{x_0}(z)\|$, taking the assertion as immediate if $D$ is empty. For sufficiently large $n$, $M\|x_n-x_0\|<1/2$. The factorization

$$z1-x_n=(z1-x_0)[1-R_{x_0}(z)(x_n-x_0)]$$

and the Neumann series imply invertibility throughout $D$ and $\|R_{x_n}(z)\|\le2M$. Outside the disk invertibility holds by the choice of $R$. Thus $\sigma(x_n)\subset V$ eventually, and the same envelope works for all these elements.

The resolvent difference identity gives $\|R_{x_n}(z)-R_{x_0}(z)\|\le2M^2\|x_n-x_0\|$ on the trace. Since $f_n\to f_0$ uniformly there, $f_nR_{x_n}\to f_0R_{x_0}$ uniformly there too. The compact-uniform scalar limit is analytic, and the line integral norm estimate now gives $f_n(x_n)\to f_0(x_0)$.
