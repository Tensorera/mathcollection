# GTM010 · §6, Fact 2

- **Statement:** [ch06-s01-wh-l-is-a-well-defined-abelian-group.tex](../../../../ConvertedLatex%28EN%29/GTM010/chapters/ch06-s01-wh-l-is-a-well-defined-abelian-group.tex)
- **Status:** Solved

$i$ is a homotopy equivalence, so by (6.2) $i_\ast :Wh(M)\to Wh(L)$ is an isomorphism, and it suffices to show that

```math
i_*[K,M]=i_*[L,M]+[K,L].\tag{1}
```

Let $L'$ be a second copy of $L$ and $X=L\cup_ML'$, where the two copies of $M$ are identified, and $Y=K\cup_ML'$. By the second definition of $i_\ast$, $i_\ast [L,M]=[X,L']$ and $i_\ast [K,M]=[Y,L']$. Let $k:L\to X$ be the inclusion of the first copy, and $k':L\to X$ the identification of $L$ with $L'$. Then $Y=X\cup_kK$, i.e. $K$ is attached to $X$ along $L$ by $k$.

$k\simeq k'$: $k$ and $k'$ agree on $M$, and there is a cellular strong deformation retraction $D:L\to M$, so $k\simeq kD=k'D\simeq k'$.

By (5.5) the mapping cylinders of $k$ and $k'$ are related by a formal deformation which is the identity on both ends $L$ and $X$. Attaching $K$ at the end $L$ (by (5.3')) gives $M_k\cup_LK\rightsquigarrow M_{k'}\cup_LK$ rel $X$. As the two definitions of the induced map in the text are equivalent (by (5.9)), $M_k\cup_LK\rightsquigarrow X\cup_kK$ rel $X$, and the same for $k'$. So

```math
Y=X\cup_kK\rightsquigarrow X\cup_{k'}K\quad\text{rel }X,\text{ in particular rel }L'.
```

($\rightsquigarrow$ denotes a formal deformation.) $X\cup_{k'}K$ is the union of $X$ and a copy of $K$, attached along $L'$. By the definition of the addition in $Wh(L')$

```math
[Y,L']=[X\cup_{L'}K,L']=[X,L']+[K,L'].
```

With $L'=L$ this is (1). $\blacksquare$
