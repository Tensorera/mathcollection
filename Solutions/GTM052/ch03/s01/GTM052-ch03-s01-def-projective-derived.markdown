# Proposition 1.2A.

**Label:** Proposition 1.2A.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch03-s01-derived-functors.tex#L121-L129)

**Status:** Solved

For the requested dual definitions, an object $P$ of an abelian category $\mathcal A$ is projective if every map $P\to C$ lifts through every epimorphism $B\twoheadrightarrow C$. Equivalently $\operatorname{Hom}(P,-)$ is exact, since it is always left exact and the lifting property supplies surjectivity. The category has enough projectives if every object is the quotient of a projective object.

A projective resolution of $A$ is an exact augmented chain complex $\cdots\to P_2\to P_1\to P_0\to A\to0$ with projective terms. With enough projectives choose a projective surjection onto $A$, then one onto its kernel, and continue. For an additive covariant right exact $F:\mathcal A\to\mathcal B$, define $L_iF(A)=H_i(F(P_\bullet))$ for $i\ge0$. Right exactness gives $L_0F=F$.

For an additive contravariant left exact $F$ and enough projectives, applying $F$ to the unaugmented projective resolution produces a cochain complex $F(P_0)\to F(P_1)\to\cdots$. Set $R^iF(A)=H^i(F(P_\bullet))$, with $R^0F=F$. For an additive contravariant right exact $F$ and enough injectives, take an injective resolution $0\to A\to I^0\to I^1\to\cdots$. Applying $F$ reverses arrows to give a chain complex $\cdots\to F(I^1)\to F(I^0)$. Define $L_iF(A)=H_i(F(I^\bullet))$, with $L_0F=F$.

For functoriality, lift a morphism successively to the corresponding resolutions by projectivity or injectivity. Two lifts differ by a null-homotopic map, obtained inductively by factoring the difference through the relevant kernels or cokernels and using the same lifting property. Additive functors preserve homotopies with degrees reversed in the contravariant cases. Thus the induced homology maps are independent of the choices, and comparison of resolutions of the identity proves canonical independence of resolution. The contravariant constructions reverse morphisms as required.
