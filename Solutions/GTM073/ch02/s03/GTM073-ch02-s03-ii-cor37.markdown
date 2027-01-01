# Corollary 3.7.

**Label:** Corollary 3.7.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss03-the-krull-schmidt-theorem.tex#L89-L99)

A normal endomorphism commutes with every inner automorphism $c_a$. If $u$ is also invertible, $uc_a=c_au$ implies $c_au^{-1}=u^{-1}c_a$ by composing on both sides with $u^{-1}$. Thus its inverse is normal, as requested.

We first treat two summands. Suppose $u=f_1+f_2$ is not nilpotent. It is normal because conjugation distributes over pointwise products, so Corollary 3.6 makes it an automorphism. Put $g=u^{-1}$ and $A=f_1g$, $B=f_2g$. Both are normal endomorphisms and $A+B=1_G$. Each $f_i$ has nontrivial kernel since an injective map cannot have a zero power on a nontrivial group. Surjectivity of $g$ therefore gives nontrivial kernels for $A,B$. Corollary 3.6 makes them nilpotent.

For endomorphisms $A,B$ whose pointwise product is a homomorphism, comparing $(A+B)(xy)$ with $(A+B)(x)(A+B)(y)$ and cancelling shows that $A(y)$ commutes with $B(x)$ for all $x,y$. In particular the two images commute elementwise. Moreover $A(A+B)=(A+B)A$ because $A+B=1_G$. Distributing composition and cancelling $A^2$ in the pointwise function group gives $AB=BA$.

For completeness, expand $(A+B)^m(x)$ recursively by applying the homomorphisms to products. Each binary word of length $m$ occurs once as a composition evaluated at $x$. Since $AB=BA$, each word equals $A^iB^{m-i}$ for its number $i$ of letters $A$. Distinct mixed powers have images in both $A(G)$ and $B(G)$, so their values commute with every factor in this expansion. The pure powers have images in the two commuting subgroups. Thus the terms can be grouped, giving the binomial coefficients $\binom mi$ by counting the choices of the $i$ positions.

If $A^a=B^b=0_G$, every word of length $a+b-1$ vanishes. This contradicts $(A+B)^{a+b-1}=1_G$. Hence $f_1+f_2$ is nilpotent. For more summands, apply induction to the first $n-1$ maps. Their sum is a normal nilpotent endomorphism by the subsum hypothesis and the induction result. The two-summand argument with $f_n$ now proves the conclusion.
