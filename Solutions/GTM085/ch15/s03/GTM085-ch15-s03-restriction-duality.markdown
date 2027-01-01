# 15.3.3 (finite coefficient test)

**Label:** 15.3.3 (finite coefficient test)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L130-L151)

For $1<p<2$ and an arbitrary finite $F\subset E$, put $g(x)=\sum_{n\in F}\overline{\widehat f(n)}e^{inx}$. Then $S_F=\sum_{n\in F}|\widehat f(n)|^2=\int f(x)g(-x)\,dm(x)$. Hölder and (15.3.1) applied at $p'>2$ give

```math
S_F\leq\|f\|_p\|g\|_{p'}\leq B\sqrt{p'}\|f\|_p\sqrt{S_F}.
```

If $S_F>0$ divide by its square root, and otherwise the required inequality is immediate. Let $F$ exhaust $E$ to obtain $\|\widehat f|E\|_2\leq B\sqrt{p'}\|f\|_p$.

**Source defects.** The Hölder factor on the right of line 143 must be $\|g\|_{p'}$. With the displayed bilinear pairing $\sum\widehat f(n)c_n$, line 151 requires $c_n=\overline{\widehat f(n)}$ on the finite set, unless the coefficients happen to be real.
