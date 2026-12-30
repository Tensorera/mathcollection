# GTM176 · Problem 5-2

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

By Problem 4-14, $\nabla_XE_i=\omega_i^k(X)E_k$. Compatibility for $Y=E_i$, $Z=E_j$ is

```math
X(g_{ij})=\langle\nabla_XE_i,E_j\rangle+\langle E_i,\nabla_XE_j\rangle=\omega_i^k(X)g_{kj}+\omega_j^k(X)g_{ik},
```

that is $dg_{ij}=g_{jk}\omega_i^k+g_{ik}\omega_j^k$. So if $\nabla$ is compatible with $g$, this holds. Conversely, if it holds for each local frame, then compatibility holds for frame fields, and for $Y=Y^iE_i$, $Z=Z^jE_j$ it follows from the product rule:

```math
\begin{aligned}X\langle Y,Z\rangle&=X(Y^i)Z^jg_{ij}+Y^iX(Z^j)g_{ij}+Y^iZ^j\big(\langle\nabla_XE_i,E_j\rangle+\langle E_i,\nabla_XE_j\rangle\big)\\&=\langle\nabla_XY,Z\rangle+\langle Y,\nabla_XZ\rangle .\end{aligned}
```

For an orthonormal frame $g_{ij}=\delta_{ij}$, $dg_{ij}=0$, and the identity becomes $\omega_i^j+\omega_j^i=0$. $\blacksquare$
