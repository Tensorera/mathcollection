# Theorem 5.2

**Label:** Theorem 5.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s02-minimality.tex#L34-L40)

For nonempty compact $X$, order the nonempty closed invariant subsets by reverse inclusion. This collection contains $X$. A chain has the finite intersection property because a finite subchain has a smallest set under inclusion. Its intersection is therefore nonempty by compactness, closed, and invariant since a bijection commutes with intersections of images. The intersection is an upper bound in the chosen order. Zorn's lemma gives a maximal element in that order, hence an inclusion-minimal nonempty closed invariant set $M$. Theorem 5.1 applied to the restriction shows that $T|_M$ is minimal.

The proof in line 40 needs two order-theoretic corrections. A chain has a lower bound under inclusion which need not belong to the chain. Zorn's lemma gives a minimal element, with no assertion that it is a least element. The identity on two points has two distinct minimal sets.
