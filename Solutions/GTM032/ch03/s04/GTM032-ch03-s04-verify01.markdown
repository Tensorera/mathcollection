# Chapter III, §4 — Verification that $\varphi$ and $\psi$ are inverse

**Label:** Chapter III, §4, verification that φ and ψ are inverse

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-ex07-exercises.tex#L68) · [Definition (11)](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch03-ex07-exercises.tex#L53)

**Status:** Solved

Write $w_\nu(a)=\sum_{i=0}^{\nu}p^i a_i^{p^{\nu-i}}$ for the ghost coordinates in (11). The polynomial ring in use contains $\mathbb Q$, so $p^\nu$ is invertible. Given $A=(A_0,\ldots,A_{m-1})$, the equations $w_\nu(a)=A_\nu$ determine $a$ uniquely by

```math
a_0=A_0,\qquad a_\nu=p^{-\nu}\left(A_\nu-\sum_{i=0}^{\nu-1}p^i a_i^{p^{\nu-i}}\right).
```

Substituting the recursion into $w_\nu$ gives $A_\nu$ at every index, so $A^{\psi\varphi}=A$. Conversely, starting with $A_\nu=w_\nu(a)$, induction recovers the original $a_0,\ldots,a_{\nu-1}$ before the $\nu$th step, and the numerator remaining at that step is $p^\nu a_\nu$. Thus $a^{\varphi\psi}=a$.

The printed (13) has malformed exponents such as $p\nu$ and omits the power on the last preceding coordinate. The recursion above follows directly from (11). With literal exponent $p\nu$ in place of $p^\nu$ it fails already for $p=3,\nu=2,a_0=2,a_1=a_2=0$, since $2^9\ne2^6$.
