# GTM023 · Chapter IV · §2 · 4. (first occurrence)

[Source, lines 44–108](../../../../ConvertedLatex%28EN%29/GTM023/chapters/ch04-s02-ss01-centering-problems.tex#L44)

**Status:** Solved

**a)** First assume $n\ge1$. For invertible $P$, multiplicativity gives $F(P)F(P^{-1})=1$, so $F(PAP^{-1})=F(A)$. Let $D_i(t)$ scale the $i$th basis vector by $t$ and fix all others. Permutation conjugacy shows that $f(t)=F(D_i(t))$ is independent of $i$, and $D_i(t)D_i(u)=D_i(tu)$ proves multiplicativity of $f$ with $f(1)=1$.

For $i\ne j$ let $U(t)$ send $e_i$ to $e_i+te_j$ and fix the others. Conjugation by $D_j(2)$ gives $U(2t)$, while $U(2t)=U(t)^2$. Hence $F(U(t))=F(U(t))^2$, and invertibility gives $F(U(t))=1$. The hint at lines 91–105 requires $i\ne j$ here. For $i=j$ its map is $D_i(1+t)$, whose value need not be one.

Every invertible matrix is a product of transvections and nonzero coordinate scalings by Gaussian elimination. To include row exchanges explicitly, in the affected two coordinates the product $(I+E_{12})(I-E_{21})(I+E_{12})$ is $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, and multiplying on the left by $\operatorname{diag}(1,-1)$ gives the exchange. On every generator $F(A)=f(\det A)$, so multiplicativity proves the formula on invertible matrices.

If $A$ has rank $r<n$, invertible changes of domain and target basis give $A=PJ_rQ$ where $J_r=\operatorname{diag}(I_r,0)$. Since $J_r=\prod_{i>r}D_i(0)$, its value is $f(0)^{n-r}=f(0)$ by idempotence of $f(0)$. Hence $F(A)=f(\det P)f(0)f(\det Q)=f(0)=f(\det A)$.

**b)** The extra condition gives $f(t^n)=t^n$. Over $\mathbb C$ every scalar is an $n$th power, so $f$ is the identity. Over $\mathbb R$ every positive real is an $n$th power and $f(0)=0$. Since $f(-1)^2=1$, for $s>0$ one has $f(-s)=f(-1)s$, yielding either $f(t)=t$ or $f(t)=|t|$. For odd $n$ only the first is possible because $-1$ itself is an $n$th power. This proves the claimed alternatives.

In dimension zero the unique endomorphism is the identity, with determinant and $F$-value one. Taking $f(t)=t$ suffices in (a), and the asserted determinant formula is immediate in (b).
