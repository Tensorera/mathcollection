# Chapter 18 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L152)

**Status:** Solved

For a subalgebra $B\subset\mathbb C^n$, put $i\sim j$ when every element has equal coordinates at $i,j$. Let $Z$ be the indices at which all elements vanish. This is either empty or one equivalence class. For each nonzero class choose a representative $i_r$. There exists $b\in B$ whose values $b_{i_r}$ are nonzero and pairwise distinct. Indeed each forbidden equality or zero condition is a proper linear hyperplane in $B$ by construction. A finite union of proper hyperplanes over $\mathbb C$ cannot cover $B$, since the product of the corresponding nonzero linear forms is a nonzero polynomial and cannot vanish identically. If there are no nonzero classes then $B=0$.

For each $r$, polynomial interpolation at zero and the distinct values $b_{i_s}$ gives a polynomial $p_r$ satisfying $p_r(0)=0$ and $p_r(b_{i_s})=\delta_{rs}$. Its zero constant term ensures $p_r(b)\in B$ without a unit assumption. It is exactly the indicator of the $r$th nonzero class. Their linear span consists of all vectors constant on each class and zero on $Z$. This is therefore $B$, and every space of this form is a subalgebra closed under conjugation.

Now map $A\subset C(X)$ to $\mathbb C^n$ by evaluation at the specified distinct points. The image is a subalgebra. Strong separation makes every class a singleton and leaves no zero class. The classification gives the full image $\mathbb C^n$, proving arbitrary simultaneous interpolation.
