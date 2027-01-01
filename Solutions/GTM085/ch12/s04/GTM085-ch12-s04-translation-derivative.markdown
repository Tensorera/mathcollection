# 12.4.3(1)

**Label:** 12.4.3(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s04-differentiation-of-distributions.tex#L40-L52)

For $u\in C^\infty$ and $a\ne0$, the fundamental theorem of calculus gives

```math
\frac{T_au-u}{a}(x)=-\int_0^1u'(x-ta)\,dt.
```

After $p$ differentiations the same identity holds with $u'$ replaced by $D^{p+1}u$. Uniform continuity of each derivative on the circle shows that the difference quotient tends to $-Du$ in every derivative supremum norm, hence in $C^\infty$. Applying the continuous functional $F$ gives

```math
\left[\frac{T_{-a}F-F}{a}\right](u)=F\left(\frac{T_au-u}{a}\right)\longrightarrow-F(Du)=DF(u).
```

Since this holds for every test function, the limit is distributional.
