# III§3 Lemma 3.10, idempotent orthogonal Latin squares

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch03-s03-orthogonal-latin-squares.tex#L149-L157)

**Label:** III§3 Lemma 3.10, idempotent orthogonal Latin squares

**Status:** Solved

Let $K$ be the field with $q\ge4$ elements and choose distinct $e_1,e_2\in K\setminus\{0,1\}$. For each $i$ define $a\square_i b=e_i a+(1-e_i)b$. For fixed $a$, this is an affine bijection of $b$ because $1-e_i\ne0$. For fixed $b$, it is an affine bijection of $a$ because $e_i\ne0$. Thus every element occurs exactly once in each row and column of each table. The diagonal entry is $a\square_i a=a$, giving idempotence.

Superimposing the two squares sends $(a,b)$ to the pair of entries by the linear transformation with matrix

```math
\begin{pmatrix}e_1&1-e_1\\e_2&1-e_2\end{pmatrix}.
```

Its determinant is $e_1-e_2\ne0$, so the transformation is bijective. Every ordered pair of symbols occurs exactly once, proving orthogonality over fields of all characteristics. Since $5,7,8$ are prime powers at least four, the construction applies to each of the indicated sizes.
