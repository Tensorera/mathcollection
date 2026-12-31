# Chapter 18 · Example I.

**Label:** Example I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L722-L748)

**Status:** Solved

For $K=\{r\le|z|\le R\}$, the unbounded complementary component is $\{|z|>R\}$, so $\widehat K=\{|z|\le R\}$ and its boundary is $C_R$. Proposition 18.13 and Example F identify $P(K)$ with the restrictions of the disk algebra of radius $R$.

Let $f\in A(K)$. Its Laurent series on $r<|z|<R$ splits as $f_+(z)=\sum_{n\ge0}a_nz^n$ and $f_-(z)=\sum_{n\ge1}a_{-n}z^{-n}$. The first is analytic on $|z|<R$, the second on $|z|>r$ and vanishes at infinity. On the outer circle extend $f_+$ by $f-f_-$, continuous there because $f_-$ is analytic across that circle. At the inner circle extend $f_-$ by $f-f_+$ for the same reason. Thus $f_+$ belongs to the disk algebra of radius $R$ and can be uniformly approximated there by polynomials $p_n$.

Define $H(w)=f_-(1/w)$ for $0<|w|\le1/r$ and $H(0)=0$. The negative-power series shows analyticity at zero, and the extension gives continuity on the closed disk. Approximate $H$ uniformly by polynomials $s_n$ and replace them by $s_n-s_n(0)$, which still converge uniformly and have zero constant term. Substitution $w=1/z$ gives finite sums $q_n$ of strictly negative powers converging uniformly to $f_-$ on $|z|\ge r$. Hence $p_n+q_n\to f$ uniformly on $K$. Reindexing by degree and allowing zero coefficients gives the displayed Laurent-polynomial form. The only possible poles are zero and infinity.
