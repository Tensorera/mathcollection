# §3. Extension of the properties of §§II.2–II.5 to coefficients in G

**Label:** §3. Extension of the properties of §§II.2–II.5 to coefficients in G

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s03-definition-and-basic-properties-of-homology-with-arbitrary-coefficients.tex#L65-L144)

The normalized integral chain group is free on the nondegenerate cubes, so $C_n(X;G)$ is the direct sum of copies of $G$ indexed by those cubes. The differential is the same signed face sum applied with the given coefficients. Its square vanishes by tensoring the integral identity. For a subspace $A$, the chains supported in $A$ form a coordinate summand. Consequently $C_n(X,A;G)$ is the direct sum on nondegenerate cubes outside $A$, and $0\to C(A;G)\to C(X;G)\to C(X,A;G)\to0$ is exact.

Postcomposition on cubes preserves degeneracy and subspace chains. Tensoring the integral maps with $1_G$ therefore gives chain maps preserving identities and composition. The integral prism identity tensors to the same chain homotopy identity, including on relative chains for homotopies of pairs. Hence homotopic maps induce equal maps. Homotopy equivalences give inverse isomorphisms, and retractions yield split injections on homology by applying functoriality to $ri=1$.

Every cube lies in one path component, so the chain groups and homology split as direct sums over components. In degree zero, summing coefficients separately on components kills all boundaries. Conversely a finite zero-chain whose sum on each component is zero is the sum of boundaries obtained by joining its points to one chosen point per represented component. Thus $H_0(X;G)\cong\bigoplus_{\pi_0X}G$.

Finally the degreewise split exact sequence above gives the long exact sequence of the pair. Its connecting map sends a relative cycle lifted to $c$ to $[\partial c]$ in $A$. A change of lift or representative changes this by a boundary in $A$. The usual lift argument proves exactness, and the identity $\partial f_\#=f_\#\partial$ proves naturality.
