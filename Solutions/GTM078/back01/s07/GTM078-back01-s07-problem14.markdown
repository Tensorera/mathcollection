# Recent Developments and Open Problems §7 Problem 14

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s07-applications-to-model-theory.tex#L6-L15)

**Label:** Recent Developments and Open Problems §7 Problem 14

**Status:** Solved

Here is an exact preservation criterion that applies even when the subdirectly irreducible class is not elementary. Let $K$ be the subdirectly irreducible members of $V$, let $T=\operatorname{Th}(K)$, and put $C=\operatorname{Mod}(T)$. Write $D_A$ for the graph of the actual ternary discriminator on a set $A$. Then the required varieties are exactly those satisfying the following condition: for every nonempty family $A_i\in C$, every $B\in C$ and every homomorphism $h:\prod_i A_i\to B$, the homomorphism carries coordinatewise discriminator tuples to discriminator tuples. Equivalently $h(t^{\prod}(x,y,u))=t^B(hx,hy,hu)$, where the operation on the product is computed coordinatewise. The criterion involves no unknown defining formula.

For necessity, the equivalence of the proposed existential conjunction of equations with the discriminator graph is a first-order sentence after universal closure. If true in $K$, it is true in $C$. Existential conjunctions of equations are preserved under products by combining witnesses coordinatewise and under homomorphisms by mapping witnesses. The criterion follows.

For sufficiency, let $P$ be all primitive positive formulas in four variables true of every discriminator tuple in every member of $C$. A primitive positive formula here means an existential conjunction of equations. Suppose $B\in C$ and $b\in B^4$ satisfies all of $P$ but is not a discriminator tuple. For every primitive positive formula $\psi$ that fails at $b$, choose $A_\psi\in C$ and a discriminator tuple $a_\psi$ at which it fails. Such a choice exists because $\psi\notin P$. Include one further pointed member of $C$ with a discriminator tuple if needed to make the family nonempty. Form their product $A$ and the coordinatewise tuple $a$. Every primitive positive formula true at $a$ holds at $b$, because otherwise its designated factor would contradict preservation by projection.

There is a homomorphism $A\to B'$ taking $a$ to $b$ in some elementary extension $B'$ of $B$. To see this, combine the elementary diagram of $B$ with the positive atomic diagram of $A$, identifying the names of the entries of $a$ with the corresponding names of $b$. Any repeated entries of $a$ force the same repetitions in $b$ by the preceding primitive positive implication. Each finite portion of the positive diagram, after existentially quantifying the other names, is a primitive positive condition true at $a$, hence at $b$. Compactness gives the claimed homomorphism and extension. Since $B'\in C$, the assumed preservation criterion forces $b$ to be a discriminator tuple in $B'$, contradicting elementarity.

Thus $T\cup P(\bar c)$ implies the discriminator graph condition on fresh constants $\bar c$. By compactness a finite subset of $P$ suffices. Its conjunction, with existential variables renamed apart and moved to the front, is a single discriminator formula. If $K$ is empty the requirement is vacuous. This proves the criterion in all cases.
