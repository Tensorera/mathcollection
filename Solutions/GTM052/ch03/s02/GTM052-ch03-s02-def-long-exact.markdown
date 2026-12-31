# Definition.

**Label:** Definition.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch03-s02-cohomology-of-sheaves.tex#L28-L30)

**Status:** Solved

For every short exact sequence $0\to F'\xrightarrow{a}F\xrightarrow{b}F''\to0$ of abelian sheaves on $X$, the requested sequence starts with

$0\to\Gamma(X,F')\xrightarrow{a_*}\Gamma(X,F)\xrightarrow{b_*}\Gamma(X,F'')\xrightarrow{\delta^0}H^1(X,F')\to H^1(X,F)\to H^1(X,F'')\xrightarrow{\delta^1}H^2(X,F')\to\cdots$.

In general its successive terms are $H^i(X,F')\xrightarrow{a_*}H^i(X,F)\xrightarrow{b_*}H^i(X,F'')\xrightarrow{\delta^i}H^{i+1}(X,F')\xrightarrow{a_*}H^{i+1}(X,F)$. Here $H^0(X,-)=\Gamma(X,-)$ by left exactness.

To describe the connecting maps, use compatible injective resolutions giving a degreewise split short exact sequence of complexes. Global sections preserve these splittings. Lift a degree-$i$ cocycle for $F''$ to the middle complex. Its differential maps to zero in the last complex, hence comes from a unique degree-$i+1$ cocycle in the first. The class of that cocycle is $\delta^i$. Changing the lift or the representative changes it by a boundary. The ordinary exact cohomology sequence of complexes proves exactness and naturality with respect to morphisms of the original short exact sequences.
