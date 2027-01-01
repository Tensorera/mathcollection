# 17.2.5. Theorem. (iv) Formula (5) and lesser monomials.

**Label:** 17.2.5. Theorem. (iv) Formula (5) and lesser monomials.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L154)

**Status:** Solved

By (1), $t_i^a=t_i+Q_i$, where $Q_i$ uses only $t_1,\ldots,t_{i-1}$ and its coefficients are rational polynomials in the coordinates of $a$. Expand the translate of $M=\prod_i t_i^{m_i}$ as $\prod_i(t_i+Q_i)^{m_i}$. The term selecting the original variable at every occurrence is $M$. For any other term let $k$ be the largest index where a $Q_k$ was selected. Exponents at larger indices are unchanged and the exponent at $k$ is smaller, since no substituted polynomial at a smaller index can restore $t_k$. This gives exactly the order comparison in the source.

For a uniform termination argument assign weight one to $t_1$ and recursively give $t_i$ a positive integer weight larger than the weighted degree of every monomial in $Q_i$. Such weights exist because (1) has finite support. In every changed term the weighted degree strictly decreases. Hence $(\hat a-I)^{d+1}M=0$ for a monomial of weighted degree $d$.

Strictly speaking $\hat a-I$ is an additive or rational linear endomorphism. It is generally not a ring endomorphism, despite the source's wording. Only linearity is used in this argument.
