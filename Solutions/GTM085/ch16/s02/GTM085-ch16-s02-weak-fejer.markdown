# 16.2.5 (weak convergence of Fejér means)

**Label:** 16.2.5 (weak convergence of Fejér means)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s02-operators-commuting-with-translations-and-convolutions-m-operators.tex#L104)

Let $F_N$ be the even Fejér kernel and $dm=dx/(2\pi)$. By Fubini and evenness, for $f\in L^\infty$ and $g\in L^1$,

$$\left|\int(\sigma_Nf-f)g\,dm\right|=\left|\int f(\sigma_Ng-g)\,dm\right|\leq\|f\|_\infty\|\sigma_Ng-g\|_1\to0.$$

For $\mu\in M$ and $g\in C$, the same calculation gives $|(\sigma_N\mu-\mu)(g)|=|\mu(\sigma_Ng-g)|\leq\|\mu\|_M\|\sigma_Ng-g\|_\infty\to0$. The limits follow from the approximate identity property in $L^1$ and uniform Fejér convergence on $C$. These are exactly the two modes of convergence specified in the text.
