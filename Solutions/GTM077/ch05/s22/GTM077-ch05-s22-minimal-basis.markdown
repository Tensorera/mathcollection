# §22 The Integers of a Field as an Abelian Group: Basis and Discriminant of the Field

**Label:** §22, minimal basis criterion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch05-s22-the-integers-of-a-field-as-an-abelian-group-basis-and-discriminant-of-the-field.tex#L68)

Choose an integral basis $\omega_1,\ldots,\omega_n$ and write $\alpha_j=\sum_i m_{ij}\omega_i$. The matrix $M=(m_{ij})$ has integral entries. Since the $\alpha_j$ form a fundamental system, they are linearly independent over $\mathbb Q$, so $\det M$ is a nonzero integer.

Applying each embedding to these equations shows that the embedding matrix of the $\alpha_j$ is the embedding matrix of the $\omega_i$ multiplied by $M$. Taking determinants and squaring gives $\Delta^2(\alpha_1,\ldots,\alpha_n)=d(\det M)^2$. Therefore its absolute value is at least $|d|$, with equality precisely when $\det M=\pm1$.

In that case the adjugate formula gives an integral inverse, so the $\alpha_j$ generate the entire ring of integers over $\mathbb Z$. Conversely, if they are an integral basis, expressing the $\omega_i$ in that basis gives an integral inverse, forcing $\det M=\pm1$.
