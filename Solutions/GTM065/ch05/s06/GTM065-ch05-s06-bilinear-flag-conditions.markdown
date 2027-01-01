# Equations (6.8)–(6.9) — bilinear conditions on Hodge flags

**Label:** Equations (6.8)–(6.9) — bilinear conditions on Hodge flags

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s06-the-hodge-riemann-bilinear-relations-on-a-kahler-manifold.tex#L408)

For a genuine Hodge flag write $E_j=P^{r-j,j}$ and $F^s=\bigoplus_{j\le s}E_j$. Theorem 6.3 gives $Q(E_i,E_j)=0$ unless $i+j=r$. In particular $Q(F^s,F^s)=0$ for $s\le\lfloor(r-1)/2\rfloor$. The Hermitian pairing obtained by conjugating the second argument satisfies $Q(E_i,\bar E_j)=0$ for $i\ne j$ and is nondegenerate on each diagonal block by positivity. It follows that $E_s=\{v\in F^s:Q(v,\overline{F^{s-1}})=0\}$, a complement of $F^{s-1}$ and hence a representative of $F^s/F^{s-1}$. Theorem 6.3 then gives $Q(E_s,E_s)=0$ and $i^{-r}(-1)^sQ(v,\bar v)>0$ for $0\ne v\in E_s$.

The definition at line 418 omits conjugation of $F^{s-1}$. As printed, every vector of $F^s$ is already orthogonal to $F^{s-1}$ under the bilinear form, so the proposed representative is all of $F^s$. It cannot equal the quotient when $F^{s-1}\ne0$. The corrected complement above, together with total isotropy of the truncated flag, gives the intended bilinear conditions.
