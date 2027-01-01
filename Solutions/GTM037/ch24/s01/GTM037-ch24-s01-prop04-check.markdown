# Proposition 24.4. — Homomorphisms commute with term evaluation

**Label:** Proposition 24.4.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch24-equational-logic.tex#L62)

**Status:** Solved

Induct on $\sigma$. For $\sigma=v_j$, both sides are $f(x_j)$. For a constant the assertion is preservation of its nullary operation. Suppose it holds for the arguments $t_0,\ldots,t_{m-1}$ of $O$. Then $f(O^{\mathfrak A}(t_0^{\mathfrak A}(x),\ldots,t_{m-1}^{\mathfrak A}(x)))$ equals $O^{\mathfrak B}(f(t_0^{\mathfrak A}(x)),\ldots,f(t_{m-1}^{\mathfrak A}(x)))$ by the homomorphism law. Replacing each argument by its induction-hypothesis value gives $O^{\mathfrak B}(t_0^{\mathfrak B}(f\circ x),\ldots,t_{m-1}^{\mathfrak B}(f\circ x))$, exactly the required evaluation.
