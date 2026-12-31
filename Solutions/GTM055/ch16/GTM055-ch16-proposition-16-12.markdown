# Chapter 16 · Proposition 16.12.

**Label:** Proposition 16.12.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L515-L530)

**Status:** Solved

For $\varphi\in M^{**}$ define $(\gamma\varphi)(f)=\varphi(f|_M)$. Restriction is contractive, and every member of the unit ball of $M^*$ has an extension in the unit ball of $E^*$ by Hahn–Banach. Taking suprema gives $\|\gamma\varphi\|=\|\varphi\|$. The image annihilates $M^a$. Conversely if $\psi\in M^{aa}$, set $\varphi(g)=\psi(f)$ for any extension $f$ of $g\in M^*$. Differences of extensions belong to $M^a$, proving independence and linearity. Choosing norm-preserving extensions gives $|\varphi(g)|\leq\|\psi\|\|g\|$, and $\gamma\varphi=\psi$.

For the omitted second assertion, write $A:(E/M)^*\to M^a$ for the onto isometry $A\widehat f=\widehat f\circ\pi$. The stated map satisfies $\delta\psi=(\psi|_{M^a})\circ A$. Hence $\ker\delta=M^{aa}$ and $\|\delta\psi\|=\|\psi|_{M^a}\|$. Given $H\in(E/M)^{**}$, the functional $H\circ A^{-1}$ on $M^a$ has norm $\|H\|$. Extend it by Hahn–Banach to $\psi\in E^{**}$ with the same norm. Then $\delta\psi=H$, proving surjectivity. All representatives of the coset $\psi+M^{aa}$ have the same restriction to $M^a$, so their norms are at least $\|\delta\psi\|$. The norm-preserving extension just constructed attains this lower bound in the coset. Thus $\|\psi+M^{aa}\|=\|\delta\psi\|$, establishing the asserted quotient isometry.
