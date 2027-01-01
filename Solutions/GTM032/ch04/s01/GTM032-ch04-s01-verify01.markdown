# Chapter IV, §1 — Countable algebraic closure construction

**Label:** Chapter IV, §1, verification of the countable algebraic closure construction

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-structure-theory-of-fields.tex#L16)

**Status:** Solved

For a countable field $\Phi$, the monic degree-$d$ polynomials correspond to coefficient tuples in $\Phi^d$. Each such set is countable and their union over $d\ge1$ is countable. For instance enumerate the elements of $\Phi$ and list tuples in increasing order of the sum of their indices plus their length, omitting repeats. This also works for a finite field.

Enumerate the polynomials as $f_1,f_2,\ldots$. Starting with $\Phi_0=\Phi$, choose $\Phi_i$ to be a splitting field of $f_i$ over $\Phi_{i-1}$ and identify each preceding field with its embedded image. The nested union $A$ is a field because any finite set of operands lies in one stage. Each stage is finite over $\Phi$ by the tower law, so $A/\Phi$ is algebraic.

If $b$ belongs to any algebraic extension of $A$, transitivity of algebraicity makes $b$ algebraic over $\Phi$. Its monic minimal polynomial is some $f_i$, already split into linear factors over $\Phi_i\subseteq A$. Thus $b\in A$. There is no proper algebraic extension of $A$, so it is algebraically closed. The union is consequently an algebraic closure of $\Phi$.
