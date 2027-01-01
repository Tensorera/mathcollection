# V§2 Lemma 2.22(b), verification that γ preserves fundamental relations

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s02-reduced-products-and-ultraproducts.tex#L810-L890)

**Label:** V§2 Lemma 2.22(b), verification that γ preserves fundamental relations

**Status:** Solved

Let $r$ be an $n$-ary relation and choose representatives $a_1,\ldots,a_n$ in the product over $I$. Set $S=\{i:A_i\models r(a_1(i),\ldots,a_n(i))\}$. The relation holds on their classes in the single reduced product precisely when $S\in\widehat F$.

For a fixed block $I_j$, the relation on the restricted representatives modulo $F_j$ holds precisely when $S\cap I_j\in F_j$. Consequently the relation on the images under $\gamma$ in the iterated reduced product holds precisely when $\{j:S\cap I_j\in F_j\}\in F$. By definition this is equivalent to $S\in\widehat F$. Thus $\gamma$ preserves and reflects each fundamental relation. Together with the bijection and the coordinatewise operation calculation, this gives an isomorphism.

**Source correction.** In the kernel calculation preceding $\gamma$, the outer quotient map $\nu$ has kernel $\theta_F$ on the block product. The kernel of the composite $\nu\circ\beta$ on the original product is $\theta_{\widehat F}$. These two relations have different underlying domains.
