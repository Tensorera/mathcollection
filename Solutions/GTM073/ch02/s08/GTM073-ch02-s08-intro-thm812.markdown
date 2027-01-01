# Theorem 8.12.

**Label:** Theorem 8.12.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L169-L175)

**(i)** Regard an $n$-tuple as a function on $I_n=\{1,\ldots,n\}$. Appending the last coordinate identifies $A^{n+1}$ with $A^n\times A$. Induction starting at $n=1$ gives $|A|^n$ for finite $A$. For infinite $A$, Theorem 8.11 gives $|A|\cdot|A|=|A|$, so induction gives $|A^n|=|A|$.

**(ii)** Tuples of different lengths have different domains, so the powers are disjoint. For infinite $A$, choose bijections $f_n:A^n\to A$ using (i). Mapping $u\in A^n$ to $(n,f_n(u))$ has inverse $(n,a)\mapsto f_n^{-1}(a)$ and proves the formula.

For empty $A$ both sides vanish. For finite nonempty $A$, fix $a\in A$. The constant tuple of length $n$ with value $a$ embeds the positive integers into the union. Conversely enumerate each finite $A^n$ using lexicographic order from a fixed ordering of $A$. Sending a tuple to its length and positive position embeds the union into $(\mathbf N^*)^2$. Theorems 8.6 and 8.11 now give cardinal $\aleph_0=\aleph_0|A|$.
