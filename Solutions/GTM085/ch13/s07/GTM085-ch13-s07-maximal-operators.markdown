# 13.7.4 (quasilinearity of the majorant operators)

**Label:** 13.7.4 (quasilinearity of the majorant operators)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s07-operators-of-weak-type.tex#L122-L134)

For either family of linear operators $A_N=s_N$ or $A_N=\sigma_N$, write $A^*f(x)=\sup_N|A_Nf(x)|$. Each $A_Nf$ is a trigonometric polynomial when $f\in L^1$, so the countable supremum is measurable with values in $[0,\infty]$.

For scalars $a,b$ and functions $f,g\in L^1$, linearity and the triangle inequality give $|A_N(af+bg)(x)|\leq|a|A^*f(x)+|b|A^*g(x)$ for every $N$. Taking the supremum proves the quasilinear bound with $\kappa=1$. In particular $A^*(af)=|a|A^*f$, with the zero scalar case handled directly. The constant one is optimal by taking $f=1$ and $g=0$. Neither majorant is linear, since $A^*(-1)=A^*(1)=1$, whereas a linear map would send $-1$ to the negative of its value at one.
