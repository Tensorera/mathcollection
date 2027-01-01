# Theorem 8.10

**Label:** Theorem 8.10

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L64-L150)

Let $P$ and $p$ be the Parry transition matrix and stationary vector. For any invariant probability $\nu$ write $X_j$ for the coordinate variables and $Q_j=\nu(X_1=j\mid X_i, i\leq0)$. Almost surely $Q$ is supported on the allowed successors of $X_0$. By the generator and conditional entropy formulas,

$$h_\nu(T)=\mathbb E_\nu\big[-\sum_jQ_j\log Q_j\big].$$

For an allowed edge $i\to j$ we have $-\log P_{ij}=\log\lambda+\log v_i-\log v_j$. Its expectation at $(X_0,X_1)$ is $\log\lambda$ by stationarity. Subtracting the preceding entropy formula gives

$$\log\lambda-h_\nu(T)=\mathbb E_\nu D(Q\Vert P_{X_0,\cdot})\geq0,$$

where $D(q\Vert p)=\sum_{q_j>0}q_j\log(q_j/p_j)$. The inequality follows from $\log t\leq t-1$, with equality exactly for identical probability vectors. Only allowed edges enter this calculation, avoiding logarithms of forbidden entries.

The Parry law has conditional distribution $P_{X_0,\cdot}$ and hence entropy $\log\lambda$. The variational principle establishes maximality. Equality for any other law forces the same conditional distribution almost surely. Conditioning further onto each finite past shows the one-step Markov property. Its marginal must be stationary for $P$, whose irreducibility gives the unique stationary vector $p$. All finite word probabilities therefore agree with the Parry law, proving uniqueness.
