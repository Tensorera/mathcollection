# Chapter 11 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L184-L187) · [Proposition 11.24.](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L631-L634)

**Status:** Solved

(i) For a finite tuple, $\max_i\|x_i\|\le\sum_i\|x_i\|\le n\max_i\|x_i\|$. Balls for the maximum norm are products of equal-radius coordinate balls and refine every product neighborhood by taking the smallest radius. Hence the sum norm gives the product topology. For finite products of arbitrary topological linear spaces, each coordinate of addition or scalar multiplication is the corresponding continuous operation on the factor applied to continuous projections. The product mapping criterion proves joint continuity.

(ii) Give $E$ the initial topology for $T:E\to F$. A map into $E$ is continuous precisely when its composite with $T$ is continuous, by the inverse-image description of the topology. For addition the composite is $(x,y)\mapsto Tx+Ty$, continuous by continuity of $T$ and addition in $F$. For scalar multiplication it is $(a,x)\mapsto aTx$, also continuous. Thus the topology is linear, even if $T$ has nonzero kernel.

For arbitrary products apply the same criterion simultaneously to all coordinate projections, which are linear and induce the product topology. Composing each vector operation with any projection gives the continuous factor operation on projected inputs. The initial topology criterion now proves both operations continuous on the full product, establishing Proposition 11.24.
