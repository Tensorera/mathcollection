# Chapter 2, Section 3, 3.4 Antisymmetrization Theorem.

**Label:** 3.4 Antisymmetrization Theorem.

[Source, lines 56–62](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s03-objects-with-structure.tex#L56)

**Status:** Solved

Let $U:\mathcal A\to\mathcal K$ be faithful and identify objects over the same base object when the identity is admissible in both directions. This is an equivalence relation by identities and composition. The two witnessing arrows are inverse because their composites have underlying identities and $U$ is faithful.

For classes $[A],[B]$, take as arrows the underlying maps of arrows $A\to B$. This description is independent of representatives: composing with the witnessing isomorphisms over the identities changes the endpoints without changing the underlying map. It is exactly the equivalence of arrows defined in the source. Composites of base maps are admissible by choosing matching intermediate representatives, so composition is well defined and inherits associativity and identities. The underlying functor $[U]$ is faithful, and the quotient functor $Q$ is full, faithful and surjective on objects. Objects admitting identity maps both ways in the new fiber have equivalent original representatives, so the fibers are antisymmetric.

If $H:(\mathcal A,U)\to(\mathcal B,V)$ is over the base and $\mathcal B$ is antisymmetric, equivalent objects have equal images because $H$ preserves the witnessing identity maps. Define $\Gamma[A]=HA$ and $\Gamma[\psi]=H\psi$. The latter is independent of representatives by faithfulness of $V$ and equality of the endpoints and underlying maps. This gives a functor over the base with $\Gamma Q=H$, unique since $Q$ is onto objects and full. Finally an isomorphism over the base preserves and reflects the fiber preorders, so antisymmetry is invariant under isomorphism. This proves the stated reflective and replete properties.
