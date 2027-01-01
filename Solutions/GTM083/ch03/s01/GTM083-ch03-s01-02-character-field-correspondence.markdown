# 3.2

**Label:** 3.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-s01-ex01-exercises.tex#L12) · [Embedded exercises (1) and (2)](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-dirichlet-characters.tex#L154)

## Solution

Use a common cyclotomic field $E$ with group $G$, taking the modulus to be a common multiple of all conductors. Write $H_i=\bigcap_{\chi\in X_i}\ker\chi$, so $K_i=E^{H_i}$. Finite abelian duality gives $X_i=H_i^\perp$: characters separate points of finite abelian groups by projection onto cyclic factors, and applying this to the quotient of the dual group by $X_i$ proves the double-annihilator identity.

**(a)** Inclusion $X_1\subseteq X_2$ is equivalent by taking annihilators to $H_2\subseteq H_1$, hence by Galois correspondence to $K_1\subseteq K_2$.

**(b)** An element kills the generated character group precisely when it kills both generating groups. Its annihilator is therefore $H_1\cap H_2$, the group fixing both fields, hence fixing their compositum. The corresponding field is $K_1K_2$.
