# Chapter 7 · A.

**Label:** A.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L5) · [Definition (6)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L347-L353) · [Integral axioms](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L155-L169)

**Status:** Solved

Positivity of $L$ gives nonnegative values in (6), and the zero indicator gives $\mu(\varnothing)=0$. For disjoint measurable sets $A,B$, if both indicators are integrable then $\chi_{A\cup B}=\chi_A+\chi_B$ and linearity gives finite additivity. If either indicator is not integrable, the union indicator cannot be integrable by domination (L1). Both sides of the additivity equation are then infinite. This proves finite additivity and hence monotonicity.

Let $E_n\uparrow E$. If some $\mu(E_n)$ is infinite, monotonicity proves $\mu(E)=\lim_n\mu(E_n)=\infty$. Otherwise all the indicators are integrable. If their integrals are unbounded, monotonicity again forces $\mu(E)=\infty$. If bounded, the increasing numerical sequence is Cauchy, and for $m\ge n$,

```math
L(|\chi_{E_m}-\chi_{E_n}|)=\mu(E_m)-\mu(E_n).
```

Thus (L2) applied to the pointwise limit $\chi_E$ proves its integrability and $\mu(E)=\lim_n\mu(E_n)$. Finally apply this continuity from below to the finite partial unions of a disjoint sequence. Finite additivity gives the partial sums of the individual measures, so the limit is their infinite sum. Hence $\mu$ is a measure.
