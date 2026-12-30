# GTM128 · A.12

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

Let $\partial_{\bar z}=\frac12(\partial_x+i\partial_y)$, $\varphi\in C_0^\infty(\mathbb R^2)$. $\frac1z$ is locally integrable, so

```math
\Bigl\langle\partial_{\bar z}\frac1z,\varphi\Bigr\rangle=-\int\frac1z\partial_{\bar z}\varphi\,dx\,dy=-\lim_{\varepsilon\to0}\int_{|z|>\varepsilon}\partial_{\bar z}\Bigl(\frac\varphi z\Bigr)dx\,dy,
```

because $\partial_{\bar z}\frac1z=0$ for $z\ne0$. Green's Theorem in complex form is $\int_D\partial_{\bar z}F\thinspace dx\thinspace dy=\frac1{2i}\oint_{\partial D}F\thinspace dz$, with $D$ to the left of $\partial D$. For $D=\lbrace |z|\gt \varepsilon\rbrace$ the circle is traversed clockwise. So

```math
-\int_{|z|>\varepsilon}\partial_{\bar z}\Bigl(\frac\varphi z\Bigr)dx\,dy=\frac1{2i}\oint_{|z|=\varepsilon}\frac{\varphi(z)}zdz=\frac12\int_0^{2\pi}\varphi(\varepsilon e^{i\theta})d\theta\to\pi\varphi(0)
```

(circle counterclockwise). So $\partial_{\bar z}\frac1z=\pi\delta$. $\square$
