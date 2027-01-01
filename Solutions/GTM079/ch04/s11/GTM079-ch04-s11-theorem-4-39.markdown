# Theorem 4.39 (i)–(ii)

**Label:** Theorem 4.39 (i)–(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-sequence-entropy.tex#L30-L38)

(i) Under weak mixing, for any fixed finite previous join $D$, the joint probabilities of its atoms with the next translate of $\alpha$ are arbitrarily close to product probabilities at arbitrarily large times. Indeed each of the finitely many correlation errors exceeds a fixed tolerance on a density-zero set. Choose the next time so conditional entropy is at least $H(\alpha)-\epsilon$. The chain rule and the upper bound $nH(\alpha)$ give the desired supremum. Conversely failure of weak mixing gives a nonconstant eigenfunction, including a nonconstant invariant indicator in the nonergodic case. Its generated factor has precompact indicator orbits, since bounded continuous functions of the eigenfunction can be approximated along the compact group of scalar rotations in $L^2$, and are dense in that factor. A nontrivial binary partition there has positive entropy but zero sequence rate by the finite-net argument of Theorem 4.38.

(ii) Strong mixing makes the same successive choice possible inside every increasing sequence. Conversely if mixing fails there are events $A,B$ and increasing times $t_j$ with $|m(T^{t_j}A\cap B)-m(A)m(B)|\ge\delta>0$ (interchange the events if needed). For $\alpha=\{A,A^c\}$ and $\beta=\{B,B^c\}$, continuity and strict positivity of mutual information away from independence give $H(T^{t_j}\alpha\mid\beta)\le H(\alpha)-c$ for a fixed $c>0$. Every $n$-term subjoin has entropy at most $H(\beta)+n(H(\alpha)-c)$. No subsequence reaches the claimed supremum. The lowercase subscript in line 38 denotes the selected subsequence.
