# Chapter 13 · Example F.

**Label:** Example F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L497)

**Status:** Solved

If $f_n\to f$ in $E$ and $mf_n\to g$ in $F$, continuity of each point evaluation gives $g(x)=\lim_n m(x)f_n(x)=m(x)f(x)$ for every $x$. Thus the everywhere-defined linear multiplier has closed graph and is bounded. For sequence multipliers testing $e_n$ gives $|\lambda_n|\leq\|L\|$.

The printed norm equality requires a qualification. Write $q=p'$. If $p\leq q$, then $\|x\|_q\leq\|x\|_p$ by normalizing to $\|x\|_p=1$ and comparing powers coordinatewise. Consequently $\|L\|=\|\lambda\|_\infty$ in this case.

If $q<p$, put $1/r=1/q-1/p$. Hölder's inequality gives $\|Lx\|_q\leq\|\lambda\|_r\|x\|_p$ whenever the right side is finite. On any finite index set $A$ take $x_n=|\lambda_n|^{r/p}$ on $A$ and zero elsewhere. When $\sum_A|\lambda_n|^r>0$ the norm ratio equals $(\sum_A|\lambda_n|^r)^{1/r}$ because $q(1+r/p)=r$. Boundedness forces these partial norms to be bounded, giving $\lambda\in\ell_r$ and $\|L\|=\|\lambda\|_r$. In particular $p=2,q=1$ and $\lambda=(1,1,0,\ldots)$ give norm $\sqrt2$ and supremum one, disproving the unrestricted equality.
