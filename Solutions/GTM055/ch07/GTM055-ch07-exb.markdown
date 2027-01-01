# Chapter 7 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L12-L16) · [Theorem 7.6](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L347-L355) · [Proposition 6.6](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L494-L506)

**Status:** Solved

For $\alpha\ne0$, linearity of the domain gives $\alpha\chi_E\in\mathcal L$ exactly when $\chi_E\in\mathcal L$, equivalent to $\mu(E)<\infty$ by (6). For a nonzero simple function $s$, let $c>0$ be the smallest modulus of a nonzero value and $N_s=\{s\ne0\}$. Then $c\chi_{N_s}\le|s|$, so integrability implies $\mu(N_s)<\infty$ by (L1). Conversely finite measure of the support makes each nonzero level set finite in measure, so summing their scalar multiples of indicators gives an integrable representation. The zero function uses the empty sum. Vanishing outside a finite-measure set is equivalent to finite measure of the measurable support. For any representation with finite-measure sets, disjointness is unnecessary because linearity gives $L(s)=\sum_i\alpha_i\mu(E_i)$.

**(i)** Suppose $\mu\le\mu'$ and $0\le f\in\mathcal L'$. Choose measurable simple $0\le s_n\uparrow f$ by Proposition 6.6. Each $s_n$ belongs to $\mathcal L'$ by domination. Its nonzero level sets have finite $\mu'$-measure and hence finite $\mu$-measure. The disjoint positive level-set representation gives $L(s_n)\le L'(s_n)\le L'(f)$. Thus the increasing sequence of $L$-integrals is bounded. [Proposition 7.2](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L281) gives $f\in\mathcal L$ and $L(f)=\lim_nL(s_n)\le L'(f)$. For arbitrary complex $f\in\mathcal L'$, apply this to $|f|$ and then use (L1) to obtain $f\in\mathcal L$.

**(ii)** For equal associated measures, (i) in both directions gives identical domains and equal integrals on all nonnegative members. Positive and negative parts give equality on real functions. Splitting into real and imaginary parts and using linearity gives equality on complex functions, proving uniqueness.
