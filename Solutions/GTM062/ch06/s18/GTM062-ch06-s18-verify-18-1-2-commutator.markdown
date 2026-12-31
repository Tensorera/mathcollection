# 18.1.2. Theorem. (i) Finite generation of [A,B].

**Label:** 18.1.2. Theorem. (i) Finite generation of [A,B].

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s18-ss01-local-nilpotence.tex#L17)

**Status:** Solved

Let $A\le K$ and $B\le L$ be the finitely generated groups constructed from the left and right factors of the chosen generators. Take finite generating sets $X,Y$ of $A,B$ and let $C=\{[x,y]:x\in X,y\in Y\}$. Normality gives $C\subseteq[K,L]\le K\cap L$.

The finitely generated subgroup $\langle A,C\rangle$ of $K$ is polycyclic. Its subgroup $D=\langle C^A\rangle$ is therefore polycyclic and finitely generated. As $C\subseteq L$ and $L$ is normal, $D\le L$. It follows that $E=\langle D,B\rangle$ is a finitely generated subgroup of $L$, hence polycyclic.

By the commutator generation formula of Lemma 3.2.9, $[A,B]=\langle C^{AB}\rangle$. Each $(c^a)^b$ belongs to $E$, so $[A,B]\le E$. Thus $[A,B]$ is polycyclic and finitely generated. It lies in $K\cap L$, making $A[A,B]$ and $B[A,B]$ finitely generated subgroups of $K$ and $L$ respectively. Both are polycyclic. Their normal product is $\langle A,B\rangle$ and is polycyclic, as is any subgroup of it. This completes the local assertion.
