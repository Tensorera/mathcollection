# Example 2.4 (Tangent bundle) — derivations (a) and (b)

**Label:** Example 2.4 (Tangent bundle) — derivations (a) and (b)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch01-s02-vector-bundles.tex#L100)

(a) At $a=h(p)$ the value $\partial_j f(a)$ depends only on the germ. Linearity and the ordinary product rule give the derivation axioms.

(b) Applying a linear combination to $x_i$ recovers its $i$th coefficient, proving independence. On a small ball about $a$, the fundamental theorem of calculus gives $f(x)=f(a)+\sum_j(x_j-a_j)b_j(x)$, where $b_j(x)=\int_0^1\partial_j f(a+t(x-a))\,dt$ is smooth and $b_j(a)=\partial_j f(a)$. Every derivation kills $1$ by the product rule and hence kills constants. Applying it to the expansion gives $Df=\sum_j D(x_j)\partial_j f(a)$, proving spanning.
