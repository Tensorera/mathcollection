# Chapter 12 · X.

**Label:** X.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L324)

**Status:** Solved

For $x\in\overline{L_1}$ and $y\in\overline{L_2}$ choose $x_n\in L_1$, $y_n\in L_2$ tending to them. With $C=\|\varphi\|$ we have

$$\|\varphi(x_n,y_n)-\varphi(x_m,y_m)\|\leq C(\|x_n-x_m\|\|y_n\|+\|x_m\|\|y_n-y_m\|).$$

Both sequences are bounded and Cauchy, so completeness of $F$ gives a limit. The same estimate comparing two choices at index $n$ proves independence of choices. Define $\widetilde\varphi(x,y)$ by this limit. Constant approximants give extension, and taking limits of the bilinear identities using linear combinations of approximants gives bilinearity. Passing to the limit in the bound gives $\|\widetilde\varphi(x,y)\|\leq C\|x\|\|y\|$. Every bounded extension is continuous by W and has these same limits, proving uniqueness.
