# Chapter 1, Section 5, 5.48 (equational presentation)

**Label:** 5.48 (equational presentation)

[Source, lines 492–503](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L492) · [Complete lattice operations, 5.47](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L461)

**Status:** Solved

Take operations $\bigvee_n,\bigwedge_n$ in every cardinal arity, including the empty bounds $0,1$, and a unary $c$. One explicit set of equation schemes for joins is singleton evaluation and flattening $\bigvee_{i\in I}\bigvee_{j\in J_i}x_{ij}=\bigvee_{(i,j)\in\coprod_iJ_i}x_{ij}$, together with invariance under surjective reindexing $\bigvee_{i\in I}x_{s(i)}=\bigvee_{j\in J}x_j$ for every surjection $s:I\to J$. Use the dual schemes for meets, identifying indexing sets with cardinals by bijections. Add binary absorption $x\vee(x\wedge y)=x=x\wedge(x\vee y)$, the two binary distributive laws, and $x\vee cx=1$, $x\wedge cx=0$.

The join schemes make the operations depend only on the set of inputs and give the singleton and union laws. The argument of 5.15 therefore gives all suprema in the order $x\le y$ iff $x\vee y=y$. The dual schemes give infima, and absorption ensures the two orders coincide since $x\vee y=y$ iff $x\wedge y=x$. The remaining laws give a bounded distributive complemented lattice. Complements are unique, since if $b,d$ complement $x$ then $b=b\wedge(x\vee d)=b\wedge d$ and symmetrically $d=b\wedge d$.

For the Boolean ring convention set $xy=x\wedge y$ and $x+y=(x\vee y)\wedge c(x\wedge y)$. By distributivity and De Morgan this is $(x\wedge cy)\vee(cx\wedge y)$. The ring laws follow by partitioning $1$ into the pairwise disjoint intersections selecting one literal $x$ or $cx$ for each of the finitely many variables of an identity. On each such piece the operations are ordinary multiplication and addition modulo two, so both sides of every Boolean ring identity agree there and hence globally. Conversely all complete Boolean algebras satisfy the displayed schemes. Maps preserving all joins and complements preserve all meets by De Morgan, and thus exactly the required homomorphisms result.
