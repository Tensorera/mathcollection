# Theorem 4.3. Universal coefficient sequence and its splitting

**Label:** Theorem 4.3. Universal coefficient sequence and its splitting

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch07-s04-the-universal-coefficient-theorem-for-cohomology-groups.tex#L210-L287)

Since $K_n$ is free, so are its subgroups $Z_n,B_n$. Split $0\to Z_n\to K_n\xrightarrow{\partial}B_{n-1}\to0$ and choose a retraction $r_n:K_n\to Z_n$. With $p_n:Z_n\to H_n(K)$ the quotient, set $s(a)=[ap_nr_n]$. This is a cocycle because $r_n$ fixes all boundaries, and $\alpha s(a)=a$. The same $r_n$ works for every coefficient group, so $s$ commutes with coefficient changes.

For completeness, the cocycles evaluating to zero on homology are exactly $v\partial_n$ with $v:B_{n-1}\to G$. Coboundaries correspond to restrictions of maps $K_{n-1}\to G$. These restrictions equal those of maps $Z_{n-1}\to G$ because $r_{n-1}$ exists. Hence the kernel of evaluation is the cokernel of $\operatorname{Hom}(Z_{n-1},G)\to\operatorname{Hom}(B_{n-1},G)$, namely $\operatorname{Ext}(H_{n-1}(K),G)$. Its inclusion sends $[v]$ to $[v\partial_n]$, naturally in chain maps and coefficients. The retractions used for the section need not respect chain maps.

In Corollary 4.5 the last term must read $\operatorname{Hom}(H_n(X,A),G)$, with homology in its first argument.
