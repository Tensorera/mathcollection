# §5 The General Group Concept and Calculation with Elements of a Group

**Label:** Theorem 18

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch02-s05-the-general-group-concept-and-calculation-with-elements-of-a-group.tex#L194-L208)

Use $A^0=E$ and $A^{-j}=(A^{-1})^j$ for $j>0$. The identity $A^{j+1}=A^jA$ holds for all integers $j$. For negative $j$ this follows by cancelling the final $A^{-1}A$. Equivalently $A^{j-1}=A^jA^{-1}$.

Fix $m$. The equality $A^mA^n=A^{m+n}$ holds at $n=0$. Multiplication on the right by $A$ proves the next case, and multiplication by $A^{-1}$ proves the preceding case. Thus it holds for every integer $n$. Interchanging $m,n$ gives $A^nA^m=A^{m+n}$.

The product formula implies $(A^m)^{-1}=A^{-m}$. For $n\ge0$, induction using the product formula gives $(A^m)^n=A^{mn}$. For $n=-j<0$, the same formula gives $(A^m)^{-j}=(A^{-m})^j=A^{-mj}$. Exchanging $m,n$ proves the remaining equality. The argument uses no commutativity of the ambient group.
