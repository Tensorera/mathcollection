# Proposition 12.21. — Generated ideals

**Label:** Proposition 12.21.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L326)

**Status:** Solved

Let $J$ consist of all elements below a finite string of cylindrifications applied to a finite join of elements of $X$. Every ideal containing $X$ contains all such bounds and their subelements, so $J$ lies in the generated ideal.

The empty join gives $0\in J$ and a singleton join with an empty string gives $X\subseteq J$. Downward closure is immediate. If $y\le C u$ where $C$ is a finite string and $u$ a finite join from $X$, then $c_i y\le c_i C u$, establishing closure under cylindrification.

If $y\le C u$ and $z\le D v$, monotonicity and extensivity give $C u\le CD(u+v)$ and $D v\le CD(u+v)$, using commutation of the cylindrifications. Therefore $y+z\le CD(u+v)$. The concatenated string is finite and $u+v$ is a finite join from $X$. This proves join closure, so $J$ itself is an ideal containing $X$ and the two inclusions give equality.
