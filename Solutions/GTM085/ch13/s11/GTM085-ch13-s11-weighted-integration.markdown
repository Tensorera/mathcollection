# 13.11.3 (integration against the weighted measure)

**Label:** 13.11.3 (integration against the weighted measure)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s11-theorems-of-hardy-and-littlewood-marcinkiewicz-and-zygmund.tex#L95-L115)

Write $dm=dx/(2\pi)$ and $w=\omega^{-2}$, assigning any harmless finite value on the exceptional null set where necessary. By definition $\nu(E)=\int_E w\,dm$. For a nonnegative simple function $h=\sum_j a_j1_{E_j}$ with disjoint measurable sets, linearity gives $\int h\,d\nu=\sum_j a_j\nu(E_j)=\int hw\,dm$.

For an arbitrary nonnegative measurable $h$, take simple $h_k\uparrow h$. Then $h_kw\uparrow hw$ almost everywhere. Monotone convergence for the two measures gives $\int h\,d\nu=\int hw\,dm$, including infinite values. The use of one period is justified by periodicity. Moreover the sets $\{\omega>1/j\}$ have finite $\nu$-measure by (13.11.9) and exhaust the circle up to a null set, so this weighted space is sigma-finite.
