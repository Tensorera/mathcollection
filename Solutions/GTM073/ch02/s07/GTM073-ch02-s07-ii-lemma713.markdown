# Lemma 7.13.

**Label:** Lemma 7.13.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss07-nilpotent-and-solvable-groups.tex#L125-L137)

(i) For $g\in G$, normality of $N$ makes conjugation by $g$ an automorphism of $N$. Since $H$ is characteristic in $N$, this automorphism preserves $H$. Applying the same observation to $g^{-1}$ gives equality $gHg^{-1}=H$, so $H\triangleleft G$.

(ii) Let $P$ be a normal Sylow $p$-subgroup of $G$. For any endomorphism $f:G\to G$, the order of $f(P)$ divides $|P|$, making it a $p$-subgroup. By the second Sylow theorem it lies inside a conjugate of $P$. Normality makes every such conjugate $P$ itself. Hence $f(P)\le P$ for every endomorphism, which is full invariance.

(iii) For every endomorphism $u$ of $N$, the images of commutators are commutators, so $u(N')\le N'$. Thus $N'$ is fully invariant, hence characteristic in $N$ and normal in $G$ by (i). Minimal normality gives $N'=1$ or $N'=N$. The latter would make the derived series of the nontrivial group $N$ constant, contradicting its solvability as a subgroup of $G$. Hence $N$ is abelian.

Choose any prime $p$ dividing $|N|$ and a Sylow $p$-subgroup $P$ of $N$. It is normal in the abelian group $N$, hence fully invariant there by (ii). Part (i) then makes it normal in $G$, and its nontriviality forces $P=N$ by minimality. Thus $N$ is an abelian $p$-group.

The definition immediately preceding the lemma requires the standard qualification that a minimal normal subgroup contains no proper nontrivial subgroup normal in $G$. The identity subgroup is always normal.
