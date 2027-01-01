# Theorem 7.11.

**Label:** Theorem 7.11.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss07-nilpotent-and-solvable-groups.tex#L105-L111)

(i) For a homomorphism $f:G\to H$ and a subgroup $A\le G$, the equality $f([x,y])=[f(x),f(y)]$ gives $f(A')=f(A)'$. Indeed the images of the commutator generators of $A'$ generate exactly the commutator subgroup of $f(A)$, since each pair in the image has preimages in $A$.

Set $G^{(0)}=G$ and similarly for $H$. Induction now gives $f(G^{(i)})=f(G)^{(i)}\le H^{(i)}$ at every stage. The inclusion follows because the commutator subgroup operation preserves inclusions. If $f$ is onto, equality with $H^{(i)}$ holds. In particular $G^{(n)}=1$ implies $f(G)^{(n)}=1$. For a subgroup $K\le G$, applying the inclusion result to the embedding $K\to G$ gives $K^{(n)}\le G^{(n)}=1$. Thus homomorphic images and subgroups of solvable groups are solvable.

(ii) Let $q:G\to G/N$ be the quotient map. If $(G/N)^{(n)}=1$, the equality just proved gives $q(G^{(n)})=1$, so $G^{(n)}\le N$. Choose $k$ with $N^{(k)}=1$. By preservation of inclusions,

$$G^{(n+k)}=(G^{(n)})^{(k)}\le N^{(k)}=1.$$

Hence $G$ is solvable.
