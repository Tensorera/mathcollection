# Chapter 17 · The hyperinvariant subspace problem

**Label:** Does every non-scalar (bounded, linear) operator on an arbitrary infinite dimensional Banach space possess a nontrivial hyperinvariant subspace?

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L280)

**Status:** Solved

The arbitrary-Banach-space question has a negative answer in light of Read's theorem giving a bounded operator on $\ell_1$ without nonzero proper closed invariant subspaces. Such an operator cannot be scalar, since every line would then be invariant. Every hyperinvariant subspace is invariant under the operator itself, because the operator belongs to its own commutant. Thus that example has no nontrivial hyperinvariant subspace either.

For the elementary assertions, a scalar operator commutes with every bounded operator. Given $x\ne0$ and any $y$, Hahn–Banach gives a bounded functional $f$ with $f(x)=1$. The bounded rank-one map $v\mapsto f(v)y$ carries $x$ to $y$. A hyperinvariant subspace containing $x$ must therefore contain every $y$. In finite positive complex dimension a nonscalar operator $T$ has an eigenvalue $\lambda$. Its eigenspace $\ker(T-\lambda I)$ is nonzero and proper, since equality with the whole space would make $T$ scalar. Every operator commuting with $T$ preserves that kernel, so it is hyperinvariant.
