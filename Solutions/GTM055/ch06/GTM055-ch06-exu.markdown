# Chapter 6 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L145) · [Theorem 6.5](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L483)

**Status:** Solved

For an open $U\subseteq\mathbb C$, take continuous functions $h_n:\mathbb C\to[0,1]$ converging pointwise to $\chi_U$ by [Problem M](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L83). On the compact disk $K_n=\{|z|\le n\}$ the polynomials in $z,\bar z$ form a complex algebra containing constants, separating points by the coordinate $z$, and closed under conjugation. The complex Stone–Weierstrass theorem supplies a polynomial $p_n(z,\bar z)$ with uniform error below $1/n$ from $h_n$ on $K_n$. Each fixed $z$ belongs eventually to every $K_n$, so $p_n(z,\bar z)\to\chi_U(z)$.

Now let $\mathcal A$ be the self-conjugate complex algebra in Theorem 6.5 and put $\mathbf S=\{E\subseteq X:\chi_E\in\mathcal A\}$. Constants, products and subtraction give indicators of $X$, complements, intersections and finite unions. Pointwise limits of the indicators of finite partial unions give countable unions, making $\mathbf S$ a sigma-algebra.

For $f\in\mathcal A$, self-conjugacy gives $\bar f\in\mathcal A$, so $p_n(f,\bar f)\in\mathcal A$. Their pointwise limit is $\chi_{f^{-1}(U)}$, hence $f^{-1}(U)\in\mathbf S$. This proves measurability of all members. Conversely measurable simple complex functions are finite linear combinations of indicators in $\mathcal A$. By [Problem S(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L130), every measurable complex-valued function is a pointwise limit of such simple functions and belongs to $\mathcal A$. The measurable sets are recovered from the algebra by their indicators, so the sigma-ring is unique.
