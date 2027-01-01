# Chapter 6 · Operations on measurable functions

**Label:** To verify that these last named facts are consequences of Proposition 6.1

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L467) · [Proposition 6.1](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L465)

**Status:** Solved

Continuous maps between the Euclidean spaces in question are Borel measurable, because inverse images of open sets are open and inverse images preserve sigma-algebra operations. Thus composing a measurable complex function $f$ with $z\mapsto\bar z$, $z\mapsto z^k$ or $z\mapsto|z|^r$ for $r>0$ gives measurable functions by Proposition 6.1. The set $A=f^{-1}(\mathbb C\setminus\{0\})$ is measurable. On it the restriction of $f$ is measurable into the punctured plane, where $z\mapsto z^{-k}$ and $z\mapsto|z|^{-r}$ are continuous. Their compositions are therefore measurable on $A$.

For two measurable complex functions put $H(x)=(f(x),g(x))$. The inverse image of an open rectangle $U\times V$ is $f^{-1}(U)\cap g^{-1}(V)$, which is measurable. The product $\mathbb C^2$ has a countable base of such rectangles obtained from disks with rational centers and radii. Every open subset is a countable union of these basic rectangles. Thus $H$ takes inverse images of open sets to measurable sets and hence is Borel measurable as a map from the given measurable space. Composing with the continuous functions $(z,w)\mapsto zw$ and $(z,w)\mapsto\alpha z+\beta w$ proves the product and linear-combination assertions.

For real-valued functions the identical rectangle argument works in $\mathbb R^2$. The continuous functions $\max(s,t)=(s+t+|s-t|)/2$ and $\min(s,t)=(s+t-|s-t|)/2$ then give measurability of $f\vee g$ and $g\wedge f$.
