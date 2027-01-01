# Chapter III, §1, embedded verification of fixed fields and automorphisms

**Label:** Chapter III, §1, embedded verification of fixed fields and automorphisms

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s01-finite-fields.tex#L36)

**Status:** Solved

For an $F$-automorphism $\sigma$ of $K$, every element of $F$ is fixed. If $x,y$ are fixed, then $x-y$ and $xy$ are fixed, as is $x^{-1}$ when $x\ne0$, by the homomorphism identities. Hence the fixed elements form a subfield containing $F$. The same argument applies to the common fixed elements of any subgroup.

For the example put $t=\sqrt2+\sqrt3$. Since $t^{-1}=\sqrt3-\sqrt2$, both radicals belong to $\mathbb Q(t)$. Also $\sqrt3\notin\mathbb Q(\sqrt2)$, since squaring $a+b\sqrt2$ with rational $a,b$ would require $ab=0$ and then either $a^2=3$ or $b^2=3/2$, both impossible. The field thus has degree four. The stated automorphism fixes $\sqrt2$ and negates $\sqrt3$, so the fixed elements of $u+v\sqrt3$ with $u,v\in\mathbb Q(\sqrt2)$ are exactly those with $v=0$.

For a finite Galois extension in the usual separable and normal sense and $F\subseteq K'\subsetneq K$, the extension $K/K'$ remains separable and normal. Indeed every $K'$-embedding into an algebraic closure is an $F$-embedding and preserves $K$. Separability gives $[K:K']>1$ distinct such embeddings, all automorphisms, so one is nonidentity and fixes $K'$ pointwise.

**Source qualification.** The description in paragraph (10) by containment of all conjugates alone requires separability for the automorphism assertion. Without it the extension $\mathbb F_p(t^{1/p})/\mathbb F_p(t)$ has only one conjugate of its generator and no nonidentity automorphism. The characteristic-zero and finite-field settings used here are separable.
