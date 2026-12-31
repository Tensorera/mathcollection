# Chapter V, §4, embedded verification of the coordinate-hyperplane correction

**Label:** Chapter V, §4, embedded verification of the coordinate-hyperplane correction

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch05-s04-p-adic-analytic-expression-for-the-zeta-function.tex#L35) · [Inclusion-exclusion](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch05-s04-p-adic-analytic-expression-for-the-zeta-function.tex#L41)

**Status:** Solved

For nonempty $I\subseteq\{1,\ldots,n\}$ let $H_I$ be the locus $f=0$ with $X_i=0$ for all $i\in I$. A point with exactly $k>0$ zero coordinates receives weight $\sum_{j=1}^k(-1)^{j+1}\binom kj=1$ in the alternating sum of the indicators of these loci. A point with no zero coordinate receives weight zero. Thus $N_s-N'_s=\sum_{I\ne\varnothing}(-1)^{|I|+1}\#H_I(\mathbb F_{q^s})$. Exponentiating the corresponding logarithmic series gives $Z/Z'=\prod_{I\ne\varnothing}Z(H_I;T)^{(-1)^{|I|+1}}$.

After setting the selected variables equal to zero the equation has fewer variables. A zero polynomial gives the entire smaller affine space, a nonzero constant gives the empty set, and otherwise the induction hypothesis applies. Every factor is meromorphic and nonzero as a function since its constant term is one. The product and its reciprocal are meromorphic, proving the asserted reduction.
