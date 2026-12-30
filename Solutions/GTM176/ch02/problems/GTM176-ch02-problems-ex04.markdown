# GTM176 · Problem 2-4

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

$\Phi(\rho,\omega)=\rho\omega$ is smooth with the smooth inverse $x\mapsto(|x|,x/|x|)$, so it is a diffeomorphism.

At $(\rho,\omega)$ let $(s,v)\in T_\rho\mathbb R^+\oplus T_\omega\mathbb S^{n-1}$, $v\in\mathbb R^n$, $v\perp\omega$. Taking the curve $(\rho+ts,\omega(t))$ with $\omega'(0)=v$ we get $d\Phi(s,v)=s\omega+\rho v$. Hence

```math
|d\Phi(s,v)|^2=s^2|\omega|^2+2s\rho\,\omega\cdot v+\rho^2|v|^2=s^2+\rho^2|v|^2 ,
```

which is the square of the norm of $(s,v)$ in the warped product metric $d\rho^2\oplus\rho^2\mathring g$. By polarization $\Phi^\ast \overline g=d\rho^2\oplus\rho^2\mathring g$. $\blacksquare$
