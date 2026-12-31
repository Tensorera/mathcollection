# Section 25 — Case 4 cancellation verification

**Label:** Section 25 — Case 4 cancellation verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch25-the-stallings-proof-of-the-loop-theorem-of-papakyriakopoulos.tex#L142)

**Status:** Solved

Write $A=\sigma v$, $B=\sigma\tau^{-1}v\phi^{-1}$ and $c=v^{-1}\tau v$. The source expression is $A c(B^{-1}A)c^{-1}$. First

$$B^{-1}A=\phi v^{-1}\tau\sigma^{-1}\sigma v\cong\phi v^{-1}\tau v.$$

Substituting and cancelling gives

$$\begin{aligned}A c(B^{-1}A)c^{-1}&\cong\sigma vv^{-1}\tau v\phi v^{-1}\tau vv^{-1}\tau^{-1}v\\&\cong\sigma\tau v\phi v^{-1}\tau\tau^{-1}v\\&\cong\sigma\tau v\phi=L.\end{aligned}$$

The path $c$ is based at $P_0$. If $A$ and $B$ belong to the normal subgroup $N'$, so does $B^{-1}A$ and hence its conjugate by $c$. Their product with $A$ then belongs to $N'$, contradicting the hypothesis on $L$.
