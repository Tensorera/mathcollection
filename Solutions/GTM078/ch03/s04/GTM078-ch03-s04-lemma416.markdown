# III§4 Lemma 4.16, remaining verification

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch03-s04-finite-state-acceptors.tex#L270-L280)

**Label:** III§4 Lemma 4.16, remaining verification

**Status:** Solved

Use the bijection $\tau(w)=w(x)$ of Lemma 4.14 to transport equivalence relations between $\mathcal F^*$ and $T(x)$. A monoid congruence $\theta$ is preserved by left multiplication by each letter, so its transport $\theta(x)$ is compatible with all unary fundamental operations. Every endomorphism of $\mathbf T(x)$ is determined by the image $u(x)$ of $x$ and sends $w(x)$ to $(wu)(x)$. Preservation under right multiplication thus makes $\theta(x)$ fully invariant.

Conversely let $\rho$ be a fully invariant congruence of $\mathbf T(x)$ and define $v\mathrel{\theta}w$ iff $v(x)\mathrel{\rho}w(x)$. Compatibility with the unary symbols gives preservation under left multiplication by every word, by iteration. Applying the endomorphism substituting $u(x)$ for $x$ gives preservation under right multiplication by every $u$. If $v\mathrel{\theta}w$ and $s\mathrel{\theta}t$, then $vs\mathrel{\theta}ws\mathrel{\theta}wt$, proving multiplicative compatibility. The identity constant requires only reflexivity. Thus $\theta$ is a monoid congruence.

These transports are inverse and preserve inclusion in both directions. The resulting order isomorphism preserves meets and joins, giving the stated lattice isomorphism.
