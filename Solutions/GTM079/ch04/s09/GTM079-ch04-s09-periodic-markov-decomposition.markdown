# §4.9 Examples (2) Markov Shifts — ergodic decomposition into a Bernoulli shift and a finite rotation

**Label:** §4.9 Examples (2) Markov Shifts — ergodic decomposition into a Bernoulli shift and a finite rotation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-examples.tex#L6-L10)

Let the stationary finite-state Markov chain have positive stationary weights and irreducible transition matrix $P$. Let its period be $d$. The cyclic decomposition theorem for finite irreducible chains supplies state classes $C_0,\ldots,C_{d-1}$ with transitions from $C_i$ to $C_{i+1\bmod d}$ almost surely, and the restrictions of $P^d$ to individual classes are primitive. Let $X_i=\{x:x_0\in C_i\}$. The shift sends $X_i$ to $X_{i+1}$ modulo zero, so all have probability $1/d$.

On $X_0$ with normalized restricted measure, $R=T^d$ can be coded by consecutive nonoverlapping $d$-blocks $(x_{jd},\ldots,x_{jd+d-1})$. This coding is an invertible regrouping. The block process is a stationary finite-state Markov chain on the admissible blocks beginning in $C_0$. To see primitivity, for two such blocks $u,v$ the probability of passing from $u$ to $v$ after $n$ block steps is $(P^{(n-1)d+1})_{u_{d-1},v_0}$ times the product of the internal transition probabilities of $v$. For large $n$ the first factor is positive by cyclic decomposition and primitivity of $P^d$ on $C_0$, using one initial transition from $u_{d-1}$ into $C_0$. The other factors are positive by admissibility. Thus the block chain is mixing. The Friedman–Ornstein theorem makes $R$ Bernoulli.

Choose a Bernoulli automorphism $B$ with a model satisfying $B^d\cong R$, using the Bernoulli root construction of Corollary 4.28.1. Let $\psi:X_0\to Y$ intertwine $R$ and $B^d$ on invariant conull domains. Every point in the cyclic tower can be written uniquely as $T^ix$ with $x\in X_0$ and $0\le i<d$, modulo null sets. Define

```math
\Phi(T^ix)=(B^i\psi(x),i)\in Y\times\mathbb Z/d\mathbb Z.
```

Each level has weight $1/d$, and its first-coordinate map preserves the normalized measure, so $\Phi$ preserves the product measure and is invertible modulo zero. For $i<d-1$ intertwining with $B\times(i\mapsto i+1)$ is immediate. At the top level it follows from $\psi(Rx)=B^d\psi(x)$. Thus the ergodic Markov shift is isomorphic to the product of a Bernoulli automorphism and the rotation by one on the finite cyclic group. For $d=1$ the rotation is trivial.
