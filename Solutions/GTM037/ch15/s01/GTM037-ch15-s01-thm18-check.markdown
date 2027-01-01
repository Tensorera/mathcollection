# Theorem 15.18. — Diagonal obstruction to decidability

**Label:** Theorem 15.18.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L225)

**Status:** Solved

Suppose $\Gamma$ were decidable. Effectively enumerate all formulas with free variables among $\{v_0\}$ as $\theta_0,\theta_1,\ldots$. Define $D=\{n:\theta_n(\mathbf n)\notin\Gamma\}$. Computing the numeral instance is effective, and the assumed decision procedure therefore makes $D$ recursive.

By hypothesis some $\theta_k$ weakly syntactically defines $D$. Applying that definition at $k$ gives $k\in D$ iff $\theta_k(\mathbf k)\in\Gamma$. The construction of $D$ gives $k\in D$ iff $\theta_k(\mathbf k)\notin\Gamma$. This contradiction proves undecidability. The argument requires only the positive-instance equivalence in weak definability.
