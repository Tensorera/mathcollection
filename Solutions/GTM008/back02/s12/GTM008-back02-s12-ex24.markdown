# 24.

[Problem List, Section 12](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s12-problem-list-section-12.tex#L10) · [Theorem 12.4](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch12-the-independence-of-the-ac.tex#L191)

**Status:** Solved

The proposed property is Dedekind finiteness. Every ordinarily finite set has it by the finite pigeonhole principle in ZF. Conversely, if $A$ has distinct elements $a_n$ for $n<\omega$, shift $a_n$ to $a_{n+1}$ and fix all other elements. This is a bijection onto $A\setminus\{a_0\}$. If instead a bijection $f:A\to B\subsetneq A$ is given, choose $a\in A\setminus B$. The iterates $f^n(a)$ are distinct, since cancelling equal initial iterates in a repetition would put $a$ in the range. Thus failure of Dedekind finiteness is equivalent in ZF to having a countably infinite subset.

Under AC every infinite set can be well-ordered and its first $\omega$ elements give such a subset. Without a choice principle the converse can fail. The model of Theorem 12.4 has an infinite set $S$ with no countably infinite subset, hence a Dedekind-finite infinite set.

The words ‘only if’ should not be read as an equivalence with full AC. The exact required assertion is that every infinite set has a countably infinite subset. Even countable choice suffices. For an infinite $A$, choose an injective $n$-tuple from $A$ for each positive integer $n$. Their ranges have infinite union, explicitly enumerable by the countably many tuple positions. Taking first occurrences gives a countably infinite subset.
