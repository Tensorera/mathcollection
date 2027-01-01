# 13.10

**Label:** 13.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L88)

## Solution

Let $i$ be a nonzero even index modulo $p-1$, represented between two and $p-3$. The power series in Theorem 13.56 has constant term $f_i(0)=L_p(1,\omega^i)$. For regular $p$, Proposition 5.23 makes this a $p$-adic unit. Thus $\Lambda/(f_i)=0$.

For the other side, Theorem 13.54 gives $\varepsilon_iU=\Lambda\xi_i^\infty$. The norm-compatible cyclotomic unit $\varepsilon_i\eta$ of Lemma 13.55 is $g_i(T)\xi_i^\infty$ for some $g_i\in\Lambda$. Its bottom component is the projection of $\eta_0=\xi_g^{p-1}$, with $g$ primitive modulo $p^2$. By the calculation in Exercise 13.9,

$$\phi_i(\varepsilon_i\eta_0)=(p-1)(g^i-1)B_i/i\ne0\pmod p.$$

The projection does not change $\phi_i$ by Lemma 13.35. At the bottom level $\Gamma$ acts trivially, so the action of $g_i(T)$ there is multiplication by $g_i(0)$. Applying $\phi_i$ shows that $g_i(0)$ is nonzero modulo $p$. Therefore $g_i$ is a unit, and $\varepsilon_i\eta$ generates all of $\varepsilon_iU$. Lemma 13.55 gives $\varepsilon_i\overline{C_1}=\varepsilon_iU$. The two sides of Theorem 13.56 are consequently both zero, without using the asserted isomorphism.
