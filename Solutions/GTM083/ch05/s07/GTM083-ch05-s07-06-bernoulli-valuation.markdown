# 5.6

**Label:** 5.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s07-ex01-exercises.tex#L52)

## Solution

Set $A=L_p(1,\omega^i)$. Theorem 5.12 gives $A\in\mathbb Z_p$ and Corollary 5.30 gives $A\ne0$. Write $r=v_p(A)$. For $N=ip^u$, the same theorem gives $L_p(1-N,\omega^i)\equiv A\pmod{p^{u+1}}$. Since $N\equiv i\pmod{p-1}$, interpolation yields

$$L_p(1-N,\omega^i)=-(1-p^{N-1})B_N/N.$$

Here $N\ge2$, $v_p(N)=u$, and the Euler factor is a unit. Consequently $p^{2u+1}\mid B_N$ exactly when $L_p(1-N,\omega^i)\equiv0\pmod{p^{u+1}}$, equivalently when $r\ge u+1$. The first index where divisibility fails is therefore $u=r$.
