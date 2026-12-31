# Chapter 9 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L99-L133)

**Status:** Solved

(i) A finite collection of rectangles induces finite membership partitions on the two carriers by their sides. The grid rectangles from these partitions are disjoint and each original rectangle is a union of grid cells. Every finite Boolean expression in the original rectangles is therefore a finite disjoint union of rectangles.

(ii) At each $x$ the sections of the disjoint union are disjoint and cover its section. Hence $\nu(F)\chi_E(x)=\sum_n\nu(F_n)\chi_{E_n}(x)$, using zero for a missing section even if its potential measure is infinite. Integrating by monotone convergence proves the cost identity.

(iii) Define $\lambda$ by summing the costs in any disjoint rectangle representation. Intersecting two representations gives a common refinement, and (ii) shows that neither total changes. This proves well-definedness and finite additivity, and uniqueness follows from (i). If $R=\bigsqcup_n R_n$ in the ring, intersect all rectangles of the representations of the $R_n$ with each rectangle representing $R$. Apply (ii) to each latter rectangle and sum. This proves countable additivity on the ring. Ring covers can be expanded to rectangle covers of the same cost, so the two outer measures coincide. By 8M the ring is measurable for this outer measure and retains its values. The Carathéodory sigma-algebra contains the generated product sigma-ring, giving (8).

(iv) Two assertions as printed require correction. A finite-cost rectangle can have one null side and a non-sigma-finite opposite side. For example $\{0\}\times[0,1]$ for Lebesgue measure and counting measure has cost zero but cannot lie in a rectangle with sigma-finite second side. The correct containment for a sigma-finite $A$ is

$A\subset (E\times F)\cup(N\times Y)\cup(X\times M)$,

where $E,F$ are sigma-finite and $\mu(N)=\nu(M)=0$. Indeed cover each finite-measure piece by countably many rectangles of finite total cost. Rectangles of positive finite cost have two finite-measure sides. Unite their respective sides to obtain $E,F$. Collect the zero-cost rectangles by their null sides to obtain $N,M$. Conversely these strips are null by (8) and $E\times F$ has a countable finite-cost rectangle cover. Thus the corrected condition is equivalent to sigma-finiteness.

Every measure satisfying (8) vanishes on these strips and agrees on $E\times F$ by D on the restricted sigma-finite spaces. Consequently it agrees on all $\hat\lambda$-sigma-finite sets. It is dominated by $\hat\lambda$ on every measurable set by taking the infimum of rectangle cover costs. Agreement also holds on every set containing finite-measure subsets of arbitrarily large measure, hence everywhere if $\hat\lambda$ is locally finite.

The stronger assertion of agreement on every set which is not an infinite atom is false. In the square of I let $A=\Delta\cup([0,1]\times\{0\})$. The diagonal has infinite $\hat\lambda$ measure, since a countable finite-cost cover could meet its parameter set only in a countable union of null sets and countable sets. The added row has measure one, so $A$ is not an infinite atom. Yet the section-sum measure $\xi$ of Example B gives $\xi(A)=1$ while $\hat\lambda(A)=\infty$. This also explains why local finiteness, rather than merely having a single positive finite subset, suffices in the uniqueness conclusion.
