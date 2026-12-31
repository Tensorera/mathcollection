# §5. Verification of η, (d)

**Label:** §5. Verification of η, (d)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L75-L100) · [Lemma 5.5](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch06-s05-proof-of-the-eilenberg-zilber-theorem.tex#L255-L267)

**Source defect.** The signature $HK$ in the displayed definition prevents the literal claim. On the product of two identity interval cubes the printed $\zeta\eta$ acts by minus one, but on its boundary the degree-one formula gives a chain with the same boundary-face class as the original boundary. More explicitly each of the four edges has one constant projection, so $\zeta\eta$ fixes that edge in normalized chains. Thus $\zeta\eta$ fails to commute with the differential. A map differing from the identity by $\partial D+D\partial$ necessarily commutes with the differential, precluding the stated homotopy.

With the corrected signature $KH$, the map $\eta$ is a natural augmentation-preserving chain map by the face calculation in (b), because restriction to faces commutes with postcomposition. Thus $F=\zeta\eta$ and $1$ are natural augmentation-preserving endomorphisms of $C(X\times Y)$. Lemma 5.5 gives the desired natural homotopy. Explicitly, after constructing $D$ below degree $r$, the residual map $F_r-1-D_{r-1}\partial$ lands in cycles, and in degree zero has augmentation zero. On the universal cube $(\iota_r,\iota_r)$ this cycle bounds in the contractible space $I^r\times I^r$. Choose a filling, push it along $S\times T$ for every generator $(S,T)$, and precompose with the natural degreewise section of Lemma 5.2. The resulting $D_r$ fills the residual map. Induction gives $F-1=\partial D+D\partial$ for the corrected formula.
