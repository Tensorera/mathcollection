# Chapter 7 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L137) · [Counting measure](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L424) · [Problem 4N](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L172-L195)

**Status:** Solved

If the indexed family is summable, Problem 4N gives absolute summability and shows that the nonzero support $D$ is countable. Its function $f$ is measurable even if the counting-measure sigma-algebra contains only the required singletons and their sigma-algebra, since every subset of $D$ is countable and the zero level is its measurable complement. Exhaust $D$ by finite sets $D_n$. The finite sums $\sum_{\gamma\in D_n}|\lambda_\gamma|\chi_{\{\gamma\}}$ increase to $|f|$, so

```math
\int_\Gamma|f|\,d\kappa=\lim_n\sum_{\gamma\in D_n}|\lambda_\gamma|=\sum_{\gamma\in\Gamma}|\lambda_\gamma|<\infty.
```

The equality with the indexed sum follows because every finite subset of the support eventually lies in $D_n$. Thus $f$ is integrable.

Conversely if $f$ is integrable, $\sum_{\gamma\in F}|\lambda_\gamma|=\int_F|f|\,d\kappa\le\int_\Gamma|f|\,d\kappa$ for every finite $F$. The finite sums of the nonnegative family are bounded, giving absolute summability and hence summability by Problem 4N. The support is again countable. On its finite exhaustion $f\chi_{D_n}\to f$ and $|f\chi_{D_n}|\le|f|$. Dominated convergence gives $\int f\,d\kappa=\lim_n\sum_{\gamma\in D_n}\lambda_\gamma=\sum_\gamma\lambda_\gamma$, including zero or finite support.
