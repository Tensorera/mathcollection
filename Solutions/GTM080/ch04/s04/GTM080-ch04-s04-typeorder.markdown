# Height and Type

**Label:** Height and Type — partial order

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s05-height-and-type.tex#L14-L18)

For any representatives $h,k$ of types $t,u$, the definition $t\le u$ is equivalent to the two conditions

```math
\{i:h_i=\infty\}\subseteq\{i:k_i=\infty\},\qquad \{i:h_i>k_i\}\text{ is finite}.
```

Indeed comparable representatives imply these conditions for every choice of representatives because only finitely many finite coordinates may change. Conversely, under these conditions reduce the finitely many offending entries of $h$ to the corresponding entries of $k$. Those entries are finite, so this gives an equivalent height below $k$.

The criterion is reflexive. For transitivity the infinite-coordinate inclusions compose and the exceptional set for $h_i>l_i$ is contained in the union of those for $h_i>k_i$ and $k_i>l_i$. If both $t\le u$ and $u\le t$, the infinite-coordinate sets agree and all disagreements belong to a finite union of exceptional sets. Thus $h\sim k$, yielding antisymmetry. The all-zero and all-infinite heights represent respectively the least and greatest types, which are unique by antisymmetry.
