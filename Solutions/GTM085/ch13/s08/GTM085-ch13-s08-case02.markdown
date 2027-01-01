# 13.8.1(2)

**Label:** 13.8.1(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L194) · [Theorem hypotheses](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L6-L20) · [Exercise 13.11](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-ex01-exercises.tex#L145-L154)

Here $p_0=p_1=p$, $q_0<\infty$ and $q_1=\infty$. Thus $q=q_0/t>q_0$. Set $F=\|f\|_p$. The second endpoint gives $\|Tf\|_\infty\leq A_1F$, so its distribution function vanishes above $A_1F$. The first endpoint gives $D_{Tf}(b)\leq(A_0F/b)^{q_0}$. Integrating yields

```math
\|Tf\|_q^q\leq q(A_0F)^{q_0}\int_0^{A_1F}b^{q-q_0-1}\,db=\frac q{q-q_0}A_0^{q_0}A_1^{q-q_0}F^q.
```

Taking roots and using $q_0/q=t$ gives $\|Tf\|_q\leq(q/(q-q_0))^{1/q}A_0^tA_1^{1-t}\|f\|_p$. If an endpoint constant or $F$ vanishes, the corresponding endpoint bound directly gives $Tf=0$ almost everywhere.
