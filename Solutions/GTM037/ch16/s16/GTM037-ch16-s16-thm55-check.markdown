# Theorem 16.55. — Symmetric relations

**Label:** Theorem 16.55.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L775)

**Status:** Solved

The printed guard uses a binary predicate with one argument, and the walk in the displayed interpretation may return through the triangle and create an unwanted loop. Here is a guarded construction avoiding both issues.

Use four distinct parameters $d,t,p,q$. A vertex has type $D,T,P,Q$, respectively, if it is outside this parameter list and is adjacent to exactly the corresponding parameter among the four. On the nonempty domain $D$ interpret $R(x,y)$ by existence of a type $T$ vertex $u$ adjacent to a type $P$ neighbor of $x$ and a type $Q$ neighbor of $y$. Universally close the implication from distinctness and nonemptiness to the relativized translation. Any assignment satisfying the guard defines a binary structure, so valid sentences remain valid.

For a finite directed relation, make its elements type $D$. For every true pair $(x,y)$ add a private chain $x-a-u-b-y$ with internal types $P,T,Q$. Add only the indicated undirected edges and the type-marking edges. The two internal neighbors of each $u$ recover exactly its ordered endpoints, including when $x=y$. With the designated parameters this finite symmetric structure therefore witnesses failure of the translation of any sentence false in the original structure. Apply 16.51 and 6.25.
