# Chapter 12 · Example U (G. Lumer).

**Label:** Example U (G. Lumer).

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L859-L873)

**Status:** Solved

Write $U$ for the unweighted bilateral shift. For $r>0$ let $D$ be coordinate multiplication by $d_n=1$ for $n\le0$ and $d_n=r$ for $n\ge1$. Both $D$ and $D^{-1}$ are bounded and $W_r=DUD^{-1}$ since the weight at $n$ is $d_{n+1}/d_n$. Thus $W_r$ and $U$ have the same spectrum by conjugating $\lambda I-U$. Both $U$ and $U^{-1}$ are isometries, so the Neumann series excludes $|\lambda|>1$ and, by factoring $\lambda I-U=-U(I-\lambda U^{-1})$, also excludes $|\lambda|<1$.

For $|\lambda|=1$ and finite $p$ truncate the sequence $\lambda^{-n}$ to $-N\le n\le N$. Its norm is $(2N+1)^{1/p}$ while the norm of its image under $\lambda I-U$ is $2^{1/p}$, since only two boundary entries remain. Normalizing proves failure of bounded invertibility. For $p=\infty$ the untruncated sequence is a bounded eigenvector. Hence the spectrum for $r>0$ is exactly the unit circle. The actual power norms are $\max(1,r)$ and $\max(1,1/r)$ for positive powers of $W_r$ and $W_r^{-1}$ respectively, both with root limit one.

The difference $(W_r-W_0)x=rx_0e_1$ has norm at most $r\|x\|_p$ and attains equality at $e_0$, proving norm convergence to $W_0$. For $|\lambda|<1$ the printed exponent $\lambda^n$ for negative $n$ is erroneous. It grows toward negative infinity for $0<|\lambda|<1$ and is undefined there at zero. Instead set $x_0=1$, $x_{-k}=\lambda^k$ for $k\ge1$, and $x_n=0$ for $n>0$. This vector belongs to every stated space, and $(W_0x)_n=\lambda x_n$ follows at $n\le0$ from $x_{n-1}=\lambda x_n$, at $n=1$ from the zero weight, and elsewhere from zero coordinates. Thus the open disk consists of eigenvalues. Closedness of the spectrum and $\|W_0\|=1$ make its spectrum the closed unit disk. In particular zero remains distance one from all the spectra for $r>0$.
