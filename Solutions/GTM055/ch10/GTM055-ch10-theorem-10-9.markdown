# Chapter 10 · Theorem 10.9.

**Label:** Theorem 10.9.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex09-problems.tex#L623-L649)

**Status:** Solved

For $0\le f\le a$ and $0=t_0<\cdots<t_N=a$ the truncated layer in the proof can be rewritten as $f_i=(f\wedge t_i)-(f\wedge t_{i-1})$. Indeed below $t_{i-1}$ both terms agree, between the two nodes the difference is $f-t_{i-1}$, and above $t_i$ it is $\Delta t_i$. This proves $\Delta t_i\chi_{U_i}\le f_i\le\Delta t_i\chi_{U_{i-1}}$, including points exactly at the nodes. Summing telescopes to $f\wedge a-f\wedge0=f$.

Applying the preceding open-set comparison to $f_i/\Delta t_i$ puts both $\varphi(f_i)$ and $\int f_i\,d\mu$ between $\Delta t_i\mu(U_i)$ and $\Delta t_i\mu(U_{i-1})$. Their summed discrepancy is at most $\operatorname{mesh}(P)\sum_i(\mu(U_{i-1})-\mu(U_i))\le\operatorname{mesh}(P)\mu(X)$. Compactness gives finite mass, so arbitrarily fine partitions force equality. Positive and negative parts of the real and imaginary components extend the equality to every continuous complex function.
