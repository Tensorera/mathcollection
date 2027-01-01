# Direct Limits

**Label:** Direct Limits — group axioms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch01-s11-direct-limits.tex#L4-L46)

Use a nonempty directed index set. For elements $x,y$ write $x_\nu,y_\nu$ for their images at a common upper stage and put $[x][y]=[x_\nu y_\nu]$. Given alternative representatives and upper stages, choose an upper bound of both stages and the finitely many stages witnessing equivalence of the representatives. At that bound the respective factors agree and transition homomorphisms carry both products to the same product. This proves well-definedness.

Transport three representatives to a single common stage. Associativity there gives associativity of their classes. Every stage identity represents the same class because transitions preserve identities. That class acts on either side as the identity. Inversion respects equivalence because transitions preserve inverses, and $[x^{-1}]$ is a two-sided inverse of $[x]$. Taking the original stage for two elements of $G_\lambda$ shows that $\theta_\lambda(x)=[x]$ is a homomorphism. Its value agrees with the class of every later image of $x$.

**Source qualification.** The pairwise upper-bound condition alone at line 4 allows an empty index set. In that case the displayed union and its quotient are empty, so this construction needs the usual nonemptiness convention for directed sets. The categorical limit of this kind, the empty colimit in groups, is the trivial group.
