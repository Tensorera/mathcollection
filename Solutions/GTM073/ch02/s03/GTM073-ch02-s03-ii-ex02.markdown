# 2.

**Label:** 2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex03-exercises.tex#L11)

For $n=2$, $S_2$ has prime order. For $n\ge3$ its center is trivial. Indeed, a central permutation $\sigma$ must satisfy $(\sigma(i)\ \sigma(j))=(i\ j)$ for every transposition, so it preserves every two-element subset. Intersecting two such subsets meeting only at $i$ shows that it fixes $i$.

Suppose $S_n=A\times B$ internally with both factors nontrivial. For $n\ge5$, simplicity of $A_n$ implies that each of $A\cap A_n$ and $B\cap A_n$ is trivial or $A_n$. They cannot both equal $A_n$ because $A\cap B=1$. Thus one factor intersects $A_n$ trivially and embeds under the sign map into a group of order two. It has order two, and a normal subgroup of order two is central, which is impossible.

For $n=3$, the two nontrivial factor orders would be two and three. The order-two normal factor again contradicts triviality of the center.

For $n=4$, let $V$ consist of the identity and the three double transpositions. Every nontrivial normal subgroup of $S_4$ contains $V$. Indeed, a double transposition supplies all three by conjugation, and the square of a four-cycle is a double transposition. A transposition supplies all transpositions and hence their disjoint products. A three-cycle supplies all three-cycles, including $(123)$ and $(124)$, whose product is $(13)(24)$. These exhaust the nonidentity cycle types. Thus two nontrivial normal factors would intersect in at least $V$, a contradiction.
