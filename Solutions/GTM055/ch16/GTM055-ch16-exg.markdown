# Chapter 16 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L45-L61)

**Status:** Solved

Use the book's closed subspace convention for $M$. Write $\alpha(\hat f)=\hat f\circ\pi$ and $\beta(\psi)=\psi|_{M^a}$.

(i) We have $(\alpha^*\beta\psi)(\hat f)=\psi(\hat f\circ\pi)=\delta\psi(\hat f)$. Pullback $\alpha$ is an onto isometry onto $M^a$ by the quotient norm formula, so $\alpha^*$ is an onto isometry. Restriction $\beta$ has kernel $M^{aa}$ and is onto by Hahn–Banach, which provides a lift of each functional with unchanged norm. Since restriction is contractive, the infimum of the norms of its lifts equals the functional's norm. Thus $\delta$ induces an onto isometry on $E^{**}/M^{aa}$.

(ii) Since $\pi^*\hat f=\hat f\circ\pi$, we have $\delta=\pi^{**}$. Also $(i^{**}\varphi)(f)=\varphi(f|_M)=\gamma(\varphi)(f)$. Restriction $i^*$ maps the closed unit ball onto that of $M^*$ by Hahn–Banach, making $i^{**}$ isometric. Its image annihilates $M^a$. Conversely $\psi\in M^{aa}$ defines $\varphi(g)=\psi(f)$ for any extension $f$ of $g\in M^*$. Differences of extensions lie in $M^a$, so this is well-defined and linear. Norm-preserving extensions give boundedness and $i^{**}\varphi=\psi$. Thus the first arrow is injective, the second surjective and the middle image and kernel both equal $M^{aa}$.
