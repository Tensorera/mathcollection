# Chapter 4 · D.

**Label:** D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L80-L86)

**Status:** Solved

For every $a\in A$, $d(x,a)\le d(x,y)+d(y,a)$. Taking the infimum and interchanging $x,y$ gives $|d_A(x)-d_A(y)|\le d(x,y)$, hence uniform continuity. Now $d_A(x)=0$ exactly when for every $r>0$ some $a\in A$ satisfies $d(x,a)<r$. This is precisely $x\in\overline A$.

For disjoint nonempty closed $E,F$, the nonnegative summands $d_E(x),d_F(x)$ cannot both vanish, since their zero sets are $E,F$ respectively. The given quotient is therefore continuous everywhere and lies in $[0,1]$. Its value is zero exactly on $E$, and it is one exactly when $d_F(x)=0$, namely on $F$. This proves the metric version of the separation lemma.
