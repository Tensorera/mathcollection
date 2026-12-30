# GTM039 · 1.2.B

- **Statement:** [ch01-s02-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s02-ex01-exercises.tex)
- **Status:** Solved
- **Statement issue:** "R" is printed once as a script letter; it is the positive operator R

Recall that in $T=U|T|$, $U$ is the partial isometry with initial space $[|T|\mathcal H]$ and $U|T|\xi=T\xi$.

**a.** Let $T=VR$ with $R\ge0$ and $V$ a partial isometry with initial space $[R\mathcal H]$. $V^\ast V$ is the projection on $[R\mathcal H]$, so $V^\ast VR=R$. Then

```math
T^*T=RV^*VR=R^2 .
```

The positive square root is unique, so $R=(T^\ast T)^{1/2}=|T|$. Now $V|T|=T=U|T|$, so $U$ and $V$ agree on $|T|\mathcal H$ and by continuity on $[|T|\mathcal H]$. Both vanish on the orthogonal complement of this space. So $U=V$.

**b.** From $\Vert T\xi\Vert =\Vert |T|\xi\Vert$ we have $\ker T=\ker|T|$. As $|T|$ is self-adjoint, $(\ker|T|)^\perp=[|T|\mathcal H]$. So $(\ker T)^\perp$ is the initial space of $U$. $U$ maps it isometrically onto a closed subspace, which contains $U|T|\mathcal H=T\mathcal H$ as a dense subset. So the image is $[T\mathcal H]$. $\blacksquare$
