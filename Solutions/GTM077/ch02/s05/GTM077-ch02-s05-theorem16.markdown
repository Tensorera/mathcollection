# §5 The General Group Concept and Calculation with Elements of a Group

**Label:** Theorem 16

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch02-s05-the-general-group-concept-and-calculation-with-elements-of-a-group.tex#L98-L108)

Define $P(i,j)$ recursively by $P(i,i)=A_i$ and $P(i,j)=P(i,j-1)A_j$ for $j>i$. Associativity implies $P(i,t)P(t+1,j)=P(i,j)$ whenever $i\le t<j$. Indeed the case $j=t+1$ is the definition. For larger $j$, move the final $A_j$ outside by associativity and apply the result for $j-1$.

Now use induction on the number of factors. A single factor has a unique value. Every fully parenthesized product of $k>1$ factors has a final multiplication separating the ordered list at some $t$. The two shorter products have values $P(1,t)$ and $P(t+1,k)$ by induction. Their product is $P(1,k)$ by the preceding identity. This proves independence of all parentheses, in particular the stated grouping into $r+1$ consecutive blocks.

**Source note.** In the displayed product the first block ends at $A_n$ and the next begins at $A_{n_1+1}$. The assertion about consecutive blocks requires $n=n_1$. Without that identification factors may be omitted or repeated.
