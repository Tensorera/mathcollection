# Chapter 9 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L17-L35) · [Lemma 9.1.](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L318-L324)

**Status:** Solved

(i) First let $\nu(Y)<\infty$. The class of product-measurable $G$ for which $x\mapsto\nu(G_x)$ is measurable contains rectangles since their section measures are $\chi_E(x)\nu(F)$. It contains the full space and is closed under complements by subtraction from $\nu(Y)$ and under countable disjoint unions by addition. The pi-lambda theorem gives every product-measurable set. For sigma-finite $\nu$, take $Y_n\uparrow Y$ of finite measure and apply the finite case to $\nu(\cdot\cap Y_n)$. The section measures increase to the desired ones.

Finite nonnegative simple functions now have measurable section integrals by linearity, and increasing simple approximation and monotone convergence give the assertion for every nonnegative measurable function. By B the sections themselves are measurable. For complex $f$, the domain of integrable sections is $\{x:\int|f(x,y)|\,d\nu(y)<\infty\}$, hence measurable. On it the four nonnegative parts of the real and imaginary components have finite measurable section integrals, whose signed combination is the required function. Exchanging variables gives the other assertion under the corresponding sigma-finiteness assumption.

(ii) The empty set has value zero. For disjoint $G_j$ the sections are disjoint, so $\nu((\bigcup_jG_j)_x)=\sum_j\nu((G_j)_x)$. Integrate and use monotone convergence to get countable additivity. The rectangle formula follows by integrating $\chi_E\nu(F)$ with $0\cdot\infty=0$. Equation (6) is the definition for indicators, follows by addition for nonnegative simple functions, and follows for general nonnegative functions by increasing approximation and monotone convergence in both integrals.
