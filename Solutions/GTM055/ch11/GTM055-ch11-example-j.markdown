# Chapter 11 · Example J.

**Label:** Example J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L425-L445)

**Status:** Solved

For finitely many coordinates, the sum of the coordinate quasinorms is definite because the summands are nonnegative. Summing the coordinate contraction and triangle inequalities proves those axioms. For fixed $x$, each coordinate quasinorm of $\alpha_kx$ tends to zero as $\alpha_k\to0$, so their finite sum does also.

For the countable product put $h(t)=t/(1+t)$ and $Q(x)=\sum_{n\ge0}2^{-n}h(q_n(x_n))$. It is finite since $0\le h<1$. Each transformed summand is a quasinorm on its coordinate by I. Positivity of the weights gives definiteness, and summing proves contraction and subadditivity. For axiom (iv) first make the weight tail below $\varepsilon/2$, then make the finitely many remaining terms total less than $\varepsilon/2$ by their individual scalar continuity. This same tail estimate gives a product neighborhood inside each $Q$-ball by controlling finitely many coordinates. Conversely $2^{-n}h(q_n(x_n))\le Q(x)$ gives continuity of every coordinate projection. Thus the topology is the product topology. Restriction to a linear submanifold preserves all four axioms and induces the relative topology.

The unnumbered scalar-sequence formula at line 442 has lost the weights. For the constant sequence one its printed series sums infinitely many copies of $1/2$, so it does not define a finite quasinorm on all sequences. With the factors $2^{-n}$ from (12) restored, the proof above applies to scalar coordinates and gives termwise convergence.
