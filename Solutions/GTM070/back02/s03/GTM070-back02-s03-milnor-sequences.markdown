# Theorem 3.1, Case 3. Sequences (3.3) and (3.4)

**Label:** Theorem 3.1, Case 3. Sequences (3.3) and (3.4)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/back02-s03-statement-and-proof-of-de-rham-s-theorem.tex#L188-L222)

For either tower $E_i$ with restrictions $r_i$, put $P=\prod_i E_i$ and $L(x)_i=x_i-r_i x_{i+1}$. Its kernel is the inverse limit. To see degreewise surjectivity, let $B_i$ be the eventual image in the fixed degree at stage $i$. The maps $B_{i+1}\to B_i$ are onto by choosing a common sufficiently late stage realizing both images. On $E_i/B_i$ sufficiently long composites into each fixed stage vanish. Thus $Lx=y$ in the quotient is solved by $x_i=\sum_{k\ge i}r_{i,k}y_k$, a finite sum at each stage, with $r_{i,i}=1$. Lift this solution arbitrarily. The remaining error lies in $\prod B_i$ and can be corrected recursively by surjectivity of their bonding maps.

The short exact sequence $0\to\varprojlim E_i\to P\xrightarrow{L}P\to0$ now gives $0\to\varprojlim^1 H^{q-1}(E_i)\to H^q(\varprojlim E_i)\to\varprojlim H^q(E_i)\to0$, since product cohomology is componentwise and the cokernel of $L$ on a countable tower computes $\varprojlim^1$. Integration commutes with restrictions and hence with $L$. Its stagewise cohomology isomorphisms give isomorphisms of both kernels and cokernels. The short five-lemma gives the comparison on $M$.
