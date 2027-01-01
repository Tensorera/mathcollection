# Theorem 8.11.

**Label:** Theorem 8.11.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L161-L165)

Choose a denumerable subset $D$ of $A$ by Theorem 8.8 and index it by positive integers. The map $(m,n)\mapsto2^{m-1}(2n-1)$ bijects pairs of positive integers with positive integers by unique extraction of the largest power of 2 dividing an integer. Transporting this bijection gives $D^2\to D$.

Order bijections $X^2\to X$ for infinite $X\subseteq A$ by graph inclusion. A nonempty chain has a union whose domain is $U^2$, where $U$ is the union of the underlying sets, since any two coordinates occur in a common member. Comparable graphs agree wherever both are defined. Any two entries occur together in a member, giving injectivity, and each point of $U$ has a preimage in a member containing it. Thus the union is an upper bound. The exhibited bijection handles the empty chain. Zorn's Lemma gives a maximal $g:B^2\to B$.

If $|A\setminus B|>|B|$, choose $C\subseteq A\setminus B$ equipollent to $B$. The four rectangles with factors chosen from $B,C$ are pairwise disjoint because $B\cap C=\varnothing$. Each is equipollent to $B^2$ by coordinate bijections and hence to $B$ by $g$. By Theorem 8.10 the union of the three rectangles other than $B^2$ has cardinal $|B|=|C|$. Choose a bijection from that union onto $C$ and combine it with $g$. This is a strict extension onto $B\cup C$, contradicting maximality.

The sketch at line 165 needs this extension argument. An arbitrary bijection on the enlarged square need not extend $g$. Also, disjointness applies to the four rectangles, with no general claim that a rectangle is disjoint from its factors.

Thus $|A\setminus B|\le|B|$, whence $|A|=|B|$ by Theorem 8.10. Therefore $\alpha^2=\alpha$. For $0<\beta\le\alpha$, fixing one element in the second factor and using an injection into $A$ give $\alpha\le\alpha\beta\le\alpha^2$. Theorem 8.6 proves equality. The stated special cases follow from $\aleph_0\le\alpha$ for infinite $\alpha$ and $0<\beta\le\aleph_0$ for positive finite $\beta$.
