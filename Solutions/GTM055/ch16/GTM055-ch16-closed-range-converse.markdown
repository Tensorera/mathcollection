# Chapter 16 · Converse of Problem J

**Label:** It is tempting at this point to conclude that the converse of Problem J also holds

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L101)

**Status:** Solved

Suppose $\mathcal R(T^*)$ is norm closed. Put $Y=\overline{T(E)}$ and let $A:E\to Y$ be $T$ with codomain restricted. Density makes $A^*$ injective, and Hahn–Banach extension from $Y$ gives $\mathcal R(A^*)=\mathcal R(T^*)$. Thus $A^*$ is a Banach space isomorphism onto its image. Unless $Y=0$, which is immediate, there is $c>0$ with $\|A^*g\|\ge c\|g\|$.

We claim $cB_Y\subset\overline{A(B_E)}$. Otherwise strict separation of a point $y$ in the left side from the closed convex set on the right gives $\operatorname{Re}g(y)>\sup_{x\in B_E}\operatorname{Re}g(Ax)=\|A^*g\|$, contradicting $|g(y)|\le c\|g\|$.

Starting with $r_0=y$, choose $x_n$ with $\|x_n\|\le\|r_n\|/c$ and $\|r_{n+1}\|=\|r_n-Ax_n\|\le\|r_n\|/2$, using the inclusion after scaling and taking zero for a zero residual. The series $\sum x_n$ converges in $E$ and its image telescopes to $y$. Thus $T(E)=Y$ is closed. Problem J now gives weak-star closedness of $\mathcal R(T^*)$.
