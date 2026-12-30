# GTM176 · Problem 2-34

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**(a)** Let $D\subseteq TM$ be a rank-1 subbundle and $g$ a Riemannian metric. Near each point there is a nonvanishing smooth section of $D$; complete it to a frame (locally) and apply Gram–Schmidt. We get a $g$-orthonormal frame $(E_i)$ with $E_1$ spanning $D$. Define $\widehat g=-(\varepsilon^1)^2+(\varepsilon^2)^2+\dots+(\varepsilon^n)^2=g-2(\varepsilon^1)^2$.

If $(\widetilde E_i)$ is another such frame, then $\widetilde E_1=\pm E_1$, and $\widetilde\varepsilon^1=\langle\widetilde E_1,\cdot\rangle_g=\pm\varepsilon^1$. So $\widehat g=g-2(\varepsilon^1)^2$ does not depend on the frame. So $\widehat g$ is a well-defined smooth symmetric 2-tensor field on $M$. It is nondegenerate with signature $(n-1,1)$: a Lorentz metric.

**(b)** Let $g$ be a Lorentz metric and $g_0$ a Riemannian metric. At $p\in M$ there is a $g_0$-selfadjoint isomorphism $A$ of $T_pM$ with $g(v,w)=g_0(Av,w)$. In a $g_0$-orthonormal basis of eigenvectors of $A$, $g$ is diagonal with the eigenvalues of $A$ as entries. By Sylvester's law exactly one eigenvalue $\lambda$ is negative, and the others are positive. For a $g_0$-unit vector $v=\sum v^ie_i$, $g(v,v)=\sum\lambda_i(v^i)^2$ has its minimum $\lambda$ exactly at $v=\pm e_1$, $e_1$ being the unit eigenvector for $\lambda$. So there are exactly two minimizing vectors $\pm v_0$, and $g(v_0,w)=\lambda g_0(v_0,w)$ for all $w$. (In terms of Lagrange multipliers: at a minimum of $g(v,v)$ on $g_0(v,v)=1$, $2g(v_0,w)=\lambda\thinspace 2g_0(v_0,w)$, and $\lambda=g(v_0,v_0)\lt 0$.)

Let $D_p=\mathop{\mathrm{span}}(v_0)$. *$D$ is smooth:* near a point choose a smooth $g_0$-orthonormal frame on a coordinate domain $U$. In it $g$ has the matrix $A(x)$, symmetric, invertible, smooth in $x$, with exactly one negative eigenvalue. By the quoted result there are smooth $\lambda(x)\lt 0$ and $X(x)\neq0$ with $A(x)X(x)=\lambda(x)X(x)$. The vector field with components $X(x)$ spans $D$ over $U$. So $D$ is a smooth rank-1 distribution. $\blacksquare$
