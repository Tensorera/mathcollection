# Chapter 8 · Theorem 8.13 (Lebesgue).

**Label:** Theorem 8.13 (Lebesgue).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L804-L830)

**Status:** Solved

Write $u=t_{i-1}^{(n)}<t<v=t_i^{(n)}$. Splitting the numerator at $f(t)$ gives

$ q_n(t)=\frac{t-u}{v-u}\frac{f(t)-f(u)}{t-u}+\frac{v-t}{v-u}\frac{f(v)-f(t)}{v-t}. $

The coefficients are positive and sum to one, so the two slopes straddle $q_n(t)$. Both slopes tend to $f'(t)$ wherever the derivative exists and $t$ avoids the countable union of partition nodes. Assign zero at the nodes. Each step function is nonnegative and its integral telescopes to $f(b)-f(a)$. Its almost everywhere limit represents the derivative, so completeness of Lebesgue measure gives measurability and Fatou's lemma gives $\int_a^b f'\le f(b)-f(a)$.
