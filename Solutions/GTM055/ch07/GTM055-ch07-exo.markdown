# Chapter 7 · O.

**Label:** O.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L95-L97) · [Proposition 7.2](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L281)

**Status:** Solved

Choose increasing finite-measure sets $E_n$ covering $N_f=\{f\ne0\}$ by taking partial unions of a sigma-finite cover. Define

```math
s_n=\chi_{E_n}2^{-n}\left\lfloor2^n\min(f,n)\right\rfloor.
```

These are nonnegative measurable simple functions, bounded and supported on finite-measure sets, so they are integrable. The increasing sets, increasing truncation levels and nested dyadic grids give $s_n\uparrow f$ pointwise. If the displayed supremum $M$ is finite, their integrals are bounded by $M$. Monotone convergence therefore gives integrability of $f$ and $\int f\,d\mu=\lim_n\int s_n\,d\mu\le M$. For an extended-valued $f$, finiteness also ensures that its infinite level set is null, since integrals of the approximants there grow without bound if that level set has positive measure.

Conversely if $f$ is integrable, monotonicity gives $\int s\,d\mu\le\int f\,d\mu$ for every admissible $s$. Hence $M\le\int f\,d\mu<\infty$, and the approximating sequence gives equality. If $f$ is not integrable but has sigma-finite support, the increasing approximant integrals must consequently tend to infinity.

For the requested failure without sigma-finiteness, give a singleton $X=\{x\}$ infinite mass and take $f=1$. Its support is not sigma-finite and it is not integrable. Every nonzero nonnegative simple function on this singleton has infinite integral. Thus the only admissible integrable simple function is zero and $M=0$.
