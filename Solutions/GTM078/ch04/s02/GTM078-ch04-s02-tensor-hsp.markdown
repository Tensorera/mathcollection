# IV§2 Verification of the behavior of ⊗ under H, S, and P

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s02-boolean-rings.tex#L268-L274) · [Stone's translations](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch04-s02-boolean-rings.tex#L106-L124)

**Label:** IV§2 Verification of the behavior of ⊗ under H, S, and P

**Status:** Solved

**(i)** The ring operations on a Boolean algebra are Boolean terms, namely symmetric difference, meet, the identity unary operation, and the same bounds. A Boolean homomorphism commutes with every Boolean term by induction on its construction. It therefore preserves the translated ring operations. Its underlying map is unchanged, so surjectivity is preserved as well.

**(ii)** A Boolean subalgebra contains the bounds and is closed under every Boolean term. Hence it is closed under the translated operations. Their evaluations are the restrictions of the corresponding evaluations in the larger algebra, proving the translated subalgebra assertion.

**(iii)** Terms evaluate coordinatewise in direct products. Thus each translated operation on the product has exactly the coordinate functions obtained by translating the factors individually. The universe and constants agree, giving equality of the two product algebras.

In the reverse direction the Boolean operations are the ring terms $x+y+xy$, $xy$, $1+x$ and the original constants. The same arguments apply. Since double translation recovers the original algebra, the correspondence respects homomorphic images, subalgebras and products in both directions.
