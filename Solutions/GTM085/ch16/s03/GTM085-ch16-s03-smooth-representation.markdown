# 16.3.1(1)

**Label:** 16.3.1(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L10)

Let $F_j$ be the Fejér kernels and put $A_j=UF_j$. For smooth $f$, the approximate identity property in every derivative gives $F_j*f\to f$ in $C^\infty$. By the convolution identity for m-operators, $A_j*f=U(F_j*f)\to Uf$ distributionally.

Every smooth $h$ factors as $h=\check f*g$ with smooth factors, by splitting its rapidly decreasing Fourier coefficients into two rapidly decreasing factors. Consequently $A_j(h)=(A_j*f)(g)$ converges for every test function $h$. Uniform boundedness on the Fréchet space $C^\infty$ makes the family $A_j$ equicontinuous, so its pointwise limit $A$ is a distribution. For arbitrary smooth $f,g$ we now have $(A*f)(g)=A(\check f*g)=\lim_j(A_j*f)(g)=(Uf)(g)$. This proves the representation. Testing on $e_n$ gives uniqueness of $A$.

Conversely, convolution by a distribution sends smooth functions continuously into smooth functions. Indeed, if $|A(\psi)|\leq C\max_{j\leq k}\|\psi^{(j)}\|_\infty$, then $\|(A*f)^{(r)}\|_\infty\leq C\max_{j\leq k}\|f^{(r+j)}\|_\infty$. Linearity, translation commutation and the polynomial convolution identity follow from the definition and associativity. Thus this operator belongs to the claimed class.
