# Chapter 8 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L134-L169)

**Status:** Solved

(i) Existence gives the criterion by requiring each sum to lie within $\varepsilon/2$ of the integral. Conversely choose tagged partitions of meshes tending to zero. Their sums are Cauchy and converge in $\mathbb C$ to some $J$. For a fixed sum $S$ of mesh below the criterion's $\delta$, comparison with the tail of this sequence and passage to the limit give $|S-J|\le\varepsilon$. Applying this with half any desired tolerance proves integrability and also proves the requested non-strict estimate.

(ii) Refine one partition and compare each old tag with the new tags inside its interval. Telescoping the old increment expresses the difference as a sum of tag-value differences times refined increments. Each tag-value difference has modulus below $\varepsilon$. Thus the difference has modulus at most $V\varepsilon$, strictly less when $V>0$ (if all refined increments vanish, the difference is zero). Compare both sums to one tagged common refinement to obtain the bound $2V\varepsilon$. The printed strict inequality fails for $V=0$, when all sums are zero. Uniform continuity of a continuous integrand now gives the criterion for every tolerance, and (i) gives the stated error bound, also valid for $V=0$.

(iii) For real $\varphi$ the supremum and infimum over tags on a fixed partition are exactly its two Darboux sums. Each finite collection of suprema or infima can be approached independently and the weights are nonnegative. If all sufficiently fine sums lie within $\varepsilon$ of $J$, both Darboux sums on each such partition lie in $[J-\varepsilon,J+\varepsilon]$. The limiting lower and upper integrals therefore both equal $J$ by K and arbitrariness of $\varepsilon$. Problem K identifies $J$ with the Lebesgue–Stieltjes integral. Taking real and imaginary parts gives the complex case since $f$ is real.
