# Theorem 7.24.

**Label:** Theorem 7.24.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch07-s03-word-problem-for-groups.tex#L41) · [Theorem 7.22](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch07-s03-word-problem-for-groups.tex#L33) · [Theorem 6.5](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch06-recursively-enumerable-sets.tex#L90)

**Status:** Solved

Apply Theorem 7.22 to the r.e. nonrecursive diagonal halting set $K$. There is a fixed integral polynomial $P(x,y_1,\ldots,y_r)$ such that $e\in K$ iff $P(e,\mathbf y)=0$ has a solution in natural numbers. Given $e$, substitution into this fixed polynomial is an effective finite operation. Thus a decision procedure for natural-number solutions would decide $K$.

For the integral-solution version in the preceding discussion, replace each $y_i$ by $z_{i1}^2+z_{i2}^2+z_{i3}^2+z_{i4}^2$. Every integer tuple substituted this way gives nonnegative values, and Lagrange's four-square theorem represents every natural number in this form. The resulting effectively constructed integral polynomial therefore has an integer zero exactly when $e\in K$. An algorithm deciding integral solvability would again contradict Theorem 6.5.
