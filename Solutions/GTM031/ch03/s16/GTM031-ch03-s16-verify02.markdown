# Chapter III, §16, verification of the matrix homomorphism

**Label:** Chapter III, §16, verification of the matrix homomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex05-exercises.tex#L382)

**Status:** Solved

Let $D=\operatorname{diag}(\delta_i)$ and $\mathfrak M=\{B:DB=CD\text{ for some }C\}$. If $DB=CD$ and $DB'=C'D$, then $D(B-B')=(C-C')D$ and $DBB'=CC'D$. Also $DI=ID$. These identities prove that $\mathfrak M$ is a unital subring.

For $B=(b_{ij})$ let $T_B$ be determined by $f_iT_B=\sum_j b_{ij}f_j$. The divisibilities $\delta_j\mid\delta_i b_{ij}$ ensure that this is well defined on the cyclic summands. Addition is preserved on the generators. For multiplication,

```math
 f_iT_BT_{B'}=\sum_{j,k}b_{ij}b'_{jk}f_k=f_iT_{BB'}.
```

Thus $B\mapsto T_B$ is a ring homomorphism in the book's composition order. Every module endomorphism supplies such coefficients by expanding the images of its generators, so the map is onto. Its kernel consists of the matrices with $\delta_j\mid b_{ij}$ for all $i,j$, since the cyclic sum is direct. Equivalently the kernel consists of matrices $HD$.
