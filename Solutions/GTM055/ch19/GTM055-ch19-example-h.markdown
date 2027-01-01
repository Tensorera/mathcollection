# Chapter 19 · Example H.

**Label:** Example H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L518-L568)

**Status:** Solved

For a finite $D\subset\mathbb Z$ write $h=s_D(f)=\sum_{n\in D}c_n(f)z^n$. Since $h$ is bounded, for $f\in L_1$ the mixed integral $\int_Z f\overline h\,d\theta=2\pi\sum_{n\in D}|c_n(f)|^2$ exists by the definition of $c_n$. Its complex conjugate gives the same value for $\int_Z h\overline f\,d\theta$. Orthogonality of the powers of $z$ gives this value also for $\int_Z|h|^2\,d\theta$.

For $f\in L_2$ expansion of the square now yields $\|f-h\|_2^2=\|f\|_2^2-\|h\|_2^2$. Hence $\|s_D\|\le1$ and $2\pi\sum_{n\in D}|c_n(f)|^2\le\|f\|_2^2$. If a polynomial $g$ has frequencies in $D$, then $s_Dg=g$ and $\|f-s_Df\|_2\le2\|f-g\|_2$. Polynomial density proves convergence over all finite sets ordered by inclusion, hence also for independent and symmetric interval cutoffs. The coefficients are unique by integration against the conjugate powers. Passing to the limit proves Parseval's identity $2\pi\sum_{n\in\mathbb Z}|c_n(f)|^2=\|f\|_2^2$.
