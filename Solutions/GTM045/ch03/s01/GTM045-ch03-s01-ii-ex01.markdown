# II. The method of indicators. 1.

**Label:** II. The method of indicators. 1.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L4)

**Status:** Solved

Complementation replaces $I$ by $1-I$, intersection multiplies indicators, and disjoint union adds them. An ordinary union can first be disjointized or expressed by De Morgan's law. Expand and use $I_j^2=I_j$. Write $p_D=P(\bigcap_{j\in D}A_j)$ with $p_\varnothing=1$, $K=\{1,\ldots,k\}$ and $L=\{k+1,\ldots,m\}$. Taking expectations of $1-\prod_j(1-I_j)$ gives $\sum_{\varnothing\ne D\subseteq K\cup L}(-1)^{|D|+1}p_D$.

Line 12 juxtaposes an intersection and a big union without an explicit connective. Reading juxtaposition as intersection, the second indicator is $\prod_{j\in K}I_j(1-\prod_{j\in L}I_j)$, so the answer is $p_K-p_{K\cup L}$. If the intended event was that all the first $k$ occur and none of the others do, the big union of complements must instead be an intersection. Its probability is $\sum_{D\subseteq L}(-1)^{|D|}p_{K\cup D}$. If the two blocks are joined by union, the probability is $1-p_L+p_{K\cup L}$. Arbitrary subfamilies in these formulas are obtained by relabeling.
