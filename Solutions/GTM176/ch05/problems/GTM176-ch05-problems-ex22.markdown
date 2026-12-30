# GTM176 · Problem 5-22

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

By Proposition B.9, and then by the compatibility and symmetry of the Levi-Civita connection,

```math
\begin{aligned}(\mathcal L_Xg)(Y,Z)&=X\langle Y,Z\rangle-\langle[X,Y],Z\rangle-\langle Y,[X,Z]\rangle\\&=\langle\nabla_XY,Z\rangle+\langle Y,\nabla_XZ\rangle-\langle\nabla_XY-\nabla_YX,Z\rangle-\langle Y,\nabla_XZ-\nabla_ZX\rangle\\&=\langle\nabla_YX,Z\rangle+\langle\nabla_ZX,Y\rangle .\end{aligned}
```

$(\nabla X)^\flat$ is the 2-tensor $(Z,Y)\mapsto\langle\nabla_YX,Z\rangle$. So $\mathcal L_Xg=0$ if and only if $(\nabla X)^\flat(Z,Y)=-(\nabla X)^\flat(Y,Z)$ for all $Y,Z$. $\blacksquare$
