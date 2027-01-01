# 12.4.3(2)

**Label:** 12.4.3(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s04-differentiation-of-distributions.tex#L54-L95)

Write $m(v)=\widehat v(0)$ and $Jv(x)=\int_0^x(v(y)-m(v))\,dy$. The integrand has zero integral over a period, so $Jv$ is periodic. On one period $\|Jv\|_\infty\leq4\pi\|v\|_\infty$, $\|DJv\|_\infty\leq2\|v\|_\infty$, and $D^pJv=D^{p-1}v$ for $p\geq2$. These estimates prove continuity of the linear endomorphism $J$ of $C^\infty$. Thus $A\circ J$ is a distribution.

Necessarily $DF(1)=0$. Conversely assume $A(1)=0$ and choose any scalar $c$. Put $F(v)=c\,m(v)-A(Jv)$. Since $m(Du)=0$ and $JDu=u-u(0)1$, we obtain $DF(u)=A(u-u(0)1)=A(u)$. Also $F(1)=c$ since $J1=0$. If $DF=A$ already, applying it to $Jv$ gives $F(v)-m(v)F(1)=-A(Jv)$. Hence the displayed family exhausts all solutions, and any two differ by a constant distribution.
