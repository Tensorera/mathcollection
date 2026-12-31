# Chapter 8 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L78)

**Status:** Solved

Suppose $Z_0\subset\bigcup_{j\ge1}Z_j$. For bounded cells choose a compact subcell $K\subset Z_0$ losing less than $\varepsilon$ in volume and open enlargements $U_j\supset Z_j$ gaining less than $2^{-j}\varepsilon$ each. Zero-volume targets are immediate. Compactness gives a finite subcover of $K$. Cut along all face coordinates of the finitely many boxes and $K$. Each positive-volume open grid piece inside $K$ lies wholly in some covering box, and grid faces have zero volume by the product formula. Summing products of edge lengths gives $|K|\le\sum_j|U_j|$. Thus $|Z_0|\le\sum_j|Z_j|+2\varepsilon$. Exhaustion handles unbounded targets if allowed. Letting $\varepsilon$ decrease to zero and using the one-cell cover proves equality of outer measure and volume. Problems E and A now give agreement with Lebesgue–Borel measure on Borel sets, using bounded cells as generators.

Translation bijects covers with covers of equal cost. Positive coordinate scaling bijects covers with covers of cost multiplied by $\prod_i a_i$. Taking infima proves both identities for arbitrary subsets.

Problem D supplies a bounded cell $Z$ with $\mu_n^*(A\cap Z)>r|Z|$. Subdivide into finitely many cells with edges shorter than half the desired bound. If every piece failed the strict inequality, subadditivity and addition of volumes would contradict it on $Z$. Enlarge a successful piece slightly to a rational box, retaining the edge bound and making the increase of $r$ times its volume smaller than the strict surplus. Monotonicity preserves success. The hint's unstarred measure of $A\cap Z$ must be outer measure for arbitrary $A$.
