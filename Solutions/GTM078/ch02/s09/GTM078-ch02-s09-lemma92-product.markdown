# II§9 Lemma 9.2, verification that the product map is an epimorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s09-class-operators-and-varieties.tex#L28-L34) · [Epimorphism convention](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s06-homomorphisms-and-the-homomorphism-and-isomorphism-theorems.tex#L14)

**Label:** II§9 Lemma 9.2, verification that the product map is an epimorphism

**Status:** Solved

For each $i\in I$ let $\alpha_i:\mathbf B_i\to\mathbf A_i$ be an onto homomorphism. Define $\alpha(b)(i)=\alpha_i(b(i))$. If $f$ has arity $n$, the $i$th coordinate of $\alpha(f( b_1,\ldots,b_n))$ is

```math
\alpha_i(f^{\mathbf B_i}(b_1(i),\ldots,b_n(i)))
=f^{\mathbf A_i}(\alpha_i(b_1(i)),\ldots,\alpha_i(b_n(i))).
```

This is the $i$th coordinate of $f(\alpha b_1,\ldots,\alpha b_n)$, including the nullary case. Thus $\alpha$ preserves all operations. Given $a\in\prod_i A_i$, choose $b(i)\in\alpha_i^{-1}(a(i))$ for each $i$, using choice for an arbitrary family. Then $b\in\prod_i B_i$ and $\alpha(b)=a$. Hence $\alpha$ is an epimorphism in the book's sense of a surjective homomorphism.
