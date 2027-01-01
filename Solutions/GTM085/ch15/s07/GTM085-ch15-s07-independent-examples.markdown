# 15.7.5 (countable independent sets and examples)

**Label:** 15.7.5 (countable independent sets and examples)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s07-dual-aspects-helson-sets.tex#L60-L66)

A measure on a countable closed set is atomic, say $\mu=\sum_jc_j\delta_{x_j}$ with $\sum|c_j|<\infty$. For a finite selection of distinct nonidentity points let $H_j$ be the closure of the powers of $e^{ix_j}$. The joint powers are dense in $\prod H_j$. Indeed a character trivial on the joint powers corresponds to $\sum n_jx_j=0$, which by independence forces $n_jx_j=0$ individually. Thus its restriction to the product is trivial, and the character density criterion proves the assertion.

For any angle $\theta$ choose independently $z_j\in H_j$ maximizing $\operatorname{Re}(e^{-i\theta}c_jz_j)$. The average of this maximum over $\theta$ is at least $(2/\pi)|c_j|$ because every nontrivial $H_j$ is either the full circle or the group of $d\geq2$ roots, for which the average factor is $d\sin(\pi/d)/\pi\geq2/\pi$. An atom at the identity contributes average zero to the real part. Thus some $\theta$ and then joint powers give $\|\widehat\mu\|_\infty\geq(2/\pi)\sum_{x_j\ne0}|c_j|$ by exhausting finite sets and bounding the remaining variation. The identity coefficient is at most $\|\widehat\mu\|_\infty$ by averaging Fourier coefficients over consecutive integers and taking the limit. Hence $\|\mu\|\leq(1+\pi/2)\|\widehat\mu\|_\infty$, proving the Helson property.

For the examples, a relation among $1,\sqrt2,\pi$ modulo $2\pi$ yields $a+b\sqrt2=(2l-c)\pi$ with integers $a,b,c,l$. Transcendence of $\pi$ forces $2l=c$, then irrationality of $\sqrt2$ gives $a=b=0$. The term $c\pi$ therefore vanishes modulo $2\pi$ on its own. This proves independence of the three-point example and its two-point subset. Both are finite Helson sets and contain the element $\pi$ of order two, so neither is Kronecker.
