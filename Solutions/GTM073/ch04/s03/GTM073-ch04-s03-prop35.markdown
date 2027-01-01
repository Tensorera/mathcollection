# Proposition 3.5.

**Label:** Proposition 3.5.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch04-ss03-projective-and-injective-modules.tex#L83-L89)

Write $P=\bigoplus_i P_i$ with injections $\iota_i$ and projections $\pi_i$. Suppose $P$ is projective. For an epimorphism $g:A\to B$ and a map $u:P_j\to B$, lift $u\pi_j$ to $H:P\to A$. Then $gH\iota_j=u\pi_j\iota_j=u$, proving projectivity of $P_j$.

Conversely suppose each $P_i$ is projective. Given $f:P\to B$ and an epimorphism $g:A\to B$, choose $h_i:P_i\to A$ with $gh_i=f\iota_i$. The coproduct property gives a linear map $h:P\to A$ with $h\iota_i=h_i$. Thus $gh\iota_i=f\iota_i$ for every $i$. Every element of $P$ is a finite sum of elements from the injected summands, so $gh=f$. This is precisely the lifting property.
