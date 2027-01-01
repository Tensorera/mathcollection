# Theorem 3.8.

**Label:** Theorem 3.8.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss03-the-krull-schmidt-theorem.tex#L105-L139)

At stage $r$ assume the second decomposition has become $G=G_1\times\cdots\times G_{r-1}\times H_r\times\cdots\times H_t$. The first decomposition remains $G=G_1\times\cdots\times G_s$. Write $\varphi_i$ and $\psi_i$ for the respective coordinate projections followed by inclusion.

The identities at line 122 follow by evaluating on a product of coordinates. Each projection retains its own coordinate and replaces every other coordinate by $e$. It fixes its factor, has that factor as image, and is idempotent. Two different projections from the same decomposition compose to $0_G$. Multiplying all retained coordinates reconstructs the input, hence $\sum_i\psi_i=1_G$. The image of $\psi_i$ is $G_i$ for $i<r$ and $H_i$ otherwise. Consequently $\varphi_r\psi_i=0_G$ for $i<r$.

Every map retaining a subset of coordinates is an endomorphism commuting with conjugation, since multiplication and conjugation act coordinatewise. Any subsum of $\varphi_r\psi_i$ is the composition of $\varphi_r$ with such a map. Restrict these maps to $G_r$. They are normal endomorphisms there, and their sum for $i\ge r$ is the identity of $G_r$. Direct factors inherit both chain conditions, since their normal subgroups are normal in $G$. By Corollaries 3.6 and 3.7, some $\varphi_r\psi_j|_{G_r}$ is an automorphism, for otherwise all summands and hence the identity would be nilpotent.

Put $a=\psi_j|_{G_r}:G_r\to H_j$ and $b=\varphi_r|_{H_j}:H_j\to G_r$. Then $ba$ is invertible. The normal endomorphism $ab$ of $H_j$ cannot be nilpotent since $(ba)^{n+1}=b(ab)^na$ and $G_r$ is nontrivial. Corollary 3.6 therefore makes $ab$ invertible. These two invertibilities imply that $a,b$ are both injective and surjective. Relabel $j$ as $r$.

Let $L=G_1\cdots G_{r-1}H_{r+1}\cdots H_t=\ker\psi_r$. Since $\psi_r|_{G_r}$ is an isomorphism onto $H_r$, we have $G_r\cap L=1$. For every $g\in G$, choose $x\in G_r$ with $\psi_r(x)=\psi_r(g)$. Then $x^{-1}g\in L$, proving $G=G_rL$. Both subgroups are normal, so their commutators lie in their trivial intersection. This gives the desired internal direct product and proves the induction step. The map $\theta$ in the sketch is also normal because it is the pointwise product of the unchanged coordinate projections and $\varphi_r\psi_r$, each commuting with all conjugations. It is an isomorphism by the two product decompositions and invertibility of $b$.

After $\min(s,t)$ steps any surplus factors must be trivial, since the factors already exchanged exhaust $G$ in the shorter decomposition. Indecomposability excludes trivial factors, so $s=t$.

Source corrections at lines 131 and 139 are needed. The powers of $\varphi_r\psi_j$ are automorphisms on $G_r$, not necessarily on $G$. The nonnilpotent alternative for $\psi_j\varphi_r|_{H_j}$ follows from Corollary 3.6. The final matching indices begin at $1$, not $0$.
