# Chapter IV, §10, complex case, verification of the unitary matrix

**Label:** Chapter IV, §10, complex case, verification of the unitary matrix

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch08-s10-ss04-the-complex-case.tex#L35)

**Status:** Solved

Write $P=XX^*$ for the orthogonal projection onto the complex line spanned by the unit vector $X=(x,\xi)^t$, and $D=\operatorname{diag}(u,1,\ldots,1)$. Since $P^2=P=P^*$, the operator $R=I-(1-\bar u)P$ acts by $\bar u$ on this line and by one on its orthogonal complement. Thus both $D$ and $R$ are unitary. Multiplying the blocks gives

```math
DR=\begin{pmatrix}u+(1-u)|x|^2&x(1-u)\xi^*\\-\bar x(1-\bar u)\xi&I-(1-\bar u)\xi\xi^*\end{pmatrix},
```

which is the displayed matrix. Its dependence on $u,X$ is continuous. For $u=1$ both factors are the identity. For $X=e_0$ their nontrivial first entries cancel. Multiplying $X$ by any unit scalar leaves $P$ unchanged. The map therefore factors through the two indicated quotient constructions, the smash with the sphere and the smash with complex projective space.

If the last coordinate vanishes, both operators fix the last coordinate vector and their restriction to its orthogonal complement is precisely the smaller matrix. Projection to the final column is consequently constant on the suspended lower projective space. The filename prefix `ch08` follows the repository's input naming for this portion of Chapter IV.
