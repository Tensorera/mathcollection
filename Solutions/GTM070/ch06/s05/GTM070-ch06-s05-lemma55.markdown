# Lemma 5.5.

**Label:** Lemma 5.5.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L255-L267) · [Reader prompt](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L733-L735)

Let $F=\varphi-\psi$ for the two natural augmentation-preserving chain endomorphisms of $C(X\times Y)$. Put $D_{-1}=0$. Suppose natural $D_j$ have been defined for $j<n$ with $F_j=\partial D_j+D_{j-1}\partial$. Define $R_n=F_n-D_{n-1}\partial$. For $n>0$, $\partial R_n=F_{n-1}\partial-\partial D_{n-1}\partial=0$ by induction. For $n=0$ augmentation kills $R_0$ because both maps preserve it.

On the model $(I^n,I^n)$ take the paired cube $u=(\iota_n,\iota_n)$. Its normalized image is $\mu_nu$. The chain $R_n\mu_nu$ is a cycle in the contractible space $I^n\times I^n$, of augmentation zero in degree zero. Choose $b_n$ with $\partial b_n=R_n\mu_nu$. For any paired cube $(S,T)$ define $\bar D_n(S,T)=(S\times T)_\#b_n$ and extend linearly on $Q_n(X\times Y)$. Functoriality makes this natural, and naturality of $R_n,\mu_n$ gives $\partial\bar D_n=R_n\mu_n$.

Set $D_n=\bar D_n\nu_n$ using the natural degreewise section. Then $\partial D_n=R_n$ because $\mu_n\nu_n=1$. This completes the induction and proves $\varphi-\psi=\partial D+D\partial$ naturally. The augmentation assumption from line 263 is essential already in degree zero.
