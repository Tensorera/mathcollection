# Appendix A.1, Theorem A5(c) lattice verification

**Label:** Appendix A.1, Theorem A5(c) lattice verification

**Status:** Solved

[Proof requested](../../../../ConvertedLatex%28EN%29/GTM068/chapters/back01-s02-a-1-definition-of-the-integral.tex#L263) · [Definition of T1](../../../../ConvertedLatex%28EN%29/GTM068/chapters/back01-s02-a-1-definition-of-the-integral.tex#L217)

Choose increasing elementary approximations $u_n\to f_1$ and $v_n\to f_2$ almost everywhere with bounded integrals. By refining their finite interval partitions, $a_n=\max(u_n,v_n)$ and $b_n=\min(u_n,v_n)$ are elementary functions. Both sequences increase, and their almost-everywhere limits are respectively $\max(f_1,f_2)$ and $\min(f_1,f_2)$.

The integrals of $b_n$ lie between $\int b_1$ and $\int u_n$, hence are bounded. Since $a_n+b_n=u_n+v_n$, the integrals of $a_n$ are also bounded above and are bounded below by $\int a_1$. This verifies the defining conditions of $T_1$ for both limits.

For $f=f_1-f_2$ it follows that $f_+=\max(f_1,f_2)-f_2$ and $f_-=\max(f_1,f_2)-f_1$ belong to $T_2$. Their sum is $|f|$, completing the indicated argument.
