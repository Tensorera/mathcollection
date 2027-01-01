# Chapter 15 · Proposition 15.9.

**Label:** Proposition 15.9.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L518-L522)

**Status:** Solved

Since $F$ is closed and $x_0\notin F$, choose $f_1,\ldots,f_n\in M$ and $\varepsilon>0$ such that the neighborhood $\{x:|f_i(x-x_0)|<\varepsilon\text{ for every }i\}$ misses $F$. Define $A:E\to\mathbb C^n$ by $Ax=(f_1(x),\ldots,f_n(x))$. Then $Ax_0\notin A(F)$, since a vector of $F$ with the same image would satisfy every neighborhood inequality.

Extend a basis of $A(F)$ first by $Ax_0$ and then to a basis of $\mathbb C^n$. Define a linear functional $g$ taking value one on $Ax_0$ and zero on the other basis vectors. Writing $g(z)=\sum_i a_iz_i$, we get $f=g\circ A=\sum_i a_if_i\in M$. It vanishes on $F$ and satisfies $f(x_0)=1$, proving the assertion.
