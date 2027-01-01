# Lemma 14.24 — Fiber sizes and finite witnesses

**Label:** Lemma 14.24 (iii) and finite-model verification

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L645) · [Finite-model check](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L710)

**Status:** Solved

For an ordered index $y$, let $I_y$ be its predecessor set and $O_y$ the output fiber recorded by the distinguished binary relation. Conditions (3)(a),(b) and the translation identity (7) give a nonempty fiber model $B_y$ of the original representing sentence. The bijection in (3)(c) identifies $I_y$ with the fiber's input predicate. The bijection in (3)(d) identifies the fiber's output predicate with $O_y$. When $|I_y|=k$ is finite, spectral correctness therefore gives $|O_y|=f(k)$, proving (iii). The injection with one omitted point in (1) and the order condition (2) give (i) and (ii).

If the global input has finite size $x$, the ordered index set has $x+1$ points. Its greatest point has exactly $x$ predecessors. By (iii) and the final bijection (4), the global output has size $f(x)$, even if the ambient structure is infinite.

For existence choose finite models $B_y$ of the original sentence with input sizes $y$ for $0\le y\le x$, taking disjoint tagged copies if needed. Use their union together with the finite index set $\{0,\ldots,x\}$ as the domain. Let the input be $\{0,\ldots,x-1\}$, the index ordering the ordinary strict order, and the global output the last fiber's output. The input embeds in the index set by identity with just $x$ omitted. Tag each fiber's relations by its index and record its domain by $D$. For each $y$, choose a bijection from its $y$ predecessors to the input predicate of $B_y$. Use identity maps between its output and the recorded output fiber, and between the final output fiber and global output. All these graphs are relations on the finite union. Condition (7) verifies the translated sentence in every fiber. The constructed maps and order verify the other clauses, including $x=0$. Hence the new sentence satisfies both spectral requirements.
