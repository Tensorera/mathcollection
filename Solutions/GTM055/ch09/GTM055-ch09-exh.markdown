# Chapter 9 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L138-L158)

**Status:** Solved

(i) The support $\{f\ne0\}$ is a countable union of finite-measure sets $\{|f|>1/n\}$. By the corrected covering argument of G(iv) it is contained in $E\times F$ together with $N\times Y$ and $X\times M$, where $E,F$ are sigma-finite and $N,M$ are null for their respective measures. Put $f_0=f\chi_{E\times F}$. This agrees with $f$ almost everywhere for $\hat\lambda$. For $x\notin N$ the two sections agree outside $M$, and for $y\notin M$ they agree outside $N$. Thus the two iterated integrals are unaffected, taking measurable versions on the exceptional sets. On $E\times F$ the restriction is the ordinary sigma-finite product by D. Fubini there, followed by zero extension, gives both equalities and almost everywhere section integrability.

(ii) Assume the first iterated integral exists and equals $M_0<\infty$. For $A_n=\{f\ge1/n\}$ and any measurable $B\subset A_n$ of finite $\hat\lambda$ measure, apply (i) to $\chi_B/n$. Sectionwise comparison gives $\hat\lambda(B)/n\le M_0$. Local finiteness therefore implies $\hat\lambda(A_n)\le nM_0$. The functions $f_n=(f\wedge n)\chi_{A_n}$ are integrable, increase to $f$, and have integrals at most $M_0$ by (i) and comparison with the assumed iterated integral. Monotone convergence gives $\int f\,d\hat\lambda\le M_0$, proving integrability. Part (i) then gives equality and the reversed iterated integral. The argument is symmetric if the other iterated integral was given. As in the source, existence includes measurability of the outer integrand.
