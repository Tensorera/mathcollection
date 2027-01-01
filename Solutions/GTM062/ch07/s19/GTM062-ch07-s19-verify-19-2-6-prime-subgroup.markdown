# 19.2.6. Theorem. The normal subgroup of order p in the quotient.

**Label:** 19.2.6. Theorem. The normal subgroup of order p in the quotient.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s19-ss02-soluble-groups-satisfying-the-maximal-condition.tex#L67)

**Status:** Solved

The source's choice of a normal subgroup $H_1/H$ of order $p$ needs a justification beyond normality of a Sylow subgroup. Let $Q=G/H$ and let $S=P/H$ be its normal Sylow $p$-subgroup supplied by induction in the case $q\ne p$. Choose a normal cyclic-factor series $1=Q_0\le\cdots\le Q_n=Q$ for the supersoluble group $Q$.

Take the first $i$ with $S\cap Q_i\ne1$. This intersection is normal in $Q$, and its map to $Q_i/Q_{i-1}$ is injective because $S\cap Q_{i-1}=1$. It is therefore a nontrivial cyclic $p$-group. Its unique subgroup of order $p$ is characteristic and hence normal in $Q$. Call that subgroup $H_1/H$.

Now $H_1\trianglelefteq G$ and $|H_1|=pq$. The number of its Sylow $p$-subgroups divides $q<p$ and is one modulo $p$, so its Sylow $p$-subgroup $H_2$ is unique and characteristic in $H_1$. Thus $H_2\trianglelefteq G$. Applying induction to $G/H_2$ and lifting its normal Sylow $p$-subgroup proves the needed conclusion, with $H_2$ itself sufficient when the quotient has no $p$-part.
