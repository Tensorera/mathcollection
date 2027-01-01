# 12.9.7 (verification of (12.9.4))

**Label:** 12.9.7 (verification of (12.9.4))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s09-the-theorem-of-marcel-riesz.tex#L76-L91)

For real $f$ the correct symmetry is $\widehat f(-n)=\overline{\widehat f(n)}$. Line 88 omits the conjugation, which is necessary even for $f(x)=\sin x$. With $g=H*f$, one has

```math
\widehat g(-n)=i\operatorname{sgn}(n)\widehat f(-n)=\overline{-i\operatorname{sgn}(n)\widehat f(n)}=\overline{\widehat g(n)}.
```

Thus $g$ is real-valued. For $h=f+ig$, the coefficient at $n$ is $(1+\operatorname{sgn}n)\widehat f(n)$. It is zero for negative $n$, unchanged at zero, and doubled for positive $n$. Therefore $h=\widehat f(0)+2\sum_{n>0}\widehat f(n)e_n$, exactly (12.9.4).
