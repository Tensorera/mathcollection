# Lemma 21.16. — Truncating individual equivalence classes

**Label:** Lemma 21.16.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L167)

**Status:** Solved

For each equivalence class $D$ of $\mathfrak A$, retain all of it if $|D|\le m$, and otherwise choose exactly $m$ elements of it. Let $B$ be the union of the retained subsets and give it the induced relation. Every class in $B$ has size at most $m$, and the induced relation remains an equivalence relation.

Let $X\subseteq B$ have size less than $m$ and take $a\in A\setminus B$. Its class has exactly $m$ retained elements, so some retained $b$ in that class lies outside $X$. Transposing $a$ and $b$ and fixing all other elements preserves every equivalence class, hence is an automorphism of $\mathfrak A$. It fixes $X$ and sends $a$ into $B$. Apply 21.12 to obtain $\mathfrak B\preccurlyeq_m\mathfrak A$.
