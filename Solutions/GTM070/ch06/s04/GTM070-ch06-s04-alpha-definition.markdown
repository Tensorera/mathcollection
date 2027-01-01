# §4. Well-definedness of α

**Label:** §4. Well-definedness of α

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s04-the-homology-of-the-tensor-product-of-chain-complexes-the-kunneth-theorem.tex#L4-L10)

For cycles $x\in K_m$ and $y\in L_n$ the tensor differential gives $\partial(x\otimes y)=0$. Replacing $x$ by $x+\partial a$ changes the tensor by $\partial(a\otimes y)$. Replacing $y$ by $y+\partial b$ changes it by $(-1)^m\partial(x\otimes b)$. Performing these replacements successively proves independence under simultaneous changes of representatives.

The map $([x],[y])\mapsto[x\otimes y]$ is additive in each argument because representatives of sums may be added. It is balanced over $\mathbf Z$ by the equality $(rx)\otimes y=x\otimes(ry)$. Hence it induces the unique homomorphism $\alpha:H_m(K)\otimes H_n(L)\to H_{m+n}(K\otimes L)$ with the specified formula.
