# Chapter 1, Primer on Set Theory, Exercise D.

**Label:** D.

[Source, line 30](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s07-ex02-exercises-for-the-primer-on-set-theory.tex#L30)

**Status:** Solved

Let $X$ be a partially ordered set in which every chain has an upper bound. Suppose there is no maximal element.

**(i)** For each chain $C$, some upper bound $b$ exists and some $z>b$ exists by the supposition. Thus the strict upper bounds of $C$ form a nonempty set. Choice selects one $u(C)$ for each chain, including the empty chain.

**(ii)** Let $\mathcal C$ consist of the well-ordered chains $C$ with $x=u(C_x)$ for every $x\in C$, where $C_x=\{y\in C:y<x\}$. The empty chain qualifies.

**(iii)** Appending $u(C)$ at the top of $C$ leaves every old predecessor set unchanged and gives the new element predecessor set $C$. The enlarged chain is well ordered and satisfies the rule, so $C^+\in\mathcal C$.

**(iv)** For $C,D\in\mathcal C$ let $I$ be the union of their common initial segments, including the empty segment. It is itself a common initial segment because each constituent is downward closed in both chains. If $I$ is proper in both, let $x$ and $y$ be the respective least omitted elements. Then $C_x=I=D_y$, so $x=u(I)=y$. Consequently $I\cup\{x\}$ is a larger common initial segment, contrary to the definition of $I$. Thus one chain is an initial segment of the other, and a proper such segment is the predecessor set of the least omitted element. This proves precisely the stated alternatives.

**(v)** The union $W=\bigcup\mathcal C$ is a chain by (iv), and each member is an initial segment of $W$. For any nonempty $S\subseteq W$, choose $x\in S$ and $C\in\mathcal C$ containing $x$. The least element of $S\cap C$ is least in $S$ since all elements outside $C$ are above $C$. Thus $W$ is well ordered. For $x\in C$ we have $W_x=C_x$, so $x=u(W_x)$. Hence $W\in\mathcal C$.

**(vi)** By (iii), $W^+\in\mathcal C$, whence $u(W)\in W^+\subseteq W$. This contradicts $u(W)$ being strictly greater than every element of $W$. Therefore $X$ has a maximal element.
