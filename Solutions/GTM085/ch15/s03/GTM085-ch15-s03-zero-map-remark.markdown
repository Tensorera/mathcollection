# 15.3.6, Remark (b)

**Label:** 15.3.6, Remark (b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L237)

Let $D=\beta(\mathbb Z)\cap\mathbb Z$ be Sidon and suppose every finite-value fiber has at most $B$ elements. For $1<p\leq\infty$ the restriction theorem gives $\sum_n|\widehat f(\beta(n))|^2\leq B\sum_{m\in D}|\widehat f(m)|^2\leq C\|f\|_p^2$. Thus $T_\beta f\in L^2$, and the claim follows for $1<q\leq2$.

**Source defect.** The conclusion for all $q>2$ is false. Take a bijection $\beta:\mathbb Z\to D$ onto an infinite Sidon set. Choose $h\in L^2\setminus L^q$, for example a function equal to $|x|^{-a}$ near zero with $1/q\leq a<1/2$. Prescribe $\widehat f(\beta(n))=\widehat h(n)$ and zero outside $D$. Riesz–Fischer gives $f\in L^2$, and 15.3.1 even puts this $f$ in every finite $L^p$. But $T_\beta f=h\notin L^q$. The missing sufficient assumption for the original argument is that the active domain $\beta^{-1}(\mathbb Z)$ also be Sidon. In that case the resulting $L^2$ function is spectral on a Sidon set, whence it belongs to every finite $L^q$.
