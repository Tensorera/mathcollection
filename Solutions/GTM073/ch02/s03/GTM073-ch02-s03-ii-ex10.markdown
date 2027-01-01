# 10.

**Label:** 10.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex03-exercises.tex#L71)

A finite abelian group satisfies both chain conditions. By Theorem 3.3 it is a finite direct product of indecomposable groups, all abelian. We identify the possible nontrivial factors without assuming the classification to be proved.

By the primary decomposition in §2 Exercise 7, an indecomposable finite abelian group $A$ must be a $p$-group for a single prime. Choose $x$ of maximal order. We show by induction on the order of a finite abelian $p$-group that it is a direct sum of cyclic groups with $\langle x\rangle$ a summand. For the trivial quotient by $\langle x\rangle$ this is immediate. Otherwise apply induction to $A/\langle x\rangle$ and lift its cyclic generators to elements of the same orders by §2 Exercise 3. The lifts and $x$ generate $A$. Projecting a relation to the quotient forces every coefficient of a lift to be divisible by its order, so all those terms vanish separately. This proves directness. Indecomposability now forces $A=\langle x\rangle$.

Conversely a cyclic group of order $p^a$ has a unique subgroup of order $p$, which is contained in every nontrivial subgroup. It cannot be a product of two nontrivial direct factors. Thus precisely the cyclic prime-power groups occur as indecomposable factors. This proves Theorem 2.2 for finite abelian groups. Theorem 3.8 identifies any two decompositions into these factors up to permutation and isomorphism. Their orders, including multiplicities, therefore agree, proving Theorem 2.6(iii).
