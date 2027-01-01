# Proposition 12.6 — Substitution identities

**Label:** Proposition 12.6

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L162)

**Status:** Solved

Write $S_{ij}=s_j^i$. Thus $S_{ii}$ is the identity and $S_{ij}x=c_i(d_{ij}x)$ for $i\ne j$. Juxtaposition of elements denotes meet. We use the fixed-factor rule $c_i(uv)=u c_i v$ when $c_i u=u$, which follows from (C3), and diagonal transitivity $d_{ij}d_{jk}\le d_{ik}$ from (C6) and symmetry, with coincident cases immediate.

**(i)** For $i\ne j$, additivity and normality of $c_i$ give preservation of joins and zero. Proposition 12.4(x) gives preservation of one and (xii) gives preservation of complement. Meets follow by De Morgan's law. The identity case is immediate.

**(ii)** For $i\ne k$ and $j\ne i$, $S_{ij}d_{ik}=c_i(d_{ji}d_{ik})=d_{jk}$ by (C6). The case $j=i$ is the identity.

**(iii)** If $i$ is different from both indices of $d_{kl}$, that diagonal is $c_i$-fixed. Pull it outside $c_i$ and use $c_i d_{ij}=1$. This also shows generally that $S_{ij}$ fixes every $c_i$-fixed element.

**(iv)** This is 12.4(xiii) when the indices differ, and otherwise follows from $d_{ii}=1$.

**(v)** For $k\notin\{i,j\}$, the diagonal $d_{ij}$ is $c_k$-fixed and $d_{ij}d_{ki}=d_{ij}d_{kj}$ by transitivity in both directions. Therefore $d_{ij}S_{ki}x=c_k(d_{ij}d_{ki}x)=c_k(d_{ij}d_{kj}x)=d_{ij}S_{kj}x$.

**(vi)** The general fixed-element observation in (iii) applies to $c_i x$.

**(vii)** If $k\notin\{i,j\}$, commute $c_i,c_k$ and pull the $c_k$-fixed diagonal through $c_k$. This gives $S_{ij}c_kx=c_kS_{ij}x$.

**(viii)** If $i\ne k$, then $S_{ik}x$ is $c_i$-fixed. Apply (vi) or the observation in (iii).

**(ix)** We claim $S_{ij}S_{ki}x=S_{ij}S_{kj}x$. For distinct $i,j,k$, insert $d_{ij}$ inside the defining $c_i$ and apply (v). When $i=j$ the identity is literal. When $k=i$ use (viii) or idempotence of $S_{ij}$. When $k=j\ne i$, use (iv) to obtain $c_i(d_{ij}S_{ji}x)=c_i(d_{ij}x)$.

**(x)** For the stated chain of inequalities, $j\ne k$, $k\ne i$, $i\ne l$, the nonidentity case gives

$$S_{kl}S_{ij}x=c_kc_i(d_{kl}d_{ij}x)=c_ic_k(d_{ij}d_{kl}x)=S_{ij}S_{kl}x.$$

Here $d_{kl}$ is $c_i$-fixed and $d_{ij}$ is $c_k$-fixed. If either substitution is the identity the result is immediate.

**(xi)** Apply (x) with the same target $j$ for both substitutions when $i,k,j$ are distinct. Otherwise the two maps coincide or one is the identity.

**(xii)** By (ix), $S_{ij}S_{ki}c_ix=S_{ij}S_{kj}c_ix$. By (xi) interchange the substitutions and then apply (vi), giving $S_{kj}c_ix$.

**(xiii)** Apply (xii) to $c_i c_l x$ to reduce the first side to $S_{kj}c_i c_l x$. Commuting the cylindrifications and applying (xii) with intermediate coordinate $l$ gives the same expression from the second side.
