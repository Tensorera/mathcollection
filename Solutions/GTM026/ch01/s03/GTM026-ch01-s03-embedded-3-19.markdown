# Chapter 1, Section 3, 3.19 Example.

[Source, lines 140–164](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L140) · [Axioms 3.3](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s03-algebraic-theories.tex#L32)

**Status:** Solved

For $\alpha:X\to\mathcal P\mathcal P(Y)$ define $L_\alpha:\mathcal P(Y)\to\mathcal P(X)$ by $L_\alpha(B)=\{x:B\in\alpha(x)\}$. This assignment is injective, since membership of $B$ in $\alpha(x)$ is recovered by testing $x\in L_\alpha(B)$. In the printed composite the subscripts $\hat x$ and $\bar x$ must refer to the same input $x$ for the formula to be defined.

The displayed composition rule gives $L_{\alpha\circ\beta}(C)=L_\alpha(L_\beta(C))$. Associativity follows immediately from ordinary function composition and injectivity of $L$. For principal families $L_{X\eta}(B)=B$, so the unit laws hold. Also $L_{f^\Delta}(B)=f^{-1}(B)$, whence $L_{f^\Delta\circ\alpha}(C)=f^{-1}(L_\alpha(C))=L_{f.\alpha}(C)$, as required.

In particular applying the formula to the identity arrow on $XT$ followed by $f^\Delta$ gives $fT(\mathcal A)=\{B:f^{-1}(B)\in\mathcal A\}$. Composing the identities of $XTT$ and $XT$ gives $X\mu(\mathfrak A)=\{A:\{\mathcal A:A\in\mathcal A\}\in\mathfrak A\}$, agreeing with the stated maps.
