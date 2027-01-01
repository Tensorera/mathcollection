# Chapter IV, §1 — antidual of a Sobolev space

**Label:** Chapter IV, §1 — antidual of a Sobolev space

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L69) · [Global patching](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s01-sobolev-spaces.tex#L83)

Write $w=(1+|\xi|^2)^{1/2}$ and use the pairing linear in the first argument. A distribution $v\in H^{-s}$ gives an antilinear functional on $H^s$ by $u\mapsto(v,u)$. In Fourier variables Cauchy–Schwarz bounds this by a fixed normalization constant times $\|w^{-s}\hat v\|_2\|w^s\hat u\|_2$. With the Fourier convention of line 51 the Parseval factor for the original integral is $(2\pi)^n$. The pairing for general negative-order distributions is defined by extension, since a pointwise physical-space product need not exist.

Conversely every continuous antilinear functional on $H^s$ corresponds under $u\mapsto w^s\hat u$ to pairing with some $b\in L^2$ by Riesz representation. Taking $\hat v=(2\pi)^{-n}w^sb$ gives $v\in H^{-s}$ and the required functional. This argument applies componentwise.

Globally let $R$ localize sections using a finite partition and let $P$ reconstruct by inverse charts with cutoffs equal to one on the partition supports, so $PR=I$. Both maps are bounded at each order by the localized coordinate estimates. A functional $\ell$ on $W^s$ gives $\ell P$ on the finite direct sum of Euclidean spaces. Represent its components by negative-order distributions as above. Transposing $R$ patches these into a global $W^{-s}$ section, since the adjoint coordinate maps have only smooth compactly supported matrix, metric and density factors. The patched section represents $\ell PR=\ell$. Uniqueness follows by testing smooth sections locally. This proves the continuous antidual identification.
