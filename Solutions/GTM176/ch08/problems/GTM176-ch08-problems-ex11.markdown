# GTM176 · Problem 8-11

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the planes $\Pi$ contain the normal line at $p$; the curvature of the curve $M\cap\Pi$ is taken at $p$, with respect to $N_p$

**The curve.** Let $M$ be given near $p$ by $F=0$ with $\mathop{\mathrm{grad}}F_p\neq0$, a multiple of $N_p$. $N_p$ is parallel to $\Pi$, so $dF_p|_ \Pi\neq0$, and near $p$ the set $M\cap\Pi=\lbrace F|_ \Pi=0\rbrace$ is a smooth embedded curve in $\Pi$ by the implicit function theorem. Its tangent line at $p$ is $T_pM\cap\Pi$, spanned by a unit vector $v\in T_pM$, and $\Pi$ is the plane $p+\mathop{\mathrm{span}}(v,N_p)$.

**Its curvature.** Let $\gamma$ be a unit-speed parametrization with $\gamma(0)=p$, $\gamma'(0)=v$. $\gamma''(0)\in\mathop{\mathrm{span}}(v,N_p)$ is orthogonal to $v$, so $\gamma''(0)=\kappa N_p$, where $\kappa$ is the signed curvature with respect to $N_p$. By the Gauss formula for a curve, $\gamma''(0)=D_t\gamma'+h(v,v)N_p$; so $\kappa=h(v,v)=\langle sv,v\rangle$.

**Extrema.** As $\Pi$ varies over all planes containing the normal line, $v$ varies over all unit vectors of $T_pM$ (up to sign). If $\kappa_1\le\kappa_2$ are the principal curvatures and $b_1,b_2$ the corresponding orthonormal eigenvectors, for $v=\cos\theta b_1+\sin\theta b_2$ we get $\kappa=\kappa_1\cos^2\theta+\kappa_2\sin^2\theta$ (Euler's formula). Its minimum is $\kappa_1$ and its maximum $\kappa_2$. $\blacksquare$
