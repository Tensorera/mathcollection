# §29.5 Simplicity criterion in the concluding remark

**Label:** 29.5 (unnumbered simplicity criterion)

[Source](../../../../ConvertedLatex%28EN%29/GTM021/chapters/ch29-s05-normal-subgroups-of-g.tex#L22)

**Status:** Solved

Write $D=G'$ and $Z=\bigcap_{g\in G}gBg^{-1}$. If $D\subseteq Z$, then $U\subseteq Z$ and $B=TU$. For every simple representative $n$, $nBn^{-1}\subseteq TUZ=B$ since $Z\subseteq B$ and $n$ normalizes $T$. This contradicts (T2) unless $S$ is empty, in which case $G=B=Z$ and the assertion holds. Thus assume $D\not\subseteq Z$.

The lemma of §29.5 and irreducibility give $G=DB=DT$. Put $B_D=B\cap D$, $N_D=N\cap D$, $T_D=T\cap D$. Then $N=N_DT$, so $N_D/T_D\cong W$. These groups give a Tits system in $D$. Indeed $B=B_DT$, and $T$ normalizes $B_D$ and $N_D$. Moving all $T$ factors to the end in words in $B,N$ gives $D=\langle B_D,N_D\rangle$, since the final factor for a word in $D$ belongs to $T_D$. Likewise for $n\in N_D$, $(BnB)\cap D=B_DnB_D$. This gives (T1) by restriction. If $nB_Dn^{-1}=B_D$ for a simple representative, then $nBn^{-1}=B$ since $n$ normalizes $T$, contradicting (T2).

As $T$ normalizes $U$, the $D$-conjugates of $U$ generate $D$. Also $U\triangleleft B_D$ is solvable and $D$ is perfect. Theorem 29.5 applied to $D$ gives simplicity of $D/(D\cap Z)$, since $G=DB$ identifies the two coset spaces and their action kernels intersect as stated.

Let $H$ be normalized by $D$. Then $H\cap D\triangleleft D$. If its image in the simple quotient is full, $D=(H\cap D)(D\cap Z)$. To deduce containment directly, the proof of Theorem 29.5 gives the stronger assertion that any normal subgroup of $D$ outside its action kernel equals $D$. Thus $D\subseteq H$ in this case. Otherwise $[H,D]\subseteq H\cap D\subseteq Z$, so the permutations induced by $H$ centralize $D$ on $G/B$.

The stabilizer $B_D$ fixes only the base point of $D/B_D$. Indeed a second fixed coset $dB_D$ would give $d^{-1}B_Dd\subseteq B_D$, forcing $d\in B_D$ by Bruhat decomposition and Lemma 29.3D. A permutation commuting with the transitive action of $D$ must send the base point to a $B_D$-fixed point, hence fixes it and then every point. Consequently $H\subseteq Z$. This proves both assertions.
