# Section 2.4, Cartier duality verification

**Label:** Section 2.4, Cartier duality verification

**Source:** [Cartier Duals, line 34](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch02-s04-cartier-duals.tex#L34)

**Status:** Solved

Let $A$ be a commutative, cocommutative Hopf algebra finite projective over $k$. Write $D$ for the module dual. The evaluation pairing identifies $A^D\otimes A^D$ with $(A\otimes A)^D$, and similarly for all finite tensor powers, since finite projectives are summands of finite free modules. Under these identifications dualization reverses composition, preserves tensor products of maps and carries the flip to the flip.

On $B=A^D$ define $m_B=\Delta_A^D$, $u_B=\varepsilon_A^D$, $\Delta_B=m_A^D$, $\varepsilon_B=u_A^D$, $S_B=S_A^D$. Dualizing coassociativity and both counit identities gives associativity and both unit identities on $B$. Dualizing associativity and the two unit identities gives the coalgebra identities. Cocommutativity of $A$ gives commutativity of $B$, and commutativity of $A$ gives cocommutativity of $B$.

For compatibility, the transpose of $\Delta_A m_A=(m_A\otimes m_A)(1\otimes\tau\otimes1)(\Delta_A\otimes\Delta_A)$ is precisely $\Delta_B m_B=(m_B\otimes m_B)(1\otimes\tau\otimes1)(\Delta_B\otimes\Delta_B)$. The identities $\Delta_Au_A=u_A\otimes u_A$ and $\varepsilon_A m_A=\varepsilon_A\otimes\varepsilon_A$ exchange roles, and $\varepsilon_Au_A=1_k$ transposes to its counterpart. Finally transposing $m_A(S_A\otimes1)\Delta_A=u_A\varepsilon_A=m_A(1\otimes S_A)\Delta_A$ gives both antipode identities on $B$.

Thus $B$ is again a finite projective Hopf algebra. The natural evaluation isomorphism $A\to A^{DD}$ respects every structure map by naturality and tensor compatibility. Transposition carries a Hopf map to a Hopf map in the reverse direction, with inverse given by transposing again and using evaluation. Passing to represented functors proves biduality and the claimed Hom bijection for finite commutative group schemes.
