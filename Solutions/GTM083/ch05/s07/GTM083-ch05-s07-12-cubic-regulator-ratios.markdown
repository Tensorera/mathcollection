# 5.12

**Label:** 5.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L94)

## Solution

Let $a_i=\phi_i(\alpha)$ and $u_i=a_i-1$. For any chosen $i$, an embedding of the splitting field into $\mathbb C$ can send $a_i$ to the real cube root of two, since $X^3-2$ is irreducible. Extend it to $\mathbb C_p$ by choosing a transcendence basis, mapping it to an algebraically independent subset of $\mathbb C$ of the same cardinality, and extending algebraically. This is possible because both fields have cardinality continuum and transcendence degree continuum over the algebraic numbers. The other roots then form the complex pair. With the real row retained, the regulator is $R_i=\log_p u_i$ up to sign.

For $i\ne j$, suppose an integral relation $m\log_p u_i+n\log_p u_j=0$ holds. The product $u_i^mu_j^n$ is a local unit with logarithm zero, so is a root of unity. Indeed a suitable power belongs to the disk on which logarithm is injective. Write $A=|\sqrt[3]2-1|\ne1$. Since $\prod_i u_i=1$, the other two complex absolute values are $A^{-1/2}$. Embedding first with $a_i$ real and then with $a_j$ real gives $2m-n=0$ and $2n-m=0$. Thus $m=n=0$. Theorem 5.29 promotes rational linear independence of these logarithms to algebraic linear independence, so their quotient is transcendental.
