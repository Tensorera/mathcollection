# Chapter 7 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L210-L214) · [Problem 1P](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L160)

**Status:** Solved

**(i)** Choose an increasing cofinal sequence $\lambda_n$ given by Problem 1P. Monotonicity gives $f=\sup_\lambda f_\lambda=\sup_n f_{\lambda_n}$ pointwise, so the extended limit is measurable up to a null set. The nonnegative functions $h_n=f_{\lambda_n}-f_{\lambda_1}$ increase to $f-f_{\lambda_1}$. Monotone convergence yields

```math
\int(f-f_{\lambda_1})\,d\mu=\lim_n\left(\int f_{\lambda_n}\,d\mu-\int f_{\lambda_1}\,d\mu\right).
```

Since $f_{\lambda_1}$ is integrable, the negative part of $f$ is integrable. Adding back its finite integral shows that the extended integral of $f$ equals the supremum of the sequence of integrals. Cofinality and monotonicity identify this supremum with $\lim_\lambda\int f_\lambda\,d\mu$. In particular $f$ is integrable exactly when the net of integrals is bounded **above**, or equivalently when one of its tails is bounded in $\mathbb R$.

The printed two-sided boundedness in $\mathbb R$ is too strong for a general directed set. On a singleton of mass one, use $\Lambda=\mathbb Z$ in its ordinary order and $f_k=\min(k,0)$. The directed set is countably determined and the increasing net has integrable limit zero, but the integrals are unbounded below. If the index set has a least element, the original boundedness formulation follows because that element supplies a lower bound.

For failure without countable determination, use Lebesgue measure on $[0,1]$ and direct all finite subsets $D$ by inclusion. Set $f_D=\chi_D$. The net increases pointwise to one and all its integrals are zero. Its limit has integral one. No countable family is cofinal since its union is countable. On $\mathbb R$ with Lebesgue measure the same example even has nonintegrable limit despite bounded integrals.

**(ii)** Interpret the primed net at line 214 as the specified net $f_\lambda$, as required by the conclusion and hint. Along an increasing cofinal sequence $\lambda_n$, the functions converge almost everywhere to $f$. The countably many domination conditions hold simultaneously off a null set, giving $|f|\le g$ almost everywhere and measurability and integrability of $f$. If the nonnegative error integrals did not tend to zero, there would be $\varepsilon_0>0$ such that arbitrarily far out some integral is at least $\varepsilon_0$. Choose $\mu_n\ge\lambda_n$ with this property. Because $\lambda_n$ eventually dominates every original index, so does $\mu_n$. Thus $f_{\mu_n}\to f$ almost everywhere. The countably many selected functions are dominated by $g$ simultaneously almost everywhere, so sequential dominated convergence gives $\int|f_{\mu_n}-f|\,d\mu\to0$, a contradiction. This proves the net assertion.
