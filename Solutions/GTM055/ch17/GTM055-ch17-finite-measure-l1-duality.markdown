# Chapter 17 · Finite-measure duality at p = 1

**Label:** A brief examination of the argument employed in Theorem 17.5

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L587)

**Status:** Solved

Let $\mu(X)<\infty$ and $\varphi\in L_1^*$ have norm $C$. Define $\nu(A)=\varphi(\chi_A)$. Countable additivity follows from convergence of partial disjoint unions in $L_1$, and $|\nu(A)|\le C\mu(A)$ gives absolute continuity and finite variation. Radon–Nikodym gives $g\in L_1$ representing $\nu$. Linearity and uniform approximation extend the integral identity to every bounded measurable $h$.

For $A=\{|g|>C+\varepsilon\}$ test with $h=\chi_A\overline g/|g|$, assigning zero where $g=0$. Then $(C+\varepsilon)\mu(A)\le\int_A|g|\,d\mu\le C\mu(A)$, so $A$ is null. Taking $\varepsilon=1/n$ gives $\|g\|_\infty\le C$. The identity extends to $L_1$ by truncation, and the integral bound gives $C\le\|g\|_\infty$. Applying the same norm equality to differences proves uniqueness of the representing class.
