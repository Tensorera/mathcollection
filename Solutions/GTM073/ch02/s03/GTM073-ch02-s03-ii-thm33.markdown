# Theorem 3.3.

**Label:** Theorem 3.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss03-the-krull-schmidt-theorem.tex#L23-L49)

Regard the trivial group as the empty direct product. Suppose $G$ has no finite decomposition into indecomposable subgroups. Set $G_0=G$. Whenever $G_i$ is a direct factor of $G$ with no such decomposition, it is nontrivial and decomposable. Write $G_i=G_{i+1}\times J_i$ with both factors nontrivial, choosing $G_{i+1}$ to have no finite indecomposable decomposition. At least one factor has this property, since two finite decompositions would combine to give one for $G_i$.

We verify the induction in the sketch. For $n=1$ the equality $G=G_1\times J_0$ is the construction. If $G=G_n\times J_{n-1}\times\cdots\times J_0$, substitute $G_n=G_{n+1}\times J_n$. The two new factors commute with the previous complementary factors, their intersection is trivial, and uniqueness of coordinates first in $G$ and then in $G_n$ gives uniqueness in the refined product. Hence $G=G_{n+1}\times J_n\times\cdots\times J_0$. In particular every factor is normal in $G$.

The groups $G_i$ form a strictly descending chain because $J_i\ne1$. The complementary products $B_n=J_{n-1}\cdots J_0$ are normal direct factors, and $B_{n+1}=J_n\times B_n$ strictly contains $B_n$ because $J_n\ne1$. Thus both chain conditions fail, contradicting either one of the stated hypotheses.
