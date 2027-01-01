# Recent Developments and Open Problems §5 Problem 11

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s05-structure-theory.tex#L13)

**Label:** Recent Developments and Open Problems §5 Problem 11

**Status:** Solved

A necessary condition is a bound on the cardinalities of subdirectly irreducible members, because a nontrivial direct decomposition gives two nonzero projection kernels with zero intersection. Such an algebra cannot be subdirectly irreducible.

A sufficient condition is $V=I\Gamma^a(K)$ for a class $K$ whose members have bounded cardinality. Indeed a Boolean product with two different nontrivial coordinates splits along a clopen set separating those coordinates. The restriction map to the two pieces is a bijection onto the product of the two restricted algebras by patching. Both restrictions are nontrivial by subdirectness. Thus a directly indecomposable Boolean product has at most one nontrivial coordinate, and projection to it is an isomorphism if one exists. Otherwise the product is trivial. In particular finitely generated discriminator varieties have a finite bound. By IV§9 Theorem 9.4 their indecomposables are simple, and by congruence distributivity and IV§6 Corollary 6.10 the nontrivial simple members belong up to isomorphism to $HS$ of the finite generating family.

The necessary condition alone is insufficient. Distributive lattices have only the two-element nontrivial subdirectly irreducible algebra, but contain chains of arbitrarily large size. Every chain is directly indecomposable because a product of two nontrivial lattices contains incomparable elements, obtained by reversing two strict coordinate comparisons.

Here is a necessary and sufficient characterization in terms of equation solving and simultaneous term interpolation over a **fixed set of small algebras**. It is infinitary, with no effectiveness claim. The size cutoff for the test algebras is independent of the bound being sought.

Put $\lambda=2^{\max(\omega,|\mathcal F|)}$ and take $K$ to consist of one representative of each member of $V$ of size at most $\lambda$. Then the varieties in question are exactly those satisfying both conditions below.

1. Every implication from a set $R$ of equations to one equation valid in $K$ is valid in $V$. Here all equations use a common nonempty variable set $X$, and validity means that every assignment solving all of $R$ solves the conclusion.
2. There is an infinite cardinal $\mu$ with the following property for every such $X,R$. Form the set $S$ of all solutions in $K$, tagging each assignment by its target. Regard terms as functions on $S$ by evaluation, with the value at each point in its tagged algebra. If there are more than $\mu$ distinct term functions, there are disjoint subsets $U,W$ of $S$ such that
   * on each subset at least two term functions have different restrictions,
   * agreement of two terms on $U\cup W$ forces agreement on $S$,
   * for every pair of terms $p,q$ there is one term $r$ agreeing with $p$ on $U$ and with $q$ on $W$.

The subsets need not exhaust $S$. This freedom allows solutions which depend on both factors. Condition 1 can equivalently be tested by asking that each implication valid in $K$ have an equational derivation from the identities of $V$ and $R$ with the variables of $X$ treated as constants, by equational completeness.

**Proof.** Suppose a bound exists. By the necessary condition above and Taylor's theorem (V§3 Theorem 3.7), every subdirectly irreducible member has size at most $\lambda$. Thus maps to $K$ separate points of every member by II§8 Theorem 8.6. Composing a counterassignment with a map separating the two conclusion values proves condition 1.

Take $\mu$ infinite at least as large as the bound. The term functions on $S$ form a subalgebra $A$ of the product of the tagged targets, including the one-element empty product. Above the threshold write $A\cong B\times C$ with both factors nontrivial. For each homomorphism from $B$ into a member of $K$, compose with the first projection and evaluate on the variable functions. This gives a solution since $R$ holds on those generators. Collect these solutions in $U$, discarding constant maps, and similarly form $W$ from $C$. No retained maps give the same solution across the two sets. Indeed agreement on generators would give identical maps on the product, and a map depending separately on either coordinate alone must be constant. Separation on each factor now gives the first two requirements. Taking the element with first coordinate from $p$ and second from $q$ and expressing it as a term gives the third.

Conversely let $A\in V$ have size greater than $\mu$. Use one variable $x_a$ per element and take $R$ to be its operation tables, i.e. all equations
$$f(x_{a_1},\ldots,x_{a_n})\approx x_{f^A(a_1,\ldots,a_n)},$$
including nullary operations. Solutions in $K$ are precisely homomorphisms out of $A$. For $a\ne b$ the identity assignment in $A$ refutes the implication to $x_a\approx x_b$, so condition 1 gives a separating solution. Consequently $a\mapsto x_a|_S$ identifies $A$ with the entire term function algebra, since the table equations make its image closed under all operations. Restricting functions to $U$ and $W$ gives a homomorphism into the product of the two restriction images. It is injective by agreement, surjective by interpolation, and both images are nontrivial. Thus $A$ decomposes, proving the bound. The same proof tests a specified finite bound $m\ge1$ by using $m$ in place of $\mu$.
