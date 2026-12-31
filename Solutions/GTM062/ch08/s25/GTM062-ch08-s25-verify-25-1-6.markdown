# 25.1.6. Theorem.

**Label:** 25.1.6. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s25-on-algebraic-integers.tex#L82)

**Status:** Solved

Start with a rational basis of $k$ and multiply each member by a nonzero integer as in Exercise 25.1.1. The resulting integral elements $\omega_1,\ldots,\omega_n$ remain a rational basis. Let $\omega_j^*$ be their trace-dual basis. Choose a single positive integer $m$ clearing the integrality denominators of all $\omega_j^*$, for example the product of their individual multipliers.

For $\gamma=\sum_i\gamma_i\omega_i\in k_0$, duality gives $m\gamma_j=\operatorname{tr}(\gamma m\omega_j^*)$. The product is integral by Lemma 25.1.3, so its trace is an integer by Lemma 25.1.4. Consequently

```math
\bigoplus_i\mathbf Z\omega_i\ \subseteq\ k_0\ \subseteq\ \bigoplus_i\mathbf Z(\omega_i/m).
```

The outer groups are free abelian of rank $n$. A subgroup of a finitely generated free abelian group is free of finite rank, and the lower inclusion forces that rank to be $n$. This proves finite generation and the rank assertion used later.
