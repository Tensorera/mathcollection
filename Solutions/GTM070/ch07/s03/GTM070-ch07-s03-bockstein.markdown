# §3. Exactness and naturality of the cohomology Bockstein

**Label:** §3. Exactness and naturality of the cohomology Bockstein

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch07-s03-coefficient-homomorphisms-and-the-bockstein-operator-in-cohomology.tex#L24-L42)

For $0\to G'\xrightarrow{h}G\xrightarrow{k}G''\to0$, cochain exactness at the first two terms follows pointwise. Surjectivity at the last follows by lifting values on a basis of the free relative chain group. Given a $G''$-cocycle $u$, lift it to $v$ and write $\delta v=hw$. Then $\delta w=0$ by injectivity and $\beta[u]=[w]$. Changing $v$ by $ha$ changes $w$ by $\delta a$, and changing $u$ by a coboundary permits adding a lifted coboundary to $v$. Pullback preserves these equations, so $f^*\beta=\beta f^*$. A morphism of coefficient sequences likewise carries each lift equation to the corresponding equation, giving naturality in the sequence.

For the pair connecting map $D$, one has $D\beta=-\beta D$. Start with $u$ on $A$ and $v,w$ as above. Extend $v,w$ to $V,W$ on $X$. The relative cochain $\delta V-hW$ lifts $\delta(kV)$, a representative of $D[u]$. Its coboundary is $-h\delta W$, yielding $\beta D[u]=-[\delta W]=-D\beta[u]$.
