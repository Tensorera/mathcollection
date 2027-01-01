# Chapter 8 · C.

**Label:** C.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L23-L49)

**Status:** Solved

Write $m=\mu^*$. For $m(Z)=0$, monotonicity gives $m(A\cap Z)=0$ and $m(A\setminus Z)\le m(A)$. This is the required inequality, and the reverse always follows from subadditivity. Complementation interchanges the two terms. Split $A$ first by $E_1$ and then each piece by $E_2$. The resulting identity is $m(A)=\sum_{i,j=1}^2m(A_{ij})$. For any union of the four cells, group the terms belonging to it and those outside it. Subadditivity bounds the measures of the two groups by the corresponding sums, which proves measurability of the union. Thus the class is an algebra containing $X$ and the empty set.

Successive splitting gives finite additivity. For disjoint measurable $E_i$ and $E=\bigcup_iE_i$, splitting off the first $n$ gives $m(A)\ge m(A\setminus E)+\sum_{i\le n}m(A\cap E_i)$. Letting $n$ increase and using subadditivity on $A\cap E$ proves measurability of $E$. Taking $A=E$ proves countable additivity by the reverse covering inequality. Disjointizing arbitrary sequences by finite differences proves closure under all countable unions.
