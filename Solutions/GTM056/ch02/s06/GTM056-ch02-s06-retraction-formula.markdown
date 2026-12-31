# §6, Retraction formula in the proof of Theorem 6.1

**Label:** §6, Retraction formula in the proof of Theorem 6.1

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch03-s06-application-the-brouwer-fixed-point-theorem-in-dimension-2.tex#L40)

**Status:** Solved

Suppose $f:E^n\to E^n$ is continuous and fixed-point free. Put $v=x-f(x)$, so $|v|>0$. The desired exit point has the form $r(x)=x+s(x)v$ with $s(x)\ge0$. Solving $|x+sv|^2=1$ gives

```math
s(x)=\frac{-\langle x,v\rangle+\sqrt{\langle x,v\rangle^2+|v|^2(1-|x|^2)}}{|v|^2}.
```

The radicand is nonnegative and the displayed root is nonnegative. This formula is continuous because the denominator never vanishes. For interior $x$ the other root is negative. If $|x|=1$, then $\langle x,v\rangle=1-\langle x,f(x)\rangle>0$, since equality in Cauchy–Schwarz together with $|f(x)|\le1$ would give $f(x)=x$. Thus $s(x)=0$ on the sphere. Consequently $r$ is a continuous retraction. When $f(x)$ itself lies on the sphere, the ray can meet the sphere also at its starting point. The formula selects the exit intersection at or beyond $x$.
