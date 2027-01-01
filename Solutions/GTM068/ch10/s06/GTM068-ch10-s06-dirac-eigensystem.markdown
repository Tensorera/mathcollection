# Section 10.6, free Dirac matrix eigensystem verification

**Label:** Section 10.6, free Dirac matrix eigensystem verification

**Status:** Solved

[Verification left to the reader](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch10-s06-dirac-operators.tex#L106)

Put $A=\sum_{j=1}^3x_j\sigma_j$, $r=\sqrt{1+|x|^2}$ and $B=A/(1+r)$. The Pauli anticommutation identities give $A=A^*$ and $A^2=|x|^2I_2$. Hence $AB=(r-1)I_2$ and $A-B=rB$. With $P=\left(\begin{smallmatrix}I&A\\A&-I\end{smallmatrix}\right)$ one obtains for every $u\in\mathbb C^2$

```math
P\binom{u}{Bu}=r\binom{u}{Bu},\qquad P\binom{-Bu}{u}=-r\binom{-Bu}{u}.
```

Taking the two coordinate vectors gives exactly the four displayed eigenvectors. The two families are orthogonal because $B=B^*$. Within either family the inner product equals $(1+|x|^2/(1+r)^2)\langle u,v\rangle$, so each pair is orthogonal as well. These four nonzero vectors span $\mathbb C^4$, proving both multiplicities.

Their common squared norm is $1+|x|^2/(1+r)^2=2r/(1+r)$. The correct normalizing factor is $\sqrt{(1+r)/(2r)}$. The subsequent printed normalization uses its reciprocal, which fails to give unit vectors when $x\ne0$.
