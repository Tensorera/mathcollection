# Section 25 — Case 3 cancellation verification

**Label:** Section 25 — Case 3 cancellation verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch25-the-stallings-proof-of-the-loop-theorem-of-papakyriakopoulos.tex#L110)

**Status:** Solved

Put $A=\sigma v^{-1}$ and $B=\sigma\phi v\tau$. The three factors displayed in the source are $A$, $(v\tau)B(v\tau)^{-1}$ and $(\sigma\phi)^{-1}A^{-1}(\sigma\phi)$. Expanding them in order, the product is

$$\sigma v^{-1}v\tau\sigma\phi v\tau\tau^{-1}v^{-1}\phi^{-1}\sigma^{-1}v\sigma^{-1}\sigma\phi.$$

Cancel $v^{-1}v$, then $\tau\tau^{-1}$, then $vv^{-1}$, $\phi\phi^{-1}$ and $\sigma\sigma^{-1}$ in the resulting middle portion. The expression becomes $\sigma\tau v\sigma^{-1}\sigma\phi$, which reduces to $\sigma\tau v\phi=L$. Every cancellation is a homotopy of paths relative to their endpoints. Both conjugating paths are loops at the specified base point. Hence normality of $N'$ would put $L$ in $N'$ if both $A$ and $B$ belonged to it, yielding the required contradiction.
