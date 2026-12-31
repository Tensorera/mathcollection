# Chapter VI, §7 — Specializing a generic standard sequence

**Label:** Chapter VI, §7, verification of specialization of a generic standard sequence

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex07-exercise.tex#L19)

**Status:** Solved

Discard precisely the leading terms of $F$ whose coefficients specialize to zero, stopping at the first nonzero specialized coefficient. The resulting $F_0$ specializes to $f$ with degree preserved. If $f$ is constant, stop. Otherwise $F_1=F_0'$ also has degree preserved because the characteristic is zero.

Suppose the two current nonzero terms have retained their degrees. The pseudo-division identity $l_k^{e_k}F_{k-1}=Q_kF_k-R$ specializes with $l_k(\tau)^{e_k}>0$, while $\deg R<\deg F_k$. If $R(\tau)=0$, discard the entire remainder and stop. Otherwise discard exactly the initial terms having zero specialized coefficients. The resulting $F_{k+1}$ specializes to the remainder with its actual degree. This inductively makes all dropped coefficients vanish and all retained leading coefficients nonzero. Degrees strictly decrease, ensuring termination.

The specialized negative remainder of a dividend multiplied by a positive scalar is multiplied by that same scalar. Rescaling a nonzero divisor does not affect the remainder. Induction therefore shows that the resulting terms are positive multiples of the ordinary signed Sturm terms. The division identities start at $k=1$, correcting the printed lower index $0$ which would require $F_{-1}$.
