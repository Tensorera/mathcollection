# Chapter 14 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L77-L83)

**Status:** Solved

The averaging map $C$ is linear and $|(Cx)_n|\leq\|x\|_\infty$, hence contractive. The space $c$ is closed under uniform limits, so $\mathcal L=C^{-1}(c)$ is a closed linear subspace. On it $\varphi=\lim\circ C$ has norm at most one and takes value one on the constant one sequence, giving norm one. Ordinary convergence implies convergence of the means to the same limit, by splitting the sum into a fixed initial segment and the remaining uniformly small errors. Thus $c\subset\mathcal L$ and $\varphi$ extends the ordinary limit.

For the shift $S$ and fixed $m$, the difference between the first $n+1$ averages of $S^mx$ and $x$ has modulus at most $2m\|x\|_\infty/(n+1)$. Consequently $S^mx\in\mathcal L$ and $\varphi(S^mx)=\varphi(x)$. Every finite equal-weight average $A$ of shifts therefore satisfies $|\varphi(x)|=|\varphi(Ax)|\leq\|Ax\|_\infty$. Taking the infimum yields $|\varphi(x)|\leq\sigma(x)$, with equality on the constant one sequence.

Proposition 14.4 extends $\varphi$ to $\Phi$ on $\ell_\infty$ with pseudonorm bound one. The telescoping average of $x-Sx$ over the first $N$ shifts has norm at most $2\|x\|_\infty/N$, so $\sigma(x-Sx)=0$. Hence $\Phi$ is shift invariant, agrees with ordinary limits and is a Banach generalized limit.
