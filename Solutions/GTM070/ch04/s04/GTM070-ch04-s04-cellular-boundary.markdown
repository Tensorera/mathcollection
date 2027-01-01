# §4. Verification that d_{n-1}d_n = 0

**Label:** §4. Verification that d_{n-1}d_n = 0

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch04-s04-the-homology-groups-of-a-cw-complex.tex#L30-L38)

Write $\delta_n:H_n(K^n,K^{n-1})\to H_{n-1}(K^{n-1})$ for the connecting homomorphism and $j_{n-1}$ for projection to relative homology modulo $K^{n-2}$. By definition $d_n=j_{n-1}\delta_n$. The exact sequence of $(K^{n-1},K^{n-2})$ contains consecutive arrows $j_{n-1}$ and $\delta_{n-1}$, so $\delta_{n-1}j_{n-1}=0$. Therefore $d_{n-1}d_n=j_{n-2}\delta_{n-1}j_{n-1}\delta_n=0$. At the bottom of the complex the assertion follows from $d_0=0$.
