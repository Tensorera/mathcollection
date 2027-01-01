# Chapter 4 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L225-L237) · [Problem 3U](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L196) · [Problem 3D](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L30-L42)

**Status:** Solved

**(i) implies (ii).** A countable open cover is an open cover.

**(ii) implies (iii).** Metric spaces are Hausdorff and first countable, so Problem 3U applies. Explicitly, the closures of the successive tails of a sequence have a common point by countable compactness. Choose successively later terms within $1/n$ of that point to obtain a convergent subsequence.

**(iii) implies (iv).** Every sequence then has a Cauchy subsequence, proving total boundedness by [Problem P](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L220). Any Cauchy sequence has a convergent subsequence, hence converges itself by the triangle inequality. Thus $X$ is complete.

**(iv) implies (i).** Total boundedness gives a Cauchy subsequence of every sequence, and completeness makes it convergent. Hence $X$ is sequentially compact and therefore countably compact by Problem 3U. The union of finite $1/n$-nets is countable and dense. Balls with centers in this union and positive rational radii give a countable base, since inside any open ball about a point one can choose a sufficiently close center and a rational radius that includes the point and stays inside the original ball. Every open cover therefore has a countable subcover by selecting a covering member for each basic open set contained in one. Countable compactness reduces that subcover to a finite one.

The first three conditions depend only on the topology. Consequently their equivalence holds for every metrizable space. The ordinal space $W(\Omega)$ is countably compact but not compact by Problem 3D, so its order topology is not metrizable.
