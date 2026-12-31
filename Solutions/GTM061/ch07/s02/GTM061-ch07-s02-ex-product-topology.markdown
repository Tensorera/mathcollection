# Chapter VII, §2, Product topology verifications

**Label:** Chapter VII, §2, Product topology verifications

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch07-s02-the-james-reduced-products.tex#L16)

**Status:** Solved

Use the compactly generated product throughout. A map from a compactly generated space into a finite product is continuous exactly when all its coordinates are continuous. This follows by testing on compact Hausdorff spaces, where the test maps into the ordinary product already factor continuously through its compact generation. Consequently reindexing and reassociating factors give homeomorphisms, and insertion of the constant coordinate $e$ is continuous with continuous inverse on its image given by deleting that coordinate.

Each insertion image is the inverse image of the closed singleton $\{e\}$ under a coordinate projection. Its finite union $W_*^{m-1}$ is closed. The product theorem for NDR-pairs, applied successively to $(W,e)$, makes $(W^m,W_*^{m-1})$ an NDR-pair. Ordinary open rectangles are still open after compact generation.

Products with a fixed space preserve quotient presentations in this category by the exponential adjunction. Thus concatenation on words of lengths at most $r,s$ descends continuously from $W^r\times W^s$ to $J^r(W)\times J^s(W)$, and the final topology gives the corresponding multiplication on the union. The same quotient argument gives continuity of the multiplicative extension of a continuous based map to a topological monoid.

The opening universal property requires $f(e)=1_M$. Without that hypothesis the asserted extension of an arbitrary function cannot hold, since the empty word and the word $e$ coincide.
