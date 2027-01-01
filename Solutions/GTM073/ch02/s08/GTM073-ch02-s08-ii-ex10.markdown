# 10.

**Label:** 10.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex08-exercises.tex#L67)

Put $C_0(G)=1$. If $G$ is nilpotent, choose $n$ with $C_n(G)=G$. Reverse the upper central series by setting $G_i=C_{n-i}(G)$. All its terms are normal in $G$, and the defining property of the upper central series gives $G_i/G_{i+1}=C(G/G_{i+1})$. This is a series of the required kind.

Conversely, suppose the specified normal series exists. The centrality condition says that $[x,g]\in G_{i+1}$ whenever $x\in G_i$ and $g\in G$. We prove $G_{n-j}\le C_j(G)$ by induction on $j$. For $j=0$ the assertion is $G_n=1$. Given the assertion at $j$, every commutator of an element of $G_{n-j-1}$ with an element of $G$ lies in $G_{n-j}\le C_j(G)$. By the definition of the upper central series, $G_{n-j-1}\le C_{j+1}(G)$. At $j=n$ we obtain $G=G_0\le C_n(G)$, proving nilpotence.
