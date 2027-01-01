# Theorem 1.25 — atomlessness assertion

**Label:** Theorem 1.25 — atomlessness assertion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s08-remarks.tex#L14-L28)

Let $U=U_T$ be unitary and let $E$ be its spectral projection-valued measure on the unit circle. The scalar spectral measure is $\mu_f(B)=\langle E(B)f,f\rangle$. For $z$ on the circle, spectral calculus gives $UE(\{z\})=zE(\{z\})$. Conversely, if $Uh=zh$, then $\int|w-z|^2\,d\mu_h(w)=0$, so $h=E(\{z\})h$. Thus $E(\{z\})$ projects onto the $z$-eigenspace.

Continuous spectrum in Definition 1.8 means all these eigenspaces vanish except for the constants at $z=1$. If $f\perp1$, every projection $E(\{z\})f$ is zero. Consequently $\mu_f(\{z\})=\|E(\{z\})f\|^2=0$ for every $z$, proving atomlessness.
