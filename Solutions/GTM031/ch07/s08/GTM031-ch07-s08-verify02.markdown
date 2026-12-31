# Chapter VII, §8, verification of the equivalence x → x̄

**Label:** Chapter VII, §8, verification of the equivalence x → x̄

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch08-extension-of-the-field-of-a-vector-space.tex#L21)

**Status:** Solved

Define $j:V\to P\otimes_\Phi V$ by $j(x)=1\otimes x$. For $a,b\in\Phi$, tensor additivity and balancing give

```math
 j(ax+by)=1\otimes(ax+by)=a\otimes x+b\otimes y=aj(x)+bj(y).
```

For any nonzero $x$ choose a $\Phi$-linear functional $f$ with $f(x)=1$, obtained by including $x$ in a basis. The induced map $P\otimes_\Phi V\to P$ sending $\rho\otimes v$ to $\rho f(v)$ carries $j(x)$ to $1$, so $j(x)\ne0$. Thus $j$ is injective and is a $\Phi$-linear equivalence onto its image, a $\Phi$-subspace of $V_P$. Its image need not be a $P$-subspace.
