# Theorem 7.6

**Label:** Theorem 7.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L175-L183)

Write $h^*$ for the open-cover entropy. Let $(\alpha_n)$ be the sequence of open covers whose diameters tend to zero, correcting the inconsistent sequence notation in line 179. For an arbitrary open cover $\beta$ of compact $X$ choose a positive Lebesgue number $L$. For all sufficiently large $n$, every member of $\alpha_n$ has diameter less than $L$ and hence lies in a member of $\beta$. Thus $\beta<\alpha_n$. Monotonicity of relative entropy gives $h^*(T,\beta)\le h^*(T,\alpha_n)$ eventually.

If $h^*(T)<\infty$, take the lower limit and then the supremum over $\beta$. We obtain $h^*(T)\le\liminf_n h^*(T,\alpha_n)\le\limsup_n h^*(T,\alpha_n)\le h^*(T)$. Thus the limit exists and equals the total entropy. If $h^*(T)=\infty$, for any finite $M$ choose $\beta$ with relative entropy exceeding $M$. The same eventual refinement forces $h^*(T,\alpha_n)>M$ eventually, giving divergence to infinity. No nesting of the covers is needed.
