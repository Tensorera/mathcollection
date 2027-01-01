# 6.6

**Label:** 6.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch06-s06-ex01-exercises.tex#L66)

## Solution

**(a)** Each irregular index $j$ gives by Ribet's theorem a nonzero component of the $p$-primary class group for the character $\omega^{1-j}$. These characters are distinct and odd. Their direct sum lies in the minus part, whose order is the $p$-part of $h^-$: extension and norm on the real subfield identify its $p$-class group with the plus part because two is invertible on $p$-groups. Hence $p^{i(p)}\mid h^-$.

For $K=\mathbb Q(\zeta_p)$ one has $|d_K|=p^{p-2}$ and $|d_{K^+}|=p^{(p-3)/2}$. Brauer–Siegel applies to both normal families, whose degrees are $o(\log|d|)$. The CM regulator ratio is $2^{(p-3)/2}$ divided by the unit index, which is at most two, so its logarithm is $O(p)$. Subtracting the two Brauer–Siegel formulas yields

$$\log h^-=\tfrac12\left(p-2-\frac{p-3}{2}\right)\log p+o(p\log p)=\tfrac p4\log p+o(p\log p).$$

Taking logarithms of the divisibility proves $i(p)\le p/4+o(p)$.

**(b)** Under the proposed Poisson model, the expected count is $\pi(x)e^{-1/2}/(2^k k!)$. Equating this to one and using the prime number theorem and Stirling's formula yields

$$\log x-\log\log x+o(1)=k\log k+(\log2-1)k+O(\log k).$$

Thus $\log x\sim k\log k$. Writing $y=\log x$, taking logarithms first gives $\log k\sim\log y$, and substitution gives $k\sim y/\log y$. If the first occurrence of each index follows this predicted scale, any prime with index $k$ is at least that large, so the model predicts $i(p)=O(\log p/\log\log p)$. This last conclusion is heuristic, conditional on the occurrence assumption.

## Source note

The relative class number asymptotic is labeled [Theorem 4.20](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch04-dirichlet-l-series-and-class-number-formulas.tex#L722) in this TeX. The preceding 4.19 is a discriminant lemma.
