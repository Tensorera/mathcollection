# Theorem 1.2.

**Label:** Theorem 1.2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-free-abelian-groups.tex#L64-L70)

For every subgroup $G$ of $F$, the set $2G$ contains zero and is closed under subtraction since $2a-2b=2(a-b)$. An isomorphism $F\to\bigoplus_X\mathbf Z$ carries $2F$ onto $\bigoplus_X2\mathbf Z$, by applying it to doubles in both directions. Reducing coordinates modulo two therefore gives $F/2F\cong\bigoplus_X\mathbf Z_2$.

If $|X|=n$ is finite, this quotient has $2^n$ elements. Any $r$ distinct elements of another basis $Y$ have $2^r$ distinct subset sums modulo $2F$, by their coordinates in that basis. Thus $r\le n$, which forces $Y$ finite. Interchanging the bases gives equality of their sizes.

If $X$ is infinite, $|X|\le |F|$. Each member of $F$ can be encoded by a finite sequence of pairs from $X\times\mathbf Z$, so $|F|\le\sum_{r<\omega}(|X|\aleph_0)^r=|X|$ by infinite cardinal arithmetic. No finite basis can coexist with $X$ by the preceding argument. Consequently every other basis $Y$ is infinite and $|Y|=|F|=|X|$. The empty basis case follows because only the trivial group admits it.
