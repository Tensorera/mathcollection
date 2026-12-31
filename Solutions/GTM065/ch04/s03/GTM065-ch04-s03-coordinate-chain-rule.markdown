# Chapter IV, §3 — principal differential symbol under coordinate changes

**Label:** Chapter IV, §3 — principal differential symbol under coordinate changes

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L205)

Let $y=F(x)$ and write $D_{x_j}=-i\partial_{x_j}$. The chain rule gives $D_{x_j}(u\circ F)=\sum_a(\partial F_a/\partial x_j)(D_{y_a}u)\circ F$. Repeating this identity, every term in which a derivative strikes a Jacobian factor differentiates $u$ fewer times than the total order. The top-order terms are obtained by replacing each $D_{x_j}$ with $\sum_a(\partial F_a/\partial x_j)D_{y_a}$ while leaving these coefficients undifferentiated.

Hence the new principal polynomial at $(F(x),\eta)$ is the old principal polynomial at $(x,DF(x)^t\eta)$. Equivalently, using the opposite coordinate convention $x=F(y)$ of Theorem 3.9, it is $\sigma_m(p)(F(y),DF(y)^{-t}\eta)$. Invertibility of the coordinate change and its inverse preserves maximal order. For a change of bundle frames with input matrix $A$ and output matrix $B$, the principal matrix acquires the factors $B^{-1}$ on the left and $A$ on the right, since derivatives of $A$ yield lower-order terms.
