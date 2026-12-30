# GTM039 · 1.2.C

- **Statement:** [ch01-s02-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s02-ex01-exercises.tex)
- **Status:** Solved
- **Statement issue:** (b) is false as stated: for T = 0 one has Q = 0 but P need not be 0. In general U*U is the projection on the part of M orthogonal to ker T ∩ M; U*U = P holds iff T is one-to-one on M

**a.** Let $T'\in\mathcal R'$ (the commutant). Then $T'$ commutes with $P$ and $T$, so $T'\mathcal M\subseteq\mathcal M$ and $T'T\mathcal M=TT'\mathcal M\subseteq T\mathcal M$. So $[T\mathcal M]$ is invariant under $\mathcal R'$. As $\mathcal R'$ is self-adjoint, also the orthogonal complement is invariant, and $Q$ commutes with $\mathcal R'$. So $Q\in\mathcal R''=\mathcal R$.

**b.** *As stated this is false.* If $T=0$ and $\mathcal M\ne0$, then $Q=0$, and $UU^\ast =0$ implies $U=0$, so $U^\ast U=0\ne P$. In general an element $T$ that is not injective on $\mathcal M$ can lower the size of the subspace.

*Corrected statement.* There is a partial isometry $U\in\mathcal R$ with $UU^\ast =Q$ and $U^\ast U=P_0\le P$, where $P_0$ is the projection on $\mathcal M\ominus(\mathcal M\cap\ker T)$. In particular $U^\ast U=P$ if $T$ is one-to-one on $\mathcal M$.

*Proof.* Let $TP=U|TP|$ be the polar decomposition of $TP\in\mathcal R$. By the text, both factors belong to the von Neumann algebra $\mathcal R$. By Exercise 1.2.B(b), $U$ has the initial space $(\ker TP)^\perp$ and the final space $[TP\mathcal H]=[T\mathcal M]$. So $UU^\ast =Q$. And $\ker TP=\mathcal M^\perp\oplus(\mathcal M\cap\ker T)$, whose orthogonal complement is $\mathcal M\ominus(\mathcal M\cap\ker T)$. This is $\mathcal M$ iff $\mathcal M\cap\ker T=0$. $\square$

So any subspace $[T\mathcal M]$ that can be reached from $\mathcal M$ by an operator of $\mathcal R$ can be reached by a partial isometry of $\mathcal R$ from a subspace of $\mathcal M$ whose projection is in $\mathcal R$. $\blacksquare$
