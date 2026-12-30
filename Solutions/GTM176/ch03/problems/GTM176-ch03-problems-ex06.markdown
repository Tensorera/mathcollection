# GTM176 · Problem 3-6

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** "but not necessarily the same lengths" means only that lengths may differ

**First statement.** If $g_2=fg_1$, then

```math
\frac{g_2(v,w)}{|v|_{g_2}|w|_{g_2}}=\frac{f\,g_1(v,w)}{\sqrt f|v|_{g_1}\sqrt f|w|_{g_1}},
```

so the angles are equal. (Lengths differ by the factor $\sqrt f$.)

Conversely suppose the angles are equal. Let $(E_i)$ be a local orthonormal frame for $g_1$. For $i\ne j$, $E_i\perp E_j$ for $g_1$, hence for $g_2$: $g_2(E_i,E_j)=0$. Put $\lambda_i=g_2(E_i,E_i)\gt 0$. The angle $\theta\in(0,\pi/2)$ between $E_i$ and $\cos\theta E_i+\sin\theta E_j$ is the same for $g_2$:

```math
\cos\theta=\frac{\lambda_i\cos\theta}{\sqrt{\lambda_i}\sqrt{\lambda_i\cos^2\theta+\lambda_j\sin^2\theta}} .
```

So $\lambda_i\cos^2\theta+\lambda_j\sin^2\theta=\lambda_i$, i.e. $\lambda_j=\lambda_i$. So $g_2=\lambda g_1$ on the domain of the frame with $\lambda=g_2(E_1,E_1)$, a smooth positive function; $\lambda=g_2(v,v)/g_1(v,v)$ for any $v\ne0$, so it is globally defined. (For $n=1$ any two metrics are conformal, and there is nothing to prove.)

**Second statement.** A diffeomorphism $\varphi:M\to\widetilde M$ preserves angles if and only if $g$ and $\varphi^\ast \widetilde g$ define the same angles, because the angle of $v,w$ for $\varphi^\ast \widetilde g$ is the angle of $d\varphi v,d\varphi w$ for $\widetilde g$. By the first statement this is equivalent to $\varphi^\ast \widetilde g=fg$, i.e. $\varphi$ is a conformal equivalence. $\blacksquare$
