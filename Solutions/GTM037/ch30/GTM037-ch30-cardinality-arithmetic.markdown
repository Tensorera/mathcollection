# Cardinality quantifiers — Finite sets of summands

**Label:** Cardinality Quantifiers — characterization of arithmetic

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/part11-s01-cardinality-quantifiers.tex#L18)

**Status:** Solved

In standard arithmetic the possible first summands of $a$ form $\{0,\ldots,a\}$, so the extra axiom holds. In any model of Robinson arithmetic, the map $g(n)=s^n0$ is injective by the successor axioms. Suppose $a$ is outside its range. Repeated predecessor choice gives $a_0=a$ and $s(a_{n+1})=a_n$ for all $n$, since encountering zero would make $a$ a numeral. The addition recursion yields $a_n+g(n)=a$, but these predecessors alone need not be distinct.

In fact the displayed characterization is false for the stated weak axioms. Take $\omega\cup\{e\}$ with $s(e)=e$. Define $x+e=e$ for $x=e$ and, for each natural $x$, choose instead a distinct fixed point $e_x$ if available. In the one-fixed-point example this is impossible and the summands of $e$ would be infinite. The following uniform argument resolves the issue without relying on that example. For each natural $k$, $g(k)+a_n$ is a predecessor chain ending at $g(k)+a$. These chains need not meet $a$, so commutativity cannot be assumed.

A countermodel is obtained by adjoining a fixed point $e_j$ for every $j\in\omega$, with $s(e_j)=e_j$. Identify the whole countable domain with an index set admitting an injection $h:A\times\omega\to\omega$. Define $x+n=s^n(x)$ and $x+e_j=e_{h(x,j)}$. For multiplication, $x\cdot0=0$ and $x\cdot(n+1)=x\cdot n+x$. To define $x\cdot e_j$ one needs a fixed point of $y\mapsto y+x$ for every $x$. For natural $x$ any $e_k$ works. For $x=e_i$ arrange $h(e_i,i)=i$ and use $e_i$. This requires reserving those indices, so instead choose distinct even indices $k_i=2i$, prescribe $h(e_{k_i},i)=k_i$, and inject all remaining pairs into the odd indices. Then put $x\cdot e_j=e_0$ for natural $x$ and $e_{k_i}$ for $x=e_i$. Both multiplication axioms hold. A natural target has only finitely many possible first summands. A target $e_j$ has at most the first summand $e_j$ from finite second arguments and one more from the injection $h$. Thus every target has finitely many first summands and the displayed theory has a nonstandard model.

Adding commutativity of addition repairs the characterization. Then $g(n)+a_n=a$ for every $n$, contradicting finiteness of the possible first summands. Surjectivity of $g$ follows, and the arithmetic recursions identify both operations by induction.
