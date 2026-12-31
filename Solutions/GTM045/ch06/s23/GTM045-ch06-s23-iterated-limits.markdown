# 23.4 Central convergence criterion. — REMARK 2.

**Label:** 23.4 Central convergence criterion. — REMARK 2.

[Reader prompt](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch06-s23-23-solution-of-the-central-limit-problem.tex#L823) · [Conditions](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch06-s23-23-solution-of-the-central-limit-problem.tex#L638)

**Status:** Solved

The assertion that either the upper or the lower iterated limit alone can replace the generalized iterated limit for a prescribed target is false under the preceding hypotheses. Here is a counterexample satisfying even conditions (i) and (iii).

In row $n$ take $n$ independent fair signs $\epsilon_{nk}$ and let $X_{nk}=\sqrt{v_n/n}\,\epsilon_{nk}$, where $v_n=1$ for even $n$ and $v_n=2$ for odd $n$. The array is uniformly asymptotically negligible because the maximum absolute size tends to zero. For every fixed positive cutoff all variables are eventually below it, so all off-zero jump tails vanish and all truncated means vanish. In particular the centered measures $\bar F_{nk}$ of the text coincide eventually with $F_{nk}$. Both the sum of truncated variances in (ii) and the sum of centered truncated second moments in (ii') are eventually exactly $v_n$ for every fixed $\epsilon>0$.

Thus the iterated lower limit is one and the iterated upper limit is two. For target $N(0,1)$ the lower-limit-only test passes, and for target $N(0,2)$ the upper-limit-only test passes. Yet the row-sum transforms are $\cos(u\sqrt{v_n/n})^n$, tending to $e^{-u^2/2}$ along even rows and $e^{-u^2}$ along odd rows. There is no limiting law. No issue of atoms at a truncation boundary arises here.

The correct formulation requires agreement of both iterated bounds with the target Gaussian mass $b=\Psi(+0)-\Psi(-0)$. Indeed for either nonnegative expression $V_n(\epsilon)$ the generalized requirement that for every $\eta>0$ and all sufficiently small positive $\epsilon$ the values eventually lie within $\eta$ of $b$ is equivalent to $\lim_{\epsilon\downarrow0}\limsup_n|V_n(\epsilon)-b|=0$. Since $\limsup_n|V_n-b|=\max(\limsup_nV_n-b,b-\liminf_nV_n)$, this is equivalent to both iterated bounds tending to $b$. If actual row-sum convergence is already known, or an independent argument ensures equality of the two bounds, either notation then reports the common value. The single-bound substitution in line 823 cannot by itself serve as a sufficient convergence criterion.
