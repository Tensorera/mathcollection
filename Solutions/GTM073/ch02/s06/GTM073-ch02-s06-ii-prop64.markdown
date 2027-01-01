# Proposition 6.4.

**Label:** Proposition 6.4.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss06-classification-of-finite-groups.tex#L41-L49)

First construct $T$ in $S_3\times\mathbf Z_4$. Put $a=((123),2)$ and $b=((12),1)$. Then $|a|=6$, $a^3=b^2=(e,2)$ and $bab^{-1}=a^{-1}$. These relations reduce every word to $a^ib^j$ with $0\le i<6$ and $0\le j<2$. The twelve forms are distinct because $b\notin\langle a\rangle$, as seen from the first coordinate. Thus $T=\langle a,b\rangle$ has order twelve and is nonabelian.

Let $G$ be nonabelian of order twelve. Its action on the four cosets of a Sylow 3-subgroup $P$ has kernel contained in $P$. If the kernel is trivial, $G$ embeds as an index-two subgroup of $S_4$. Such a subgroup is $A_4$, since the corresponding nontrivial homomorphism to $C_2$ takes every transposition to the same nonidentity element by conjugacy and generation, so it is the sign map.

Otherwise $P$ is normal. Take a generator $c$ of $P$. Its conjugacy class is contained in the two nonidentity elements of $P$, so its centralizer has order twelve or six. By Cauchy's theorem choose $d$ of order two in this centralizer. Since $c,d$ commute, $(cd)^k=e$ implies $c^k=d^{-k}\in\langle c\rangle\cap\langle d\rangle=1$. Thus both three and two divide $k$, and $|cd|=6$.

Put $a=cd$ and choose $b\notin\langle a\rangle$. The cyclic subgroup of order six is normal of index two. Conjugation by $b$ must invert $a$, since its other possible action is the identity and would give an abelian group. Now $b^2\in\langle a\rangle$ is fixed by conjugation by $b$, hence is equal to its inverse. This leaves precisely $e$ and $a^3$. The two cases yield $D_6$ and $T$, respectively, by the same twelve normal forms as above.

The groups are distinguished by involution counts. The six reflections and half-turn give seven in $D_6$, the three double transpositions give three in $A_4$, and only $a^3$ has order two in $T$ because $(a^ib)^2=a^3$. All three therefore occur and are pairwise nonisomorphic.
