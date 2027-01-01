# The category of sets

**Label:** The category of sets

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss07-categories-products-coproducts-and-free-objects.tex#L9-L33)

For sets $A,B$, the functions $A\to B$ form a set since their graphs are subsets of $A\times B$. To satisfy the disjointness convention in Definition 7.1, regard each function as carrying its domain and codomain along with its graph.

For $f:A\to B$ and $g:B\to C$, the function $gf:A\to C$ is defined by $(gf)(a)=g(f(a))$. If $h:C\to D$, both $h(gf)$ and $(hg)f$ take $a$ to $h(g(f(a)))$, proving associativity. The function $1_A(a)=a$ satisfies $f1_A=f=1_Bf$. These statements remain true for empty domains.

A morphism with a two-sided inverse is injective by applying the left inverse to equal values and surjective by using the right inverse to obtain preimages. Conversely, a bijection has an inverse function assigning each target element its unique preimage. Hence the equivalences are exactly the bijections.
