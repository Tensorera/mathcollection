# Chapter 17 · Example G.

**Label:** Example G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L432-L454)

**Status:** Solved

Assume $a<b$ and $1\le p<\infty$. Continuous representatives are unique within their almost-everywhere classes. Polynomials lie in every $W_{n,p}$ and are dense in $L_p$ because continuous functions are dense by regularity and polynomials approximate them uniformly. Differentiation is unbounded in the inherited $L_p$ norm since $f_k(t)=e^{ikt}$ satisfies $\|f_k'\|_p=k\|f_k\|_p$.

For $D$, absolute continuity gives $f=f(a)+Jf'$. Thus the kernel consists of constants and the inverse of the induced derivative on the quotient by constants is $g\mapsto\pi Jg$. The occurrences of $W_{1,2}$ in the general-$p$ argument should read $W_{1,p}$, and the ambient quotient is $L_p/\mathcal N$.

More generally repeated integration gives $f=P+J^ng$ with $g=f^{(n)}$ and $P$ a polynomial of degree below $n$. Conversely these expressions belong to $W_{n,p}$ with $n$th derivative $g$. If $f_k\to f$ and $D^nf_k\to g$ in $L_p$, boundedness of $J$ gives $f_k-J^nD^nf_k\to f-J^ng$. The finite-dimensional polynomial space is closed, so the latter difference is a polynomial of degree below $n$. This proves closedness, including $n=1$.

For the displayed full norm, a Cauchy sequence has each derivative of order $j\le n$ converging in $L_p$ to some $g_j$. Closedness of $D$ applied successively to the pairs $(f_k^{(j)},f_k^{(j+1)})$ gives $Dg_j=g_{j+1}$. The absolutely continuous representatives and their integral formulas then give a $C^{n-1}$ representative of $g_0$ with the required derivatives. Componentwise convergence proves convergence in the full norm. This is a norm by Minkowski on the finite $p$-sum and uniqueness of the continuous representative.
