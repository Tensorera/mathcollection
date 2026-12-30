# GTM176 · Problem 10-2

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

$S=S_\Pi$ with the induced metric $\widehat g$. The radial geodesics of $M$ starting at $p$ tangent to $\Pi$ lie in $S$ and are geodesics of $S$. So normal coordinates of $M$ restricted to $\Pi$ are normal coordinates $(x^1,x^2)$ on $S$ centered at $p$, and the geodesic disk of radius $r$ is $|x|\lt r$. The Gaussian curvature of $S$ at $p$ is $K=\sec(\Pi)$, by definition of $\sec(\Pi)$. By Problem 10-1 for $S$ the determinant is

```math
\det\widehat g=1-\tfrac13\sum_{i,k,l}\widehat R_{ikli}x^kx^l+O(|x|^3)=1-\tfrac13K|x|^2+O(|x|^3),
```

because $\sum_i\widehat R_{ikli}=\widehat R_{kl}=K\delta_{kl}$ at $p$. So $\sqrt{\det\widehat g}=1-\frac16K|x|^2+O(|x|^3)$ and

```math
A(r)=\int_{|x|<r}\sqrt{\det\widehat g}\,dx=\pi r^2-\frac K6\int_0^{2\pi}\int_0^r\rho^3d\rho\,d\theta+O(r^5)=\pi r^2-\frac{\pi K}{12}r^4+O(r^5).
```

(Problem 8-21 is used here only in the form $\int_{\mathbb S^1}|x|^2=2\pi$.) Hence

```math
\sec(\Pi)=\lim_{r\searrow0}\frac{12\big(\pi r^2-A(r)\big)}{\pi r^4}.\qquad\blacksquare
```
