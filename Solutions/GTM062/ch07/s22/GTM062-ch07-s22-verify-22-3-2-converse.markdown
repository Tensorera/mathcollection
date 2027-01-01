# 22.3.2. Theorem (A. I. Mal'cev). Converse construction.

**Label:** 22.3.2. Theorem (A. I. Mal'cev). Converse construction.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s22-ss03-the-local-theorem.tex#L74)

**Status:** Solved

For $y\ne e$, (5) gives $e\in A_y$ and (4) gives closure under $xy^{-1}$, so $A_y$ is a subgroup. If $A_z\nsubseteq A_y$, choose $u\in A_z\setminus A_y$. Then (3) with $x=u$ and middle variable $y$ shows that $\neg P(y,z)$ would imply $P(u,y)$, impossible. Thus $P(y,z)$ and (2) gives $A_y\subseteq A_z$. The subgroups form a chain.

Complete the chain by all cuts, equivalently all unions or intersections of its subchains with endpoints adjoined. These cuts are again comparable subgroups and form a complete chain. If $A<B$ is a jump choose $y\in B\setminus A$. Each basic subgroup containing $x$ but omitting $y$ witnesses $P(x,y)$, using (3), and this separation property persists under unions and intersections. Thus $A\le A_y$. Conversely $A_y$ omits $y$, so $A_y<B$ by comparability. Hence $A=A_y$. For every $b\in B\setminus A$ the same argument gives $A=A_b$. Axiom (6) shows $A^b\le A$ for these $b$, while elements of $A$ normalize $A$ automatically. Applying the inclusion also to inverses gives $A\trianglelefteq B$. This establishes subnormality.
