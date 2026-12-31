# Chapter 17 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L39-L49)

**Status:** Solved

(i) For finite $p$ and $\varepsilon>0$, Chebyshev's inequality gives $\mu(\{|f_n-f|>\varepsilon\})\le\varepsilon^{-p}\|f_n-f\|_p^p\to0$. For $p=\infty$ the exceptional set is null eventually. Thus norm convergence implies convergence in measure. On $[0,1)$ with Lebesgue measure, list the indicators of the intervals $[j2^{-k},(j+1)2^{-k})$, $0\le j<2^k$, in successive levels $k=1,2,\ldots$. Their $L_p$ norms are $2^{-k/p}\to0$ for finite $p$. Every point belongs to exactly one interval at each level and lies outside the others, so each point sees infinitely many ones and zeros. There is no almost-everywhere convergence.

(ii) Choose $n_k$ increasing with $\|f_{n_k}-f\|_p\le2^{-k}$. Lemma 17.3 applied to the nonnegative functions $|f_{n_k}-f|$ shows their sum is finite almost everywhere. Each summand therefore tends to zero there. This gives the desired subsequence.

(iii) Multiplication by $\chi_E$ is a contraction for every stated exponent. Since $f_n\chi_E=0$ as classes, $\|f\chi_E\|_p\le\|f-f_n\|_p\to0$. Hence $f$ vanishes almost everywhere on $E$.
