# Chapter III, §5 — The quotient $Q(P)$ and the exponent-$p$ correspondence

**Label:** Chapter III, §5, verification of the quotient Q(P) and the exponent-p correspondence

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-ex07-exercises.tex#L292) · [Theorem 15](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-ex07-exercises.tex#L402)

**Status:** Solved

Write $\wp(x)=x^p-x$, $S(P)=\{x\in P:\wp(x)\in\Phi\}$ and $Q(P)=\wp(S(P))$. The additive map $S(P)\to Q(P)/\wp(\Phi)$ taking $x$ to $\wp(x)+\wp(\Phi)$ is onto. Its kernel consists of $x$ with $\wp(x)=\wp(a)$ for some $a\in\Phi$. Then $x-a\in\mathbb F_p\subseteq\Phi$, so the kernel is precisely $\Phi$. Consequently $Q(P)/\wp(\Phi)\cong S(P)/\Phi$.

For the finite abelian extension of exponent dividing $p$, the map $x\mapsto(s\mapsto x^s-x)$ identifies $S(P)/\Phi$ with $\operatorname{Hom}(G,\mathbb F_p)$. Indeed the differences lie in $\ker\wp=\mathbb F_p$, the kernel consists of fixed elements, and additive Hilbert 90 for Galois groups realizes every character as such a difference. The dual of a finite-dimensional $\mathbb F_p$-vector space has the same dimension, giving an abstract isomorphism with $G$.

For the converse assertion on the same line, take $Q\supseteq\wp(\Phi)$ of finite quotient and choose representatives $b_i$ of a basis of $Q/\wp(\Phi)$. Adjoin roots $a_i$ of $X^p-X-b_i$. All roots are $a_i+c$ for $c\in\mathbb F_p$, so the compositum $P$ is finite Galois and its group embeds into $\mathbb F_p^r$ by the translation coordinates $a_i^s-a_i$. Thus its exponent divides $p$. We have $Q\subseteq Q(P)$, while the quotient just proved has dimension at most $r$ because $G\le\mathbb F_p^r$. The inclusion must be equality. This also covers the trivial quotient.
