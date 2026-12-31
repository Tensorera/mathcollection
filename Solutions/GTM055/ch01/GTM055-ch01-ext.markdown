# Chapter 1 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L188-L190)

**Status:** Solved

**(i)** Let $|X|=c$ be infinite. By Zorn's lemma there is a maximal family of pairwise disjoint countably infinite subsets of $X$, since the empty family qualifies and unions bound chains. The remainder is finite, since any infinite set contains a countably infinite subset by well-ordering. The family is nonempty, so absorb the remainder into one member. Choosing enumerations of the resulting blocks gives $c=\aleph_0 b$ for the number $b$ of blocks. Since diagonal enumeration gives $\aleph_0^2=\aleph_0$, associativity yields $\aleph_0 c=c$. For a finite sum with infinite maximum $m$ and $k$ summands, $m\le\sum c_i\le km\le\aleph_0m=m$.

**(ii)** Start with a countably infinite $B\subseteq X$ and a bijection $B\to B^2$. Order extensions that are bijections $A\to A^2$ for $B\subseteq A\subseteq X$ by extension. A nonempty chain has a union of the same kind, since any two elements of the union domain occur together in a chain member, so their ordered pair has a preimage. The initial bijection bounds the empty chain. Zorn gives a maximal $f:A\to A^2$. Put $a=|A|$, so $a$ is infinite and $a^2=a$.

If $a<c$, part (i) applied to $X=A\sqcup(X\setminus A)$ gives $|X\setminus A|=c$. Choose $D$ there of size $a$. The new pairs in $(A\cup D)^2\setminus A^2$ form the disjoint union of $A\times D$, $D\times A$ and $D^2$, of total size $3a^2=a$. Map $D$ bijectively to these pairs to extend $f$, a contradiction. Thus $a=c$ and $c^2=c$.

For two **nonzero** cardinals with infinite maximum $m$, their product lies between $m$ and $m^2=m$. Induction gives the finite product assertion for nonzero factors. Line 190 omits this qualification. A zero factor gives product zero, for example $0\cdot\aleph_0=0$, disproving the unrestricted conclusions.
