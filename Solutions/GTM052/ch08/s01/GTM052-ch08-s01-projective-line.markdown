# 1 The Zeta Function and the Weil Conjectures

**Label:** 1 The Zeta Function and the Weil Conjectures

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/back03-s01-the-zeta-function-and-the-weil-conjectures.tex#L17-L29)

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/back03-s01-the-zeta-function-and-the-weil-conjectures.tex#L61-L67)

**Status:** Solved

For the embedded verification, $\mathbf P^1(\mathbf F_{q^r})$ consists of the $q^r$ affine points and infinity, so $N_r=q^r+1$. In the formal power-series ring the identity $\sum_{r\ge1}u^r/r=-\log(1-u)$ gives

$$Z(t)=\exp\left(\sum_{r\ge1}(1+q^r)t^r/r\right)=\frac1{(1-t)(1-qt)}.$$

In particular this is rational. Direct substitution gives

$$Z(1/(qt))=\frac{qt^2}{(qt-1)(t-1)}=qt^2 Z(t).$$

The diagonal has self-intersection $\deg T_{\mathbf P^1}=2$, giving exactly the expected functional equation. The polynomials are $P_0=1-t$, $P_1=1$, $P_2=1-qt$. Their inverse roots have the prescribed weights, and their degrees are $1,0,1$. These are the Betti numbers of the sphere $\mathbf P^1(\mathbf C)$, with alternating sum two.
