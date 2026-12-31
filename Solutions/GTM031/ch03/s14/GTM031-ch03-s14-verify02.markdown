# Chapter III, §14, direct verification of the characteristic polynomial identity

**Label:** Chapter III, §14, direct verification of the characteristic polynomial identity

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch02-ex05-exercises.tex#L238)

**Status:** Solved

Let $A$ be $m\times n$ and $B$ be $n\times m$ over $\Phi$. Over $\Phi[z]$ consider

```math
 H=\begin{pmatrix}I_m&zA\\B&I_n\end{pmatrix}.
```

Subtracting $B$ times the upper block row from the lower gives determinant $\det(I_n-zBA)$. Instead subtracting $zA$ times the lower block row from the upper gives determinant $\det(I_m-zAB)$. Both block row operations are products of ordinary determinant-preserving row additions. The determinants are therefore equal.

Putting $z=t^{-1}$ in the rational function field and multiplying by $t^n$ gives $\chi_{BA}(t)=t^{n-m}\chi_{AB}(t)$ for $n\ge m$. In particular for equal sizes every coefficient of the two characteristic polynomials agrees.
