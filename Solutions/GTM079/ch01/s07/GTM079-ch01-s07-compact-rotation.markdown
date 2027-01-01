# §1.7 Examples (3), Theorem 1.27

**Label:** §1.7 Examples (3), Theorem 1.27

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L92-L94)

Suppose $G$ is a nontrivial compact Hausdorff group with normalized Haar measure. For the rotation $T(x)=ax$, the function $q(x,y)=x^{-1}y$ is invariant under $T\times T$. For each fixed $x$, the variable $x^{-1}y$ has Haar distribution by left invariance.

To ensure product measurability even without metrizability, choose a continuous $f:G\to[0,1]$ taking values zero and one at two distinct points by normality. Then $f\circ q$ is product measurable, since Stone–Weierstrass uniformly approximates it by finite sums of products $u(x)v(y)$ of continuous functions.

There is a Borel set $B$ with $0<m(B)<1$. Use $B=\{f<1/2\}$ and the disjoint open set $\{f>1/2\}$. Each has positive Haar measure because finitely many translates cover the compact group. The first neighborhood therefore has probability strictly between zero and one. The invariant set $q^{-1}B$ has that same intermediate probability by Fubini. The product transformation fails ergodicity, so Theorem 1.24 rules out weak mixing.

**Source defect.** The statement on line 92 includes the trivial compact group. Its rotation is the identity on a one-point probability space and is strongly mixing since $m(E\cap T^{-n}F)=m(E)m(F)$ for every pair of events and every $n$. The proof on line 94 also requires a nonconstant character in its abelian case. The unrestricted assertion is false, while the argument above establishes it for every nontrivial compact group.
