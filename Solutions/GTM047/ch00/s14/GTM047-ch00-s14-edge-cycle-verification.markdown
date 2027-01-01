# Section 14 — edge cycles and the canonical homomorphism (2)

**Label:** Section 14 — edge cycles and the canonical homomorphism (2)

[Verification prompt](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-ex01-problem-set-14.tex#L3) · [Assertion (2)](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s14-the-fundamental-group-summary-14.tex#L128)

**Status:** Solved

For an edge path with successive vertices $v_0,\ldots,v_m$, the signed traversal chain is $Z^1(p)=\sum_{i=1}^m[v_{i-1},v_i]$, where a repeated vertex contributes zero and reversing an edge reverses its sign. Its boundary telescopes to $v_m-v_0=0$ for a loop. Concatenation appends the two traversal lists, so $Z^1(pq)=Z^1(p)+Z^1(q)$ as chains. Reversal negates the chain.

For homotopy invariance use the natural simplicial-to-singular homology isomorphism for a simplicial complex. On oriented simplexes it is induced by the affine singular parametrizations in a fixed vertex order. The singular homology class of a loop equals the sum of the classes of its successive singular edge traversals in the chain subdivision sense. Explicitly, cutting a path $a$ at parameter $s$ gives a singular 2-simplex by composing $a$ with the affine map of a triangle to $[0,1]$ having vertex values $0,s,1$. Its boundary is the two subpaths minus the original path. Iterating gives the edge sum modulo boundaries. A reversed traversal is homologous with opposite sign by the analogous triangle with parameter values $0,1,0$ and the fact that a constant singular 1-simplex is a boundary. Thus the simplicial cycle maps to the singular class of the loop.

A based homotopy on the square, split along a diagonal into two oriented singular triangles, has boundary equal to the two loops with opposite signs and the constant side paths, which cancel or are boundaries. Hence equivalent loops give identical singular homology classes. Injectivity of the simplicial-to-singular isomorphism proves $Z^1(p)\sim Z^1(p')$. Together with existence of simplicial representatives and exact additivity this defines the asserted canonical homomorphism $h$.
