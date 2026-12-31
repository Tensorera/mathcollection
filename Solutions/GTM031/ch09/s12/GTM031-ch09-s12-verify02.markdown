# Chapter IX, §12, verification of the normalized scalar product

**Label:** Chapter IX, §12, verification of the normalized scalar product

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch09-ex07-exercises.tex#L228)

**Status:** Solved

**Statement defect.** Equation (15) and the first expansion of the conjugated product following this prompt omit a bar on $h(y,x)$. Use $h(x,y)=\nu\overline{h(y,x)}$, as required by (16).

The map $a^*=\tau^{-1}\bar a\tau$ is a bijective anti-automorphism because it is conjugation composed with the original anti-automorphism. The form $s(x,y)=h(x,y)\tau$ remains additive and nondegenerate, and

```math
s(ax,by)=a h(x,y)\bar b\tau=a s(x,y)b^*.
```

Using $\tau^{-1}\bar\tau=\nu$ gives

```math
s(y,x)^*=\tau^{-1}\bar\tau\,\overline{h(y,x)}\tau=\nu\overline{h(y,x)}\tau=s(x,y).
```

Applying this symmetry twice fixes every value of $s$, hence every scalar by nondegeneracy and scaling. Therefore $*$ is involutory and $s$ is hermitian. Finally $s(xA,y)=s(x,yA')$ is equivalent to the corresponding identity for $h$ by cancellation of $\tau$, so the transpose is unchanged.
