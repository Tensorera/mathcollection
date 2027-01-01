# 13.8.3 (verification following (13.8.28))

**Label:** 13.8.3 (verification following (13.8.28))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s08-the-marcinkiewicz-interpolation-theorem.tex#L419-L455)

For $0<p<1$ and $z=|f(x)|$, the inner integral is zero if $z\leq\varepsilon$. Otherwise

```math
\int_\varepsilon^\infty1_{\{t<z\}}t^{p-2}\,dt=\frac{\varepsilon^{p-1}-z^{p-1}}{1-p}\leq\frac{\varepsilon^{p-1}}{1-p}.
```

Multiplication by $|f|$ and integration give the claimed bound by $\varepsilon^{p-1}\|f\|_1/(1-p)$. The other tail integral uses $\int_\varepsilon^\infty t^{p-2}\,dt=\varepsilon^{p-1}/(1-p)$. Combining with $D_{Tf}(t)\leq\nu(Y)$ on the initial interval proves the displayed estimate in the text.

In fact the weak $(1,1)$ hypothesis alone gives a shorter bound in this range. Put $F=\|f\|_1$ and use $D_{Tf}(t)\leq\min(\nu(Y),AF/t)$. For $F>0$ splitting at $F$ gives $\|Tf\|_p^p\leq[\nu(Y)+pA/(1-p)]F^p$. For $F=0$ the weak estimate gives $Tf=0$ almost everywhere. This proves the required (13.8.26).
