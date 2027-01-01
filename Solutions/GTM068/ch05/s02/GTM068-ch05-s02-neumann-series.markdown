# Section 5.2, Neumann series verification

**Label:** Section 5.2, Neumann series verification

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch05-s02-the-fundamentals-of-spectral-theory.tex#L302)

Let $T\in B(H)$ and $|z|>r(T)=\lim_n\|T^n\|^{1/n}$. The root test gives absolute operator norm convergence of $A(z)=\sum_{n\ge0}z^{-n-1}T^n$, since the limit of the roots of the term norms is $r(T)/|z|<1$. For the finite sum $A_N$ through index $N$, polynomial commutation and cancellation give

```math
(zI-T)A_N=A_N(zI-T)=I-z^{-N-1}T^{N+1}.
```

The remainder tends to zero in norm because its norm has root limit $r(T)/|z|<1$. Continuity of multiplication by $zI-T$ on both sides gives $(zI-T)A(z)=A(z)(zI-T)=I$. Thus $z\in\rho(T)$ and $A(z)=R(z,T)$. The argument includes $r(T)=0$ and every nonzero $z$ in that case.
