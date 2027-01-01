# 21.1.5. Theorem (Kolchin–Mal'cev). (i)

**Label:** 21.1.5. Theorem (Kolchin–Mal'cev). (i)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s21-ss01-almost-triangularizability.tex#L68)

**Status:** Solved

Use nondecreasing upper bounds $t(1)=1$ and $t(n)=((n!)!\,t(n-1)^n)!$. An abelian group needs no reduction. Otherwise a maximal abelian normal subgroup of a nilpotent group is self-centralizing, hence noncentral. Lemma 21.1.3 gives a reducible normal $H$ of index at most $(n!)!$. By Clifford's theorem its space is a direct sum of at most $n$ simple modules of smaller degrees. The product of their representation maps is injective, since a matrix fixing each summand pointwise fixes the entire space.

In each image take an abelian normal subgroup of index at most $t(n-1)$. The intersection $A$ of the inverse images is abelian by injectivity and has index in $H$ at most $t(n-1)^n$. The kernel of $G$ acting on the cosets of $A$ is abelian normal of index at most $[G:A]!\le t(n)$. The factorial estimate printed at line 70 drops the power $n$ of the preceding bound. The displayed recursion retains that power and suffices.
