# 10.

**Label:** 10.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ex02-exercises.tex#L79-L91)

Write $A^B$ for the set of functions $B\to A$ and use sets $A,B,C$ representing $\alpha,\beta,\gamma$ respectively.

**(a)** Bijections $u:A\to A'$ and $v:B\to B'$ transport $f$ to $ufv^{-1}$. The inverse transport sends $h$ to $u^{-1}hv$. Thus the cardinal is independent of both choices.

**(b)** For disjoint copies of $B,C$, restriction to the summands bijects $A^{B\sqcup C}$ with $A^B\times A^C$, with inverse given by gluing. Taking coordinate functions bijects $(A\times B)^C$ with $A^C\times B^C$, with inverse $(f,g)\mapsto(c\mapsto(f(c),g(c)))$. Finally $h:B\times C\to A$ corresponds bijectively to $c\mapsto(b\mapsto h(b,c))$, since evaluation recovers $h$. Taking cardinalities gives all three identities.

**(c)** If $u:A\to B$ is injective, then $f\mapsto uf$ is injective on $A^C$ by pointwise cancellation.

**(d)** Choose a positive finite $k$ with $\alpha\le2^k$. By (b), (c) and Theorem 8.11, $2^\gamma\le\alpha^\gamma\le(2^k)^\gamma=2^{k\gamma}=2^\gamma$. The same argument applies to $\beta$, so both powers equal $2^\gamma$.

**(e)** Listing the values on $I_n$ identifies a function with its ordered $n$-tuple of values, proving the product formula. For positive $n$ and infinite $\alpha$, Theorem 8.11 and induction give $\alpha^n=\alpha$. The final assertion at line 89 needs $n>0$. For $n=0$, the unique empty function gives $\alpha^0=1$, including for infinite $\alpha$. This agrees with the empty product.

**(f)** Map each subset $S$ to its characteristic function $A\to\{0,1\}$. The inverse takes a function to the inverse image of 1. Hence $|P(A)|=2^{|A|}$.
