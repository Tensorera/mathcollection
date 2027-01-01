# 5.

**Label:** 5.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex01-exercises.tex#L41)

Choose a basis $B_i$ of each summand. The union of their coordinate embeddings generates the direct sum because every tuple has finite support and each coordinate is a finite linear combination. Projecting a finite relation onto each coordinate proves independence. This union is therefore a basis.

For the direct-product caveat, take $P=\prod_{j\ge1}\mathbf Z$ and let $T_j$ consist of sequences zero before coordinate $j$. Every homomorphism $h:P\to\mathbf Z$ vanishes on some $T_j$. Otherwise choose $x_j\in T_j$ with $h(x_j)>0$. Set $d_1=1$ and recursively choose $d_{j+1}$ a positive multiple of $d_j$ exceeding $2S_j$, where $S_j=\sum_{i\le j}d_i h(x_i)$. The coordinatewise sum $x=\sum_i d_ix_i$ exists because each coordinate receives finitely many terms. The tail after $j$ belongs to $d_{j+1}P$, giving $h(x)\equiv S_j\pmod{d_{j+1}}$. Every integer in this residue class has absolute value at least $S_j$, which tends to infinity. This is impossible.

Thus every such homomorphism depends on finitely many initial coordinates, so there are only countably many. The uncountable group $P$ cannot be finitely generated. If it had an infinite basis, arbitrary assignments of zeros and ones on a countably infinite subset of that basis, extended by zero elsewhere, would give uncountably many homomorphisms to $\mathbf Z$. Hence $P$ is not free abelian.
