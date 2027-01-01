# Chapter IV, §10, Theorem 23 — Basis after extension of scalars

**Label:** Chapter IV, §10, Theorem 23, verification of the scalar extension basis

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch04-ex11-exercises.tex#L140)

**Status:** Solved

Let $K=\Phi(B)$ and $C=K\otimes_\Phi E$, viewed inside $P\otimes_\Phi E$ via the inclusion of $K$ in $P$. This inclusion remains injective upon tensoring over the field $\Phi$, for example by extending a basis. Choose a $K$-basis $\{\rho_\alpha\}$ of $P$ and let $\lambda_\alpha:P\to K$ be its coordinate functionals.

Every pure tensor $p\otimes e$ equals $\sum_\alpha(\rho_\alpha\otimes1)(\lambda_\alpha(p)\otimes e)$, a finite $C$-linear combination. If $\sum_\alpha(\rho_\alpha\otimes1)c_\alpha=0$, apply $\lambda_\beta\otimes\operatorname{id}_E$. Its $K$-linearity on the first factor implies the result is exactly $c_\beta$. Hence all coefficients vanish. Thus the indicated vectors form a free $C$-basis.

Equivalently the natural map $P\otimes_K(K\otimes_\Phi E)\to P\otimes_\Phi E$, given by $p\otimes(k\otimes e)\mapsto pk\otimes e$, is an isomorphism, with inverse $p\otimes e\mapsto p\otimes(1\otimes e)$. This supplies the identification in the proof.
