# V§2 Lemma 2.22(c), verification of the fundamental relations for α

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s02-reduced-products-and-ultraproducts.tex#L913-L963)

**Label:** V§2 Lemma 2.22(c), verification of the fundamental relations for α

**Status:** Solved

Let $J$ be the set of ultrafilters extending $F$. For representatives $a_1,\ldots,a_n$ put $S=\{i:A_i\models r(a_1(i),\ldots,a_n(i))\}$. The relation holds in the reduced product on the classes modulo $F$ iff $S\in F$. Since $F=\bigcap_{U\in J}U$, this is equivalent to $S\in U$ for every $U\in J$. In turn this says that the relation holds in each ultraproduct on the classes modulo $U$, exactly the condition for it to hold in the direct product on the images under $\alpha$.

Thus $\alpha$ preserves and reflects the relation. Equality works by the same intersection argument, giving injectivity. The individual coordinate maps preserve operations since they send the class of a pointwise operation modulo $F$ to its class modulo $U$. Hence $\alpha$ is an embedding.
