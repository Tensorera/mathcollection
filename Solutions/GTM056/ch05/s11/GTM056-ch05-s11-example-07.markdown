# Example 11.7

**Label:** Example 11.7

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s11-ss01-examples.tex#L38) · [Induced covering results](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s11-the-induced-covering-space-over-a-subspace.tex#L8)

**Status:** Solved

Write $X$ for the genus-two handlebody and $A=\partial X$. Retraction onto its two-circle spine identifies $\pi(X)$ with $F(a,b)$. The inclusion $i:A\hookrightarrow X$ is onto on fundamental groups and kills the meridians $c,d$. Thus every connected covering of $X$ restricts to a connected covering of $A$ with subgroup $i_*^{-1}(H)$, where $H$ is the subgroup for the handlebody covering.

Here are explicit examples. Cut the handlebody along two disjoint meridian discs dual to $a,b$, leaving a ball with two pairs of disc faces. Take copies of this ball indexed by a set $D$. For permutations $\sigma_a,\sigma_b$ of $D$, glue the positive face of type $s$ in ball $j$ to the negative face of the same type in ball $\sigma_s(j)$ using the original identification. Each interior point has a copy in each ball, and each seam has neighborhoods consisting of the paired half-neighborhoods, giving the covering charts. The same construction on boundary half-charts gives the induced surface covering. The resulting space is connected exactly when the permutations generate a transitive action.

For $D=\mathbb Z/n\mathbb Z$ take $\sigma_a(j)=j+1$ and $\sigma_b(j)=j$. The spine is an $n$-cycle with a $b$-loop at each vertex. This is the regular cover defined by $a\mapsto1,b\mapsto0$ modulo $n$. The boundary is a connected $n$-sheeted cover of the genus-two surface and has characteristic $-2n$, hence genus $n+1$. Taking $D=\mathbb Z$ with the same formulas gives an infinite chain of balls and an infinite cyclic covering. Taking $D=F(a,b)$ with right multiplication by $a,b$ gives the Cayley tree as spine and hence the universal handlebody covering. Its boundary covering corresponds to $\ker i_*$, the normal closure of $c,d$.
