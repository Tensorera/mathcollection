# Chapter V §13 — Exercise 1. Stabilization indices

**Label:** 1.

[Source, line 98](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch05-ex08-exercises.tex#L98) · [Chain hypotheses and Fitting's lemma, lines 51–73](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch05-ex08-exercises.tex#L51-L73)

**Status:** Solved

Put $I_j=G\eta^j$ and $K_j=\ker\eta^j$, allowing $I_0=G$ and $K_0=1$. Equality at one step of the image chain persists by applying $\eta$. Equality at one step of the kernel chain persists by taking inverse images under $\eta$. The assumed chain conditions ensure stabilization for a normal $M$-endomorphism, since the images and kernels are invariant $M$-subgroups.

Let $r$ and $s$ be the first image and kernel stabilization indices. We first prove $s\le r$. If $x\in K_{r+1}$, then $x\eta^r\in I_r=I_{r+s}$. Choose $y$ such that $x\eta^r=y\eta^{r+s}$. Applying $\eta$ gives $y\in K_{r+s+1}=K_{r+s}$, since $r+s\ge s$. Thus $x\eta^r=1$, proving $K_{r+1}=K_r$.

For the reverse inequality take any $x\in G$. Since $I_r=I_{r+1}$, choose $y$ with $x\eta^r=y\eta^{r+1}$. Then $x(y\eta)^{-1}\in K_r$. We already know $s\le r$, so $K_r=K_s$. Applying $\eta^s$ gives $x\eta^s=y\eta^{s+1}$. Hence $I_s\subseteq I_{s+1}$, and the opposite inclusion always holds. Thus $I_s=I_{s+1}$, proving $r\le s$ and therefore $r=s$.

The proof of equality only uses the existence of both stabilization indices. If the phrase “normal endomorphism” in the exercise is read without operator compatibility, the chain conditions on invariant $M$-subgroups alone need not supply those indices. The surrounding Fitting lemma explicitly assumes a normal $M$-endomorphism.
