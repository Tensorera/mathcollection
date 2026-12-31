# Chapter 1, Section 3, 3.7 Example.

[Source, lines 47–49](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L47) · [Axioms 3.3](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L32)

**Status:** Solved

Write $\alpha(a)=(f(a),u(a))$ and $\beta(b)=(g(b),v(b))$. The given composite sends $a$ to $(g(f(a)),v(f(a))u(a))$. It is continuous because its coordinates are composites of continuous functions, pairing maps and the continuous group multiplication.

For $\gamma(c)=(h(c),w(c))$, either parenthesization gives first coordinate $h(g(f(a)))$ and second coordinate $w(g(f(a)))v(f(a))u(a)$ by associativity in $G$. Composing on the right with $b\mapsto(b,e)$ leaves $\alpha$ unchanged. For an ordinary continuous $k:A\to B$, the lift $k^\Delta(a)=(k(a),e)$ gives $(k^\Delta\circ\beta)(a)=(g(k(a)),v(k(a)))=\beta(k(a))$. The unit maps are continuous, proving all the required assertions.
