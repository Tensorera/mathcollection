# 2 GAUSS' SUM

**Label:** §2 — Square of the quadratic Gauss sum

**Status:** Solved

[Source, line 10](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch01-s02-gauss-sum.tex#L10)

Let $\chi$ be the quadratic character and $e_q(t)=e^{2\pi it/q}$. In $|G|^2$ write the two nonzero variables as $uy,y$. Then

$$|G|^2=\sum_{u\ne0}\chi(u)\sum_{y\ne0}e_q((u-1)y).$$

The inner sum equals $q-1$ at $u=1$ and $-1$ elsewhere. Since $\sum_{u\ne0}\chi(u)=0$, the result is $q$. Complex conjugation followed by $m\mapsto-m$ gives $\overline G=\chi(-1)G$. Therefore $G^2=\chi(-1)q=(-1)^{(q-1)/2}q$, giving both cases.
