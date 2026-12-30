# GTM039 · 1.6.D

- **Statement:** [ch01-s06-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s06-ex01-exercises.tex)
- **Status:** Solved

**a.** $A$ is a commutative algebra with unit $1$, and $f\mapsto f^\ast$ is an involution ($f^\ast$ is the polynomial with the conjugate coefficients). $\Vert \cdot\Vert$ is a norm, since a polynomial that vanishes on $[0,1]$ is $0$. Clearly $\Vert fg\Vert \le\Vert f\Vert \Vert g\Vert$ and $\Vert f^\ast f\Vert =\sup_{[0,1]}|f(t)|^2=\Vert f\Vert ^2$. $A$ is not complete: the partial sums of $e^t=\sum t^n/n!$ form a Cauchy sequence, and if they had a limit $g\in A$, then $g(t)=e^t$ on $[0,1]$, which is impossible for a polynomial (its derivatives of high order vanish).

**b.** $\rho(f)=f(2)$ is linear, and $\rho(f^\ast f)=|f(2)|^2\ge0$. For $f_n(t)=t^n$, $\Vert f_n\Vert =1$ but $\rho(f_n)=2^n$. So $\rho$ is not continuous. (So completeness cannot be omitted in 1.6.2.) $\blacksquare$
