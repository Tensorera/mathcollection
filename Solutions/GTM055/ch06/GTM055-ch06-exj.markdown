# Chapter 6 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L64)

**Status:** Solved

Every quasiring contains $\varnothing$ by subtracting a member from itself. Suppose a sigma-quasiring is closed under finite intersections. For its members $A,B$, we then have $A\setminus B=A\setminus(A\cap B)$ by allowed nested subtraction. Also $A\cup B=A\sqcup(B\setminus A)$, giving closure under finite unions. For a sequence $A_n$ put $D_1=A_1$ and $D_n=A_n\setminus\bigcup_{j<n}A_j$ thereafter. These are members, pairwise disjoint, with the same union as the original sequence. Countable disjoint-union closure therefore yields arbitrary countable unions. The converse follows from intersection closure of every sigma-ring.

For a counterexample take $X=\{1,2,3,4\}$ and all subsets of even cardinality. A nested difference and a disjoint union preserve even cardinality. In a disjoint sequence only finitely many nonempty sets can occur, so countable disjoint unions also qualify. But $\{1,2\}\cap\{2,3\}=\{2\}$ is excluded.

Any nonempty intersection of sigma-quasirings contains $\varnothing$ and inherits nested differences and countable disjoint unions from every participating family. The power set is a sigma-quasiring containing any prescribed $\mathcal C$. Intersecting all such containing families gives a sigma-quasiring containing $\mathcal C$ and contained in every other one. This proves existence and uniqueness of $\mathbf Q(\mathcal C)$.
