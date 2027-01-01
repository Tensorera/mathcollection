# Chapter 7 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L84-L90) · [Measurable-space convention](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L410-L412)

**Status:** Solved

The conclusion describes $(X,\mathbf S_0)$ as a measurable space, which under the book's definition requires $X\in\mathbf S_0$. The hypothesis that $\mathbf S_0$ is a sigma-ring and approximates all measurable sets modulo null sets does not by itself imply that inclusion. For example take $X=\{a,b\}$ with unit mass at $a$ and zero mass at $b$, $\mathbf S=\mathcal P(X)$ and $\mathbf S_0=\{\varnothing,\{a\}\}$. Every measurable set agrees almost everywhere with a member of $\mathbf S_0$, yet $X\notin\mathbf S_0$. There is no everywhere defined map measurable in the usual inverse-image sense with this domain sigma-ring, since the inverse image of the full target is $X$.

Assume the intended additional hypothesis $X\in\mathbf S_0$, or enlarge the sigma-ring to $\sigma(\mathbf S_0\cup\{X\})$ inside $\mathbf S$. For an $\mathbf S$-measurable complex function $f$ choose measurable simple functions $s_n\to f$ pointwise by [Problem 6S](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L128-L130). In each finite representation $s_n=\sum_j c_{nj}\chi_{E_{nj}}$, replace each $E_{nj}$ by an $E^0_{nj}\in\mathbf S_0$ with null symmetric difference. The resulting $s_n^0$ are measurable for the smaller sigma-algebra. Outside the countable union of these null differences they satisfy $s_n^0=s_n$ simultaneously, hence converge to $f$.

The convergence set of the complex sequence $s_n^0$ is measurable for the smaller sigma-algebra by the countable Cauchy criterion. On that set take the limit, and put zero elsewhere. The resulting $f_0$ is measurable for the smaller sigma-algebra and equals $f$ almost everywhere. Extended real functions are handled by applying the same construction to a bounded continuous one-to-one transform of the extended line onto a closed interval and then taking its inverse, assigning an interval value on any exceptional set.

If $f$ is integrable, so is $f_0$ for $\mu$ and their integrals agree by almost-everywhere equality. [Problem M](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L77) then gives integrability for the restriction and $\int_X f\,d\mu=\int_X f_0\,d(\mu|_{\mathbf S_0})$ under the intended measurable-space hypothesis. The enlargement alternative gives the corresponding statement for the enlarged sigma-algebra.
