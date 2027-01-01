# §6.6 — Selecting invariant measures by a variational principle

**Label:** §6.6 — Selecting invariant measures by a variational principle

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s06-examples.tex#L36)

The question in the closing paragraph is addressed by the entropy variational principle $h_{\rm top}(T)=\sup_{\mu\in M(X,T)}h_\mu(T)$ and, for a continuous potential $f$, the pressure principle $P(T,f)=\sup_{\mu\in M(X,T)}(h_\mu(T)+\int f\,d\mu)$. Measures attaining these suprema are respectively measures of maximal entropy and equilibrium states. These general principles are the later results announced in the source, not assumptions that a maximizing measure must always exist or be unique.

For the irreducible matrix of Example (7) one can verify directly why the displayed Markov law is distinguished among invariant probabilities. Its stationary cylinder probabilities are $u_{i_0}v_{i_r}\lambda^{-r}$. The negative log-probability of such a word is $r\log\lambda-\log u_{i_0}-\log v_{i_r}$, whose last two terms are uniformly bounded. The coordinate generator therefore gives entropy $\log\lambda$. For any invariant law, the entropy of a length-$n$ block is at most the logarithm of the number of admissible words. Since $A^{n-1}v=\lambda^{n-1}v$ and $v$ has a positive minimum and finite maximum, the total number of paths of length $n-1$ is bounded above by a fixed constant times $\lambda^{n-1}$. Dividing by $n$ gives entropy at most $\log\lambda$. Thus the constructed probability attains the largest possible measure entropy. For the full $k$-shift it is the uniform independent law, giving a Bernoulli example of the suggested strong ergodic behavior.
