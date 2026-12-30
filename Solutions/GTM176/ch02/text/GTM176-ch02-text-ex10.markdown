# GTM176 · Exercise 2.10

- **Statement:** [ch02-s04-local-representations-for-metrics.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s04-local-representations-for-metrics.tex)
- **Status:** Solved
- **Statement issue:** the claim "$UTM$ is connected if and only if $M$ is connected" needs $n=\dim M\ge2$: for $n=1$, e.g. $M=\mathbb R$, $UTM=\mathbb R\times\lbrace \pm1\rbrace$ is not connected

Let $\pi:TM\to M$ be the projection, $\dim M=n$.

**Submanifold.** Let $(E_1,\dots,E_n)$ be a smooth orthonormal frame over an open set $U$. The map $\Phi:\pi^{-1}(U)\to U\times\mathbb R^n$, $\Phi(v^iE_i|_ p)=(p,(v^1,\dots,v^n))$, is a diffeomorphism (a local trivialization). As the frame is orthonormal, $|v|_ g^2=\sum(v^i)^2$, so $\Phi(UTM\cap\pi^{-1}(U))=U\times S^{n-1}$, an embedded codimension-1 submanifold with boundary $\partial U\times S^{n-1}$. Such $U$ cover $M$, so $UTM$ is an embedded codimension-1 submanifold with boundary, and $\partial(UTM)=UTM\cap\pi^{-1}(\partial M)$. It is a closed subset of $TM$, as the preimage of $1$ under the continuous function $v\mapsto|v|_ g$; a closed embedded submanifold is properly embedded.

**Compactness.** If $UTM$ is compact and $n\ge1$, then $M=\pi(UTM)$ is compact. If $M$ is compact, cover it by finitely many compact sets $K_j$, each contained in a domain $U_j$ as above; $UTM$ is the union of the compact sets $\Phi_j^{-1}(K_j\times S^{n-1})$.

**Connectedness ($n\ge2$).** If $UTM$ is connected, so is its image $M$. Suppose $M$ is connected and $UTM=A\cup B$ with $A,B$ open, disjoint, nonempty. Each fiber $\cong S^{n-1}$ is connected, so it lies in $A$ or in $B$. So $\pi(A)$ and $\pi(B)$ are disjoint; they cover $M$, are nonempty, and are open, because $\pi|_ {UTM}$ is locally the projection $U\times S^{n-1}\to U$. This contradicts the connectedness of $M$. $\blacksquare$
