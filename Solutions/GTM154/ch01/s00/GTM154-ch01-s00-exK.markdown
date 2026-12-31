# GTM154 · Chapter 1 · K.

- **Statement:** [ch01-s03-ex01-problems.tex · K.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch01-s03-ex01-problems.tex)
- **Status:** Solved

Let $L$ be all lower bounds of $A$. Each $a\in A$ bounds $L$ above, so $\sup L$ lies below every $a$ and dominates all lower bounds. Thus it is $\inf A$, including for empty $A$ under unrestricted completeness. Reversing order gives the converse. If only nonempty upper-bounded sets have suprema, take $A$ nonempty and lower bounded. Then $L$ is nonempty and bounded above by any member of $A$, so the same proof works. Order reversal gives the other bounded version. In a lattice this also yields the bounded completeness criterion in either direction.

More precisely, the chapter's definition tests only nonempty sets bounded on **both** sides. In a lattice it suffices that each such set have a supremum. Fix a lower bound $b$ of such an $A$ and take the supremum only of $L_b=\{\ell\in L:b\le\ell\}$. This set contains $b$ and is bounded above by each $a\in A$. Its supremum is a lower bound of $A$ and dominates every $\ell\in L$ since $\ell\vee b\in L_b$. Reverse the order for the dual statement.

For an arbitrary poset the two-sided test for suprema alone need not suffice. Put incomparable $a,b$ below both incomparable $c,d$ and add a greatest point $e$. Each upper cone is a finite lattice, so every nonempty set with a lower bound has a supremum (all its upper bounds belong to that cone). Yet $\{c,d\}$ is bounded and its lower bounds $a,b$ have no greatest member. Reversal gives the dual counterexample.
