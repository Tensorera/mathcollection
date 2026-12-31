# 25.1.7. Lemma.

**Label:** 25.1.7. Lemma.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back01-s25-on-algebraic-integers.tex#L94)

**Status:** Solved

The fields have characteristic zero, so every finite algebraic extension here is separable. In a tower of simple extensions from $K$ to $L$, each embedding into $\mathbf C$ extends in exactly the degree of the next step many ways, by the distinct roots of the transported minimal polynomial. Multiplication of the step degrees gives exactly $d=[L:K]$ embeddings fixing $K$.

For $\alpha\in L$ put $E=K(\alpha)$. Its distinct conjugates are the roots of its minimal polynomial, which is the characteristic polynomial of multiplication by $\alpha$ on $E$. Their sum is $\operatorname{tr}_{E/K}(\alpha)$. On $L$ the multiplication matrix consists of $[L:E]$ copies of the matrix on $E$. Each embedding of $E$ likewise occurs as a restriction exactly $[L:E]$ times. Therefore $\operatorname{tr}_{L/K}(\alpha)=\sum_j\sigma_j(\alpha)$.

For a basis $\omega_i$ put $S_{ij}=\sigma_j(\omega_i)$. The trace identity gives $(\operatorname{tr}_{L/K}(\omega_i\omega_j))=SS^T$. Taking determinants yields the square of $\det S$, which is (2).
