# Chapter VI, §2, (2.6*) Homotopy

**Label:** Chapter VI, §2, (2.6*) Homotopy

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s02-homology-with-local-coefficients.tex#L277) · [Coboundary convention](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s02-homology-with-local-coefficients.tex#L205)

**Status:** Solved

It suffices to compare the end restrictions of a cochain on the prism with coefficients in $p^*G$. For a singular $(q-1)$-simplex $u$ evaluate the cochain on the signed prism subdivision of $I\times u$, transporting all values to the fibre at the original leading vertex. The pullback system on the parameter prism is trivial, so all those transports are unambiguous. Denote the resulting degree-minus-one operator by $P$.

For the unsigned alternating coface differential $d$, the standard prism boundary calculation gives $dP+Pd=i_1^\#-i_0^\#$. Interior faces cancel and the transports on exterior faces are exactly those in the local differential. With the chapter's convention $\delta_q=(-1)^qd_q$, take $K_q=(-1)^{q-1}P_q$ on degree $q$. Then $\delta K+K\delta=i_1^\#-i_0^\#$. The construction preserves cochains vanishing on $I\times A$, so it is valid relatively.

Pull back along the given prism morphism in $\mathcal L^*$ and apply the identity. The two end pullbacks are cochain homotopic, hence induce equal maps in cohomology.
