# Chapter 2 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L110-L122)

**Status:** Solved

**(i)** Line 112 writes $\varphi(x_\gamma,x_{\gamma'})$, which is undefined for the one-argument map given. The product-preservation condition is $\varphi(x_\gamma x_{\gamma'})=\varphi(x_\gamma)\varphi(x_{\gamma'})$. Necessity is immediate. For sufficiency the difference $D(u,v)=\varphi(uv)-\varphi(u)\varphi(v)$ is bilinear. Expanding both arguments in finite basis sums expresses $D$ as a sum of scalar multiples of its zero values on basis pairs.

**(ii)** The quotient projection is linear, satisfies $\pi(xy)=[xy]=[x][y]$ and has kernel $\mathcal J$. For any homomorphism and $k\in\ker\varphi$, the products $ak,ka$ both map to zero. Thus the kernel is a two-sided ideal. The image is a linear subspace closed under multiplication because $\varphi(a)\varphi(b)=\varphi(ab)$. Sending $[a]$ to $\varphi(a)$ on the quotient by the kernel is well defined and injective by the equivalence $\varphi(a)=\varphi(b)\iff a-b\in\ker\varphi$. It is linear, multiplicative and onto the image.

**(iii)** In a unital complex algebra define $\varphi_x(\sum_{j=0}^n a_j\lambda^j)=\sum_{j=0}^n a_jx^j$ with $x^0=1$. The identity $x^ix^j=x^{i+j}$ and (i) give multiplicativity. The required values on $1,\lambda$ force these values on all powers and hence all polynomials. If $yx=xy$, induction gives $yx^j=x^jy$ for each $j$, so $yp(x)=p(x)y$. Without a unit use only powers of positive degree on $\mathcal P_0$. They still form a basis with the same product rule, and the condition at $\lambda$ alone gives uniqueness. For a real algebra the same construction uses real polynomials and real linear maps. Arbitrary complex coefficients have no canonical evaluation in a real algebra without additional scalar structure.

**(iv)** In the unital setting, send each monomial $\lambda_1^{k_1}\cdots\lambda_n^{k_n}$ to $x_1^{k_1}\cdots x_n^{k_n}$ and extend linearly. Pairwise commutativity allows products of these images to be reordered and exponents added, proving multiplicativity on the monomial basis. The demanded values force all monomial images, including the constant one, and prove uniqueness.

**(v)** Conjugation is linear, and $(\eta S\eta^{-1})(\eta T\eta^{-1})=\eta ST\eta^{-1}$. The reverse conjugation $U\mapsto\eta^{-1}U\eta$ is a two-sided inverse, proving the asserted algebra isomorphism.
