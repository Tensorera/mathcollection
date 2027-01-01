# 10.1.3. Example. A reduced p-group without a cyclic decomposition

**Label:** 10.1.3. Example. A reduced p-group without a cyclic decomposition

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L39) · [Verification prompt](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s10-periodic-abelian-groups.tex#L41)

**Status:** Solved

Use the notation $G=\bigoplus_{n\ge1}\langle a_n\rangle$, $|a_n|=p^n$, $b_n=p^{n-1}a_n$, $N=\langle b_n-b_{n+1}:n\ge1\rangle$, and $N_1=\langle b_1,N\rangle$. The relations give $N_1=\bigoplus_n\langle b_n\rangle$. Sending every $b_n$ to $1\in\mathbf Z_p$ defines a homomorphism on this direct sum that kills $N$. Thus $b_1\notin N$, and $N_1/N$ is cyclic of order $p$ because all $b_n$ have the same image.

The quotient $G/N_1$ is the direct sum of $\langle a_n\rangle/\langle b_n\rangle$, each finite cyclic. A divisible subgroup of such a sum projects to a divisible subgroup of each finite cyclic group. Each projection is zero, since multiplying by the order of that finite group kills everything and cannot be onto a nonzero subgroup. Therefore $G/N_1$ has no nonzero divisible subgroup. Any divisible subgroup of $G/N$ consequently lies in $N_1/N$, where the same argument makes it zero.

Yet $b_1+N\ne0$ is divisible by every power $p^k$ within $G/N$, since $p^k(a_{k+1}+N)=b_{k+1}+N=b_1+N$. In a direct sum of finite cyclic $p$-groups a nonzero element has a nonzero coordinate of some exponent $p^r$ and cannot be a $p^r$-multiple. Thus $G/N$ is reduced but cannot be a direct sum of cyclic groups.
