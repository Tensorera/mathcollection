# GTM176 · Problem 8-7

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Parametrize $M_w$ by $X(z,\theta)=(\rho(z)\cos\theta,\rho(z)\sin\theta,z)$, $\rho(z)=w\cosh(z/w)$. Let $q=\sqrt{1+\rho'^2}$ and $N=\frac1q(-\cos\theta,-\sin\theta,\rho')$. Then $X_{zz}=(\rho''\cos\theta,\rho''\sin\theta,0)$, $X_{\theta\theta}=(-\rho\cos\theta,-\rho\sin\theta,0)$, $\langle X_{z\theta},N\rangle=0$, and

```math
g=q^2dz^2+\rho^2d\theta^2,\qquad h_{zz}=-\frac{\rho''}q,\qquad h_{\theta\theta}=\frac\rho q .
```

So $2H=\frac{h_{zz}}{q^2}+\frac{h_{\theta\theta}}{\rho^2}=\frac1q\Big(\frac1\rho-\frac{\rho''}{1+\rho'^2}\Big)$. Here $\rho'=\sinh(z/w)$, $1+\rho'^2=\cosh^2(z/w)$, $\rho''=\frac1w\cosh(z/w)$, so $\rho\rho''=\cosh^2(z/w)=1+\rho'^2$ and $H=0$. $\blacksquare$
