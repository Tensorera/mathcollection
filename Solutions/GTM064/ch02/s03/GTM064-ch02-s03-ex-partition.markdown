# GTM064 · Chapter 2 · 2.3.6. (partition estimate)

- **Label:** 2.3.6. (partition estimate)
- **Statement:** [§2.3.6, line 130](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch02-s03-fourier-coefficients-and-their-elementary-properties.tex#L130)
- **Status:** Solved

For $n\ne0$ put $g(x)=e^{-inx}/(-in)$. On each partition interval $[x_{j-1},x_j]$, $g(x_j)-g(x_{j-1})=\int_{x_{j-1}}^{x_j}e^{-inx}\,dx$. Thus the difference in the display is the normalized sum of the integrals of $(f(x)-f(x_j))e^{-inx}$ on those intervals. Its absolute value is at most $\omega_f(\delta)$, where $\delta$ is the mesh and $\omega_f$ is the uniform modulus of continuity. This tends to zero independently of $n$.

Expanding the finite sum and collecting coefficients of $g(x_j)$ gives the two endpoint terms $f(2\pi)g(2\pi)-f(x_1)g(0)$ and the interior terms $-(f(x_{j+1})-f(x_j))g(x_j)$. Periodicity combines the endpoints, whose absolute contribution is at most $\omega_f(\delta)/|n|$. The interior sum is bounded by $V(f)/|n|$ for bounded variation $f$, yielding the displayed bound in the limit.
