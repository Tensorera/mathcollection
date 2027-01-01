# Proposition 9.40.

**Label:** Proposition 9.40.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L638) · [Proposition statement](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L629)

**Status:** Solved

The second line of the displayed characteristic-function definition repeats $x\in Y$. It must read $x\notin Y$ for value zero. The exponent in the product notation is the set $X$.

Send $Y\subseteq X$ to the function $\chi_Y:X\to2$ with value one precisely on $Y$. The inverse sends $f$ to $\{x:f(x)=1\}$, so the map is bijective. For every $x$, membership tests give $\chi_{Y\cup Z}(x)=\chi_Y(x)+\chi_Z(x)$, $\chi_{Y\cap Z}(x)=\chi_Y(x)\chi_Z(x)$ and $\chi_{X\setminus Y}(x)=-\chi_Y(x)$, with the two-element Boolean operations. The empty set and $X$ give the constant zero and one functions. Since the product operations are coordinatewise, the map is an isomorphism. For empty $X$ both algebras are singletons.
