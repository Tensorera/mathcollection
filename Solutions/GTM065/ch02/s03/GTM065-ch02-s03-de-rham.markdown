# Theorem 3.15 (de Rham)

**Label:** Theorem 3.15 (de Rham)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch02-s03-cohomology-theory.tex#L441) · [Resolutions](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch02-s02-resolutions-of-sheaves.tex#L269)

For a smooth singular simplex $\sigma$ define $I\omega(\sigma)=\int_{\Delta^p}\sigma^*\omega$. Stokes' theorem gives $\delta I\omega=I(d\omega)$, and in degree zero integration evaluates functions at points. The resulting morphism of resolutions therefore induces the identity on the constant real sheaf. Local exactness follows from the Poincaré lemma for forms and the contraction of a coordinate ball for smooth singular cochains, using the smooth prism homotopy.

The form sheaves are fine by smooth partitions of unity. A degree-zero singular cochain assigns an arbitrary real value to each point. Thus this sheaf is soft by extension of a neighborhood representative by zero. Higher cochain sheaves are modules over it by the cup product, whose left degree-zero action multiplies a cochain's value by the function at the first vertex. Lemma 3.16 gives softness. The notation at line 452 must allow arbitrary functions in this identification, since singular cochains impose no continuity on the assignment.

Theorem 3.13 and naturality now identify the integration map on cohomology with the identity on $H^p(X,\mathbf R)$. If one uses the ordinary global smooth singular cochain complex before sheafification, the standard small-chain theorem gives the same cohomology. Indeed barycentric subdivision and its chain homotopy restrict to smooth simplices and make every finite chain subordinate to any prescribed open cover after sufficiently many subdivisions. This gives the usual comparison with germs of cochains.
