# Theorem 16.52. — Higher-arity relations

**Label:** Theorem 16.52.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L715)

**Status:** Solved

Read the language of the conclusion as $\mathcal L'$. For an $r$-ary symbol $S$ with $r\ge2$, translate $R(x,y)$ to $S(x,y,\ldots,y)$ on the full domain. Every target structure thereby defines a binary relation. Conversely, given a finite $(A,R)$, put exactly the tuples $(a,b,\ldots,b)$ with $aRb$ in $S$. Interpret remaining relations arbitrarily and operations by constants chosen in the nonempty domain. The decoded structure is $(A,R)$ itself. The recursive translation preserves validity by induction on formulas and carries each finite counterexample to a finite counterexample. Apply 16.51.
