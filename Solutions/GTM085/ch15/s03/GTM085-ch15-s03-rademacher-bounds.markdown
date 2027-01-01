# 15.3.1 (Rademacher estimates)

**Label:** 15.3.1 (Rademacher estimates)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s03-further-inequalities-involving-sidon-sets.tex#L14-L27)

For $g=\sum a_j\rho_j$, expanding $|g|^{2m}$ and pairing identical indices gives $\mathbb E|g|^{2m}\leq(2m-1)!!(\sum|a_j|^2)^m$. Indeed only tuples in which each index occurs an even number of times survive. Each such tuple admits a pairing, and summing absolute values over all pairings gives the upper bound. The arithmetic mean of $1,3,\ldots,2m-1$ is $m$. AM–GM therefore gives $(2m-1)!!\leq m^m$, proving (15.3.3) without the defective factorial estimate in 14.2.1.

For $p>2$ take $m=\lceil p/2\rceil$. Then $2m-2<p\leq2m$ and $m\leq p$, so monotonicity gives $\|g\|_p\leq\sqrt p\|g\|_2$. The upper bound $p\leq m$ printed at line 22 must be $p\leq2m$.

For (15.3.4) use the sharp real Khintchine inequality at exponent one, $\mathbb E|\sum b_j\rho_j|\geq2^{-1/2}(\sum b_j^2)^{1/2}$ for real $b_j$. Its complex extension follows by writing $g=u+iv$ and using the triangle inequality for the integral of the vector $(|u|,|v|)$. This gives $\mathbb E|g|\geq[(\mathbb E|u|)^2+(\mathbb E|v|)^2]^{1/2}\geq2^{-1/2}\|g\|_2$. The constant is attained for two equal real coefficients.
