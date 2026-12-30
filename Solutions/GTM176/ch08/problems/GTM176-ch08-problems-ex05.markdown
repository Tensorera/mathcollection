# GTM176 · Problem 8-5

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

By Problem 8-1(b) with $n=2$ the Gaussian curvature at a point with $x^2+y^2=r^2$ is $K=\frac{4}{(1+4r^2)^2}$. By the Theorema Egregium it is preserved by isometries of $S$.

*At a point $p$ with $r\gt 0$:* $K$ is a function of $r$ with $dK/dr\neq0$ for $r\gt 0$, and $r$ is a smooth function on $S\setminus\lbrace 0\rbrace$ with $dr\neq0$. So $\mathop{\mathrm{grad}}K|_ p\neq0$. Let $\varphi$ be an isometry of $S$ with $\varphi(p)=p$. $K\circ\varphi=K$, so $d\varphi_p$ fixes $\mathop{\mathrm{grad}}K|_ p$. So no isometry takes the unit vector in the direction of $\mathop{\mathrm{grad}}K|_ p$ to a different one, and $S$ is not isotropic at $p$.

*At the vertex $0$:* the rotations about the $z$-axis are isometries of $S$ fixing $0$ and act transitively on the unit vectors of $T_0S$. So $S$ is isotropic at $0$ and only there. $\blacksquare$
