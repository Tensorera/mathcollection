# 6.4.4 Generating Homeomorphisms for Transformations of Canonical Curves

**Label:** 6.4.4 — Verification of the diagonal entries and matrix reduction

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch06-s04-ss04-generating-homeomorphisms-for-transformations-of-canonical-curves.tex#L11-L37)

Let $A=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$ and $B=\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$. Right multiplication by their integer powers adds an integral multiple of one column to the other. The bottom row of a unimodular matrix has relatively prime entries because any common divisor divides its determinant. The Euclidean algorithm using these operations therefore reduces that row to $(0,\pm1)$.

**Source defect.** For the resulting matrix $\left(\begin{smallmatrix}i&j\\0&k\end{smallmatrix}\right)$, line 37 says $i,j=\pm1$. The determinant is $ik$, so the correct conclusion is $i,k=\pm1$. The entry $j$ can be arbitrary.

Direct multiplication gives $AB^{-1}=\left(\begin{smallmatrix}0&1\\-1&1\end{smallmatrix}\right)$ and $(AB^{-1})^3=-I$. Together with the reflection $R=\operatorname{diag}(-1,1)$ this permits either diagonal sign to be corrected. The remaining matrix is $\left(\begin{smallmatrix}1&j'\\0&1\end{smallmatrix}\right)=A^{j'}$, removed by $A^{-j'}$. Reversing the operations proves the generation assertion.
