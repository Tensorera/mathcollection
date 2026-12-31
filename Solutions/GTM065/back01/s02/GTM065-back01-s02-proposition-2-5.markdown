# Appendix, Proposition 2.5 — constant central curvature implies polystability

**Label:** Appendix, Proposition 2.5 — constant central curvature implies polystability

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/back01-s02-stable-bundles-and-connections.tex#L71)

For a holomorphic subbundle $F$ of rank $k$, the first diagonal block of (2.6) gives $\Theta(D_F)-\beta\wedge\beta^*=-i\mu I_F\Omega$. Taking the trace and integrating with factor $i/(2\pi)$ gives $\deg F+c(\beta)=k\mu$, where $c(\beta)=-(i/2\pi)\int_X\operatorname{tr}(\beta\wedge\beta^*)$. In orthonormal frames and a coordinate $z$, writing $\beta=B\,d\bar z$ gives $-i\operatorname{tr}(\beta\wedge\beta^*)=i\operatorname{tr}(BB^*)dz\wedge d\bar z\ge0$. Thus $c(\beta)\ge0$, with equality exactly when $\beta=0$.

It follows that $\mu(F)\le\mu(E)$, so $E$ is semistable. Equality forces both off-diagonal connection blocks to vanish. Consequently $E=F\oplus F^\perp$ is a holomorphic orthogonal splitting preserved by $D$, and both induced connections have the same central constant. If $E$ is not stable, apply this argument to an equal-slope proper subbundle and repeat on the two summands. Rank decreases at each step, so the process terminates in stable summands of slope $\mu(E)$. This is polystability.
