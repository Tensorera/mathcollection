# Recent Developments and Open Problems §1 Problem 2

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s01-the-commutator-and-the-center.tex#L15) · [II§13.4](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s13-the-center-of-an-algebra.tex#L178-L184)

**Label:** Recent Developments and Open Problems §1 Problem 2

**Status:** Solved

An exact square-algebra description, parallel to condition (c) of II§13.4, is the following. The center is universal iff the diagonal $D=\{(a,a):a\in A\}$ is one congruence class of $A^2$. Equivalently, the congruence $\rho=\operatorname{Cg}_{A^2}(D\times D)$ has $D$ as a class. No assumption on the generated variety is needed for this equivalence.

Indeed suppose $Z(A)=\nabla$. An elementary polynomial step generating $\rho$ has endpoints $(p(a,\bar c),p(a,\bar d))$ and $(p(b,\bar c),p(b,\bar d))$, since its input pair consists of two diagonal elements and its parameters are pairs of elements of $A$. The defining centrality condition says that one endpoint belongs to $D$ exactly when the other does. A finite chain of such steps cannot leave $D$ when it starts there. All diagonal elements are already identified, so $D$ is a single class.

Conversely suppose $D$ is a class of a congruence $\eta$ on $A^2$. For any term $p$, elements $a,b$, and parameter tuples $\bar c,\bar d$, apply the associated polynomial on $A^2$ to the $\eta$-related pair $(a,a),(b,b)$. The resulting two endpoints above are $\eta$-related, hence one is diagonal iff the other is. This is precisely $(a,b)\in Z(A)$. Since $a,b$ were arbitrary, the center is universal.

The module characterization needs extra hypotheses. For example a pure set of size two has universal center since its terms are projections, yet its polynomials are only projections and constants. It cannot be polynomially equivalent to a nontrivial module, whose polynomial $x-y+z$ depends on all three arguments.
