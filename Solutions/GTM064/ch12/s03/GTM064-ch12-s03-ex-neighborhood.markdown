# GTM064 · Appendix B · B.3.2. (neighborhood verification)

- **Label:** B.3.2. (neighborhood verification)
- **Statement:** [§B.3.2, line 16](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch12-s03-b-3-open-mapping-and-closed-graph-theorems.tex#L16)
- **Status:** Solved

Fix $k$ and write $C=\overline{T(U_k)}$. The seminorm ball $U_k$ is convex and symmetric about zero, so linearity and continuity of addition and scalar multiplication imply that $C$ is convex and symmetric as well. Nonmeagerness of $T(E)=\bigcup_{n\ge1}nT(U_k)$ gives some $n$ for which $\overline{nT(U_k)}$ has nonempty interior. Multiplication by $n$ is a homeomorphism, so this closure equals $nC$ and $C$ itself has nonempty interior.

Choose $y\in F$ and an open neighborhood $W$ of zero with $y+W\subset C$. Symmetry gives $-y\in C$. For every $w\in W$, convexity gives $w/2=((y+w)+(-y))/2\in C$. Thus $C$ contains the open neighborhood $W/2$ of zero. Because the defining seminorms $q_h$ are increasing, a sufficiently small closed seminorm ball $\{q_h\le\varepsilon\}$ lies in this neighborhood. Increasing $h$ and decreasing $\varepsilon$ only shrink the ball, allowing the indices to increase and the radii to tend to zero as required.
