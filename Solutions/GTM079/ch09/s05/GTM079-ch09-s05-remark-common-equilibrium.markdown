# Remarks after Theorem 9.16 (3)

**Label:** Remarks after Theorem 9.16 (3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L142)

Discard repetitions among the given ergodic probabilities and put $\mu=n^{-1}\sum_{i=1}^n\mu_i$. By Remark (2), choose a potential $f$ and $\nu\in M_f$ with $\|\nu-\mu\|<1/n$. We show that each $\mu_i$ occurs with positive weight in the ergodic decomposition of $\nu$.

Choose a countable dense family of continuous functions and let $G_i$ be the Borel set on which all their forward time averages converge to the corresponding $\mu_i$ integrals. Birkhoff's theorem gives $\mu_i(G_i)=1$, and every other ergodic probability gives $G_i$ measure zero because some test integral differs. Hence $\mu(G_i)=1/n$ and the norm bound gives $\nu(G_i)>0$. By ergodic decomposition the latter is precisely the mass assigned to $\mu_i$. The objective $h_\rho(T)+\rho(f)$ is bounded above by finite pressure, and its decomposition integral for $\nu$ equals pressure. Therefore almost every component, including each positive-mass $\mu_i$, is maximizing. This proves the simultaneous assertion and the single-measure case.

For a counterexample among general homeomorphisms, take the two-sided full shift on the compact alphabet $[0,1]$. It has infinite entropy because it contains finite-alphabet full shifts of arbitrarily large entropy. Every continuous potential consequently has infinite pressure, whereas a fixed-point Dirac probability is ergodic with finite objective. It is an equilibrium state for no continuous potential.
