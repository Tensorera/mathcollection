# Theorem 23.9. — Deciding the theory of a product class

**Label:** Theorem 23.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch23-chapter-23-generalized-products.tex#L188)

**Status:** Solved

Reduce the input sentence $\chi$ by 23.3 to a partitioning list of factor sentences $\psi_0,\ldots,\psi_m$ and a Boolean index formula $\Phi$. Use the decision procedure for $K$ to compute $T=\{j:K\models\neg\psi_j\}$. These are exactly the factor types that cannot occur.

Form the Boolean sentence $\theta=\forall X_0\cdots\forall X_m((\operatorname{Part}(X_0,\ldots,X_m)\land\bigwedge_{j\in T}X_j=0)\to\Phi(\vec X))$, where the partition condition says the union is one and $X_i\cap X_j=0$ for every $i<j\le m$. The last index must be included in the disjointness condition.

Every product of members of $K$ gives a partition satisfying this antecedent. Conversely, given such a partition in $\mathcal P(I)$, for each nonempty part $X_j$ choose a member of $K$ satisfying $\psi_j$, possible since $j\notin T$. Use that member at every index of $X_j$. Partitioning of the factor formulas makes the resulting truth sets exactly the given parts. Therefore $PK\models\chi$ iff every power-set Boolean algebra satisfies $\theta$.

This last test is effective. If $q$ is the quantifier rank of $\theta$, power-set Boolean algebras whose underlying index sets have size at least $2^q$ agree on $\theta$. To see this, maintain the invariant that corresponding cells of the subsets already chosen have equal size below $2^r$ or both have size at least $2^r$, with $r$ quantifiers remaining. A new subset splits each cell in two. Match a small piece exactly and leave a large remainder, or make both pieces large when both original pieces are large. At rank zero emptiness of all cells determines every Boolean equality. Induction proves the test. Thus evaluate $\theta$ on the finite power sets of sizes of index sets $0,1,\ldots,2^q$. Acceptance in all these cases is equivalent to the required validity.
