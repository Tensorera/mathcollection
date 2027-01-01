# Lemma 21.17. — Truncating the number of equivalence classes

**Label:** Lemma 21.17.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L185)

**Status:** Solved

For each $1\le n\le m$, retain all classes of size $n$ if at most $m$ exist, and otherwise choose exactly $m$ such classes. Let $B$ be the union of all retained classes, with its induced equivalence relation. It is nonempty and $m$-basic.

Suppose $X\subseteq B$ has fewer than $m$ elements and $a\notin B$ is in an omitted class $D$ of size $n$. There are $m$ retained classes of size $n$, so some retained class $E$ of that size is disjoint from $X$. Choose a bijection $D\to E$, use it on $D$ and its inverse on $E$, and fix all other points. This permutation exchanges two whole classes and preserves the equivalence relation. It fixes $X$ and takes $a$ into $B$. Proposition 21.12 gives the desired bounded-variable elementarity.
