# Chapter 17 · Example D.

**Label:** Example D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L378-L394)

**Status:** Solved

Translation invariance gives equality of the integrals of $|f(x+a)|^p$ and $|f(x)|^p$ for finite $p$, and preserves the nullity of each superlevel set at infinity. Thus $T_a$ is an isometry on classes. Evaluation yields $T_aT_b=T_{a+b}$ and $T_{-a}=T_a^{-1}$.

For finite $p$ and a measurable finite-measure set $A$, approximate $A$ in symmetric-difference measure by a finite union $B$ of bounded rectangles, using regularity. Each rectangle has symmetric difference with its translate tending to zero in measure by the product formula for its overlap. Finite unions inherit this property, and $\mu((A-h)\triangle A)\le2\mu(A\triangle B)+\mu((B-h)\triangle B)$. Hence $\|T_h\chi_A-\chi_A\|_p\to0$. Linearity gives the result for integrable simple functions. For general $f$ use $\|T_hf-f\|_p\le2\|f-s\|_p+\|T_hs-s\|_p$ and density. The group law transfers continuity to every $a$.

For $p=\infty$, the indicator of a unit cube has distance one from every sufficiently small nonzero translate. For any $h\ne0$, choose a ball of radius less than $|h|/2$. Its normalized indicator and its translate have disjoint supports. Their difference has norm $2^{1/p}$ for finite $p$ and one at infinity. Thus $\|T_h-I\|$ cannot tend to zero for any $p$. The converted subscript $\chi$ in the endpoint remark denotes $\infty$.
