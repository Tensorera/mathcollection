# Chapter 2, Section 3, 3.5 Structural Reflection Theorem. (construction)

**Label:** 3.5 Structural Reflection Theorem. (construction)

[Source, lines 82–86](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s03-objects-with-structure.tex#L82)

**Status:** Solved

There is a direction mismatch in line 82. It declares $f:K\to UA$, whereas its subsequent left-to-right composites $f.g$ with $g:K\to UB$ and $f.h.g^{-1}$ require $f:UA\to K$. Use the latter orientation, equivalently invert every initially specified isomorphism. Below composition is in ordinary functional order.

Take pairs $(A,f:UA\cong K)$. Their preorder says that for all base maps $g:K\to UB$, admissibility of $gf:A\to B$ implies admissibility of $gf':A'\to B$. This is equivalent to admissibility of $f^{-1}f':A'\to A$, by taking $B=A$, $g=f^{-1}$ for necessity and composing for sufficiency. Thus equivalence of pairs means that the transition maps in both directions are admissible isomorphisms. It is an equivalence relation by composition.

Let the structures over $K$ be these equivalence classes. A base map $h:K\to L$ is admissible from $[A,f]$ to $[B,g]$ when $g^{-1}hf:A\to B$ is admissible. Changing representatives composes this arrow with admissible transition isomorphisms at its endpoints, so the condition is invariant. Identities and composition follow from $f^{-1}f=1$ and cancellation of the intermediate transport isomorphisms. For a base isomorphism $r:K\to L$ and $[B,g]$ over $L$, the class $[B,r^{-1}g]$ is a structure over $K$ making $r$ an isomorphism. Any other such structure has admissible transition maps in both directions to this one, proving uniqueness. This gives a category of objects with structure.

The functor $\Phi(A)=[A,1_{UA}]$ acts on morphisms by their underlying maps. Its defining admissibility condition makes it full and faithful, and $f$ gives an isomorphism $\Phi(A)\to[A,f]$, so it is representative. If $\mathcal A$ is antisymmetric, equality of two image objects forces identity admissibility both ways and hence equality of the original objects. Thus the functor identifies $\mathcal A$ with a full representative subcategory. The factorization argument of part (2) proves reflection. For an arbitrary concrete category first apply 3.4. Any two reflections are uniquely isomorphic over the original functor by the free-object argument of 2.2, so the necessity in (2) follows from fullness and representativity of this constructed reflection.
