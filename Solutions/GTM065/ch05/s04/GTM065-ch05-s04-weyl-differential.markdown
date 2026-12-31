# Equations (4.2)–(4.4) — Weyl conjugation of the exterior derivative

**Label:** Equations (4.2)–(4.4) — Weyl conjugation of the exterior derivative

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch05-s04-differential-operators-on-a-kahler-manifold.tex#L159)

On degree $p$ the operator $\#^{-1}$ maps into degree $2n-p$. Lemma 3.15 therefore gives $\#d\#^{-1}=i^{p^2-(2n-p+1)^2}J*d*^{-1}J^{-1}$. The exponent is $2p-1$ modulo four. Since $*^{-1}=(-1)^p*$ on degree $p$ and $d^*=-*d*$, the result is $iJd^*J^{-1}$, as in (4.2).

Here is a direct justification of the finite expansion. Put $A=\operatorname{ad}\Lambda$, $D=\operatorname{ad}L$, $K=\operatorname{ad}B$. Then $Dd=0$, $Kd=-d$, $[D,A]=-K$, $[K,A]=2A$. Expanding $[D,A^k]d$ gives $DA^kd=k(2-k)A^{k-1}d$. Each $A^kd$ has degree $1-2k$, so the sequence vanishes eventually. If $s$ is its last nonzero index for a positive-dimensional manifold, $0=DA^{s+1}d=(s+1)(1-s)A^sd$ forces $s=1$. Thus the conjugation differential equation $d'_t=i(A+D)d_t$ closes on $d,Ad$ with $(A+D)d=Ad$ and $(A+D)Ad=d$. Its solution is $d_t=\cos(t)d+i\sin(t)Ad$, proving (4.3)–(4.4) with explicit coefficients. At $\pi/2$ this gives $[\Lambda,d]=Jd^*J^{-1}=-d_c^*$, since conjugation by $J^2$ changes the sign of an odd operator. In dimension zero every differential here vanishes.
