# GTM164 · Exercise A.10

- **Statement:** [back01-s11-a-10-exercises.tex](../../../ConvertedLatex%28EN%29/GTM164/chapters/back01-s11-a-10-exercises.tex)
- **Status:** Solved
- **Statement issue:** The condition is f(1)≠0 (for complex-valued functions; for integer-valued functions f(1)=±1). For example f=2δ has the inverse ½δ, but f(1)=2.

If $f\ast g=\delta$, $f(1)g(1)=1$, so $f(1)\neq0$. Conversely let $f(1)\neq0$. Define $g(1)=\frac1{f(1)}$ and recursively for $n\gt 1$ $g(n)=-\frac1{f(1)}\sum_{d\mid n,\thinspace d\gt 1}f(d)g(\frac nd)$. Then $(f\ast g)(1)=1$ and $(f\ast g)(n)=0$ for $n\gt 1$. The convolution is commutative, so $g$ is the inverse of $f$. In particular every $f$ with $f(1)=1$ is invertible. $\blacksquare$
