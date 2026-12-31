# 7.2. Maximal linearly independent subsets

**Label:** 7.2. Maximal linearly independent subsets

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s07-ss02-rank-of-an-abelian-group.tex#L6)

**Status:** Solved

Partially order the independent subsets by inclusion. The union of a chain is independent because any finite relation in it is contained in a single chain member. Zorn's lemma gives a maximal independent set, and a prescribed element of infinite order can be included by beginning with its singleton.

To compare sizes, form $V=\mathbf Q\otimes_{\mathbf Z}G$ and let $j(g)=1\otimes g$. The kernel is precisely the torsion subgroup. Indeed this tensor product is localization at the nonzero integers, where $g/1=0$ exactly when some nonzero integer kills $g$. The images $j(G)$ span $V$ over $\mathbf Q$.

An independent subset $S$ of $G$ has rationally independent images. A rational relation can be cleared of denominators to give an integral combination lying in $\ker j$, and multiplying by a nonzero integer killing that combination gives an integral relation in $G$. Independence forces all original coefficients to vanish. Conversely an integral relation in $G$ gives a rational relation after applying $j$.

If $S$ is maximal, every $g\notin S$ satisfies a relation involving finitely many members of $S$ with a nonzero coefficient on $g$, since $S$ itself is independent. Therefore $j(g)$ lies in the rational span of $j(S)$. It follows that $j(S)$ is a basis of $V$, and every maximal independent set has cardinality $\dim_{\mathbf Q}V$. For a periodic group $V=0$, recovering rank zero. For a free abelian group, the images of its free generators are a rational basis, recovering the preceding rank definition.
