# §1.6 (ii)

**Label:** §1.6 (ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s06-the-ergodic-theorem.tex#L20-L32)

For an ergodic probability-preserving transformation, Birkhoff's theorem gives the time average of each $f\in L^1$ as the conditional expectation onto the invariant sigma-algebra. This is constant almost everywhere and its integral equals $\int f\,dm$, proving equality with the phase mean. Conversely, for an invariant set $E$ the time averages of $\chi_E$ equal $\chi_E$ almost everywhere. Equality with the phase mean forces $\chi_E=m(E)$ almost everywhere, hence $m(E)\in\{0,1\}$. The exceptional null set may depend on $f$.

For a jointly measurable probability-preserving flow $(T_t)$, set $g(x)=\int_0^1 f(T_sx)\,ds$. Fubini gives $g\in L^1$. Birkhoff for $T_1$ yields an almost-everywhere limit $h$ of $N^{-1}\int_0^N f(T_sx)\,ds$ with $\int h\,dm=\int f\,dm$. For $G(x)=\int_0^1|f(T_sx)|\,ds$, integrability gives $\sum_{N\ge1}m(G>\varepsilon N)<\infty$. Preservation and Borel–Cantelli imply $G(T_Nx)/N\to0$ almost everywhere, so replacing $N$ by any real time between $N$ and $N+1$ leaves the limit unchanged. For fixed $u\ge0$, the identity $\int_0^t f(T_sT_ux)\,ds=\int_0^{t+u}f(T_sx)\,ds-\int_0^u f(T_sx)\,ds$ gives $h\circ T_u=h$ almost everywhere, and invertibility gives negative $u$ as well. Flow ergodicity makes $h$ constant, giving the phase mean.

The continuous-time formula at line 32 has inconsistent variables. The average used here is $t^{-1}\int_0^t f(T_sx)\,ds$ as $t\to\infty$.
