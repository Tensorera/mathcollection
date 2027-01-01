# 7.

**Label:** 7.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex05-exercises.tex#L41)

The group orders are $6=2\cdot3$, $24=2^3\cdot3$ and $120=2^3\cdot3\cdot5$. Thus the Sylow 3-subgroups in all three groups have order three, while the Sylow 2-subgroups have respective orders two, eight and eight.

**Sylow 3-subgroups.** In each $S_n$ for $n=3,4,5$, every element of order three is a single three-cycle, because there is no room for two disjoint three-cycles. For each three-element subset $\{a,b,c\}$ there is exactly one subgroup $\{e,(abc),(acb)\}$. Different supports give different subgroups. This gives respectively $1,4,10$ Sylow 3-subgroups.

**Sylow 2-subgroups of $S_3$.** These are $\langle(12)\rangle$, $\langle(13)\rangle$ and $\langle(23)\rangle$, since every involution here is a transposition.

**Sylow 2-subgroups of $S_4$.** For each partition of the four letters into two unordered pairs $\{a,b\},\{c,d\}$, take the subgroup preserving the partition as a set. It is

$$P_{ab|cd}=\langle(a\ b),(c\ d),(a\ c)(b\ d)\rangle.$$

There are four independent choices of permutations within the pairs and two choices of whether to exchange the pairs, so the order is eight. These subgroups are distinct because their transpositions are exactly the two within-pair transpositions. The three partitions are $12|34$, $13|24$, $14|23$. Conjugation permutes these three subgroups by relabeling letters, and every Sylow 2-subgroup is conjugate to the first. Hence this list is complete. Each group is dihedral of order eight, since it contains the four-cycle $(a\ c\ b\ d)$ and the involution $(a\ b)$ which conjugates that cycle to its inverse.

**Sylow 2-subgroups of $S_5$.** Choose a fixed letter $u$ in five ways and a partition of the four remaining letters into two pairs in three ways. Use the subgroup $P_{ab|cd}$ above on those four letters, fixing $u$. Its order is eight, so it is Sylow. Its only common fixed letter is $u$, because the within-pair transpositions move every other letter. The three choices of partition for a given $u$ give distinct subgroups by the transposition criterion. All these subgroups are conjugate by relabeling, and Sylow conjugacy shows they exhaust the possibilities. There are exactly $5\cdot3=15$, each dihedral of order eight.
