# GTM176 · Problem 5-1

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

$\widetilde\nabla_XY=\nabla_XY+D(X,Y)$. Since $\nabla$ is metric,

```math
\langle\widetilde\nabla_XY,Z\rangle+\langle Y,\widetilde\nabla_XZ\rangle-X\langle Y,Z\rangle=\langle D(X,Y),Z\rangle+\langle Y,D(X,Z)\rangle=D^\flat(X,Y,Z)+D^\flat(X,Z,Y).
```

So $\widetilde\nabla$ is compatible with $g$ if and only if $D^\flat(X,Y,Z)=-D^\flat(X,Z,Y)$.

**Affine space.** The metric connections are exactly $\nabla+D$ with $D^\flat$ in the vector space $W$ of covariant 3-tensor fields antisymmetric in the last two arguments ($D\leftrightarrow D^\flat$ is an isomorphism). So they form an affine space modeled on $W$. If $n=\dim M\ge2$, $W$ is infinite-dimensional: in a chart with coframe $dx^i$ the tensors $f\thinspace dx^1\otimes(dx^1\wedge dx^2)$, with $f$ any smooth function with compact support in the chart, belong to $W$, and the space of such $f$ is infinite-dimensional. $\blacksquare$
