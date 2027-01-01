# EXAMPLE.

**Label:** EXAMPLE.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch10-s01-ss02-adjoint-functors.tex#L23-L29)

For $A_R,{}_RB_S,C_S$ define $\Phi(u)(a)(b)=u(a\otimes b)$. This is $S$-linear in $b$, and the balancing identity $u(ar\otimes b)=u(a\otimes rb)$ gives $R$-linearity in $a$ for the right action $(hr)(b)=h(rb)$ on $\operatorname{Hom}_S(B,C)$. Conversely a map $v:A\to\operatorname{Hom}_S(B,C)$ induces $a\otimes b\mapsto v(a)(b)$ by balancing. It is $S$-linear and the constructions are inverse.

For maps $p:A'\to A$, $q:B'\to B$ and $r:C\to C'$ of the indicated module types, the transpose of $ru(p\otimes q)$ at $a',b'$ equals $r(\Phi(u)(p(a'))(q(b')))$. These are exactly the induced precompositions and postcomposition on the other side. This proves naturality in all three variables. Fixing $B$ gives $-\otimes_R B\dashv\operatorname{Hom}_S(B,-)$.
