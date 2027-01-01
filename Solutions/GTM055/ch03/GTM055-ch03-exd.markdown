# Chapter 3 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L30-L42) · [Problem 1W](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L209)

**Status:** Solved

**(i)** If $\beta$ is a nonzero limit ordinal, the open initial segments $[0,\gamma)$ for $\gamma<\beta$ cover $W(\beta)$ and no finite subfamily does, since a finite union is the largest of its members. If $\beta=\alpha+1$, consider an open cover of $[0,\alpha]$. By transfinite induction each $[0,\xi]$ for $\xi\le\alpha$ has a finite subcover. The case $0$ needs one set. At a successor add a set covering the new endpoint. At a nonzero limit $\xi$, a member containing $\xi$ covers $(\eta,\xi]$ for some $\eta<\xi$, and induction covers $[0,\eta]$ finitely. This gives compactness at $\alpha$.

For $W=[0,\Omega)$, compactness fails by the limit case. Given a countable open cover $U_1,U_2,\ldots$, let $k(\alpha)$ be the least index such that the first $k(\alpha)$ sets cover $[0,\alpha]$. This exists by compactness and is increasing. If unbounded, choose $\alpha_n$ with $k(\alpha_n)\ge n$. Their supremum $\delta$ is countable by Problem 1W, making $k(\delta)\ge n$ for every $n$, impossible. A bound for $k$ therefore gives a finite subcover of all $W$.

**(ii)** A second-countable space has a countable subcover of every open cover, by choosing a covering member for each basic open set contained in some covering member. Thus $W$ cannot be second countable. Its continuous image $Z=\Phi(W)$ is countably compact by pulling back countable covers, and is second countable as a subspace of $Y$. Hence $Z$ is compact.

Call $y\in Z$ persistent if every neighborhood has uncountable inverse image. If no such point existed, finitely many neighborhoods with countable inverse images would cover compact $Z$, making $W$ countable. Suppose two such points $y_1,y_2$ existed. Take decreasing countable neighborhood bases $U_n,V_n$ at them. Each inverse image is unbounded in $W$, since every bounded subset is countable. Choose $\xi_1<\eta_1<\xi_2<\eta_2<\cdots$ with $\Phi(\xi_n)\in U_n$ and $\Phi(\eta_n)\in V_n$. The two ordinal sequences converge in the order topology to their common countable supremum $\delta$. Continuity and Hausdorff uniqueness give $y_1=\Phi(\delta)=y_2$.

Let $y_0$ be the unique persistent point. Each other point is in a basic open set with countable inverse image. Countably many such sets suffice, so $\Phi^{-1}(Z\setminus\{y_0\})$ is countable and bounded by some countable ordinal. Taking its successor as $\alpha$ gives $\Phi(\xi)=y_0$ for all $\xi\ge\alpha$. The initial segment is countable, so $Z$ is countable. Any two constant tails intersect, proving uniqueness of the eventual value. The beginning of a constant tail need not be unique.
