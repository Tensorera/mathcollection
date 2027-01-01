# §13.3. Iwasawa's Theorem

**Label:** Section 13.3, compatibility of the action on X

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s03-iwasawa-s-theorem.tex#L63)

## Solution

Write $X_n=\operatorname{Gal}(L_n/K_n)$ and let $r_{m,n}$ denote the transition map for $m\ge n$. The Hilbert $p$-class field $L_n$ is stable under every automorphism of $K_n/K$, by its maximality. Also $L_nK_m\subseteq L_m$, since base change preserves the unramified abelian $p$-extension property. Thus the transition maps are restrictions.

Let $x=(x_n)_n\in X$ and $\gamma\in\Gamma$. Choose compatible lifts of $\gamma$ by taking a single automorphism of the algebraic closure extending its action on $K_\infty$. Write $\widetilde\gamma_n$ for the resulting restriction to $L_n$. Then

$$r_{m,n}(\widetilde\gamma_m x_m\widetilde\gamma_m^{-1})=\widetilde\gamma_n r_{m,n}(x_m)\widetilde\gamma_n^{-1}=\widetilde\gamma_n x_n\widetilde\gamma_n^{-1}.$$

Changing a lift multiplies it by an element of the abelian group $X_n$, so the action is independent of the chosen lift. This proves $x^\gamma\in X$. Linearity gives the corresponding compatibility for the finite group rings, and passage to the inverse limit defines the continuous action of $\Lambda=\varprojlim\mathbb Z_p[\Gamma_n]$. Under the chosen identification with the power series ring, $1+T$ acts by $\gamma_0$.
