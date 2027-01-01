# 15.2.7

**Label:** 15.2.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L257) · [Drury interpolation](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L194-L201)

Let $E_1,E_2$ be Sidon. Replace $E_2$ by $E_2\setminus E_1$, preserving its Sidon property, so the pieces are disjoint. Ignore empty pieces. Fix $0<\eta<1$. For bounded $h$ on $E_1\cup E_2$ with norm $M>0$ apply Drury's theorem on each piece to $h|E_j/M$. After multiplying by $M$ there are measures $\mu_j$ interpolating $h$ on $E_j$, of norm at most $C_jM$, and with coefficients bounded by $\eta M$ outside $E_j$. Thus $\mu_1+\mu_2$ has norm at most $(C_1+C_2)M$ and approximates $h$ on the union with error at most $\eta M$. For zero input take the zero measure.

Start with $h_0=h$. At step $k$ choose such a sum $\nu_k$ for $h_k$ and set $h_{k+1}=h_k-\widehat\nu_k|_{E_1\cup E_2}$. Induction gives $\|h_k\|_\infty\leq\eta^kM$ and $\|\nu_k\|\leq(C_1+C_2)\eta^kM$. The series of measures converges in variation and Fourier coefficients converge uniformly. Telescoping gives $\widehat{\sum_k\nu_k}|_{E_1\cup E_2}=h$. Criterion 15.1.4(d) proves the union Sidon. Induction now treats any finite union.
