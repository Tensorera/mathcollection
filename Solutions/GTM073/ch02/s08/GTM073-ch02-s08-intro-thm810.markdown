# Theorem 8.10.

**Label:** Theorem 8.10.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L145-L157)

Let $|A|=\alpha$ and $E=\{0,1\}$. A denumerable subset $D=\{d_n:n\in\mathbf N\}$ exists by Theorem 8.8. The assignment $(d_n,i)\mapsto d_{2n+i}$ is bijective by unique division by 2. Thus there is a bijection $X\times E\to X$ for at least one infinite $X\subseteq A$.

Order these bijections by graph inclusion. For a nonempty chain the union is a function and injective because any two graph entries occur together in one member. Its domain is $U\times E$ for the union $U$ of the underlying sets, and every $u\in U$ has a preimage in a member containing it. Thus the union is a bijection onto $U$ and an upper bound. The empty chain has the exhibited bound. Zorn's Lemma supplies a maximal $g:C\times E\to C$.

If $A\setminus C$ were infinite, a denumerable subset of it would admit the same doubling bijection as $D$. Combining that bijection with $g$ on disjoint domains and ranges strictly extends $g$, a contradiction. Hence $A\setminus C$ is finite. Lemma 8.9 yields $|C|=|A|$, and $g$ gives $\alpha+\alpha=\alpha$.

Inclusion of the first summand and an injection representing $\beta\le\alpha$ on the second give $\alpha\le\alpha+\beta\le\alpha+\alpha=\alpha$. Theorem 8.6 finishes the proof.
