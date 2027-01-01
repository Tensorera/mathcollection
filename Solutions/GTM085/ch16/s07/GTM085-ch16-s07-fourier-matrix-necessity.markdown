# 16.7.6 (necessity of the Fourier matrix representation)

**Label:** 16.7.6 (necessity of the Fourier matrix representation)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L112)

For a continuous linear map $U:C^\infty\to D$, put $\phi(n,m)=\widehat{Ue_m}(n)$. The bilinear form $B(f,h)=(Uf)(h)$ is separately continuous on the two Fréchet spaces $C^\infty$. Separate continuity of a bilinear form on Fréchet spaces implies joint continuity by the Baire category theorem. Hence some $C,k$ satisfy $|B(f,h)|\leq Cp_k(f)p_k(h)$, where $p_k(f)=\max_{0\leq j\leq k}\|f^{(j)}\|_\infty$. Taking $f=e_m$, $h=e_{-n}$ gives (16.7.4).

The Fourier series of a smooth function converges in every smooth seminorm. Apply $U$ to its partial sums and test against $e_{-n}$. This yields $\widehat{Uf}(n)=\sum_m\phi(n,m)\widehat f(m)$. The series is absolutely convergent by rapid decrease and the matrix bound. Taking $f=e_m$ proves that every entry is uniquely determined by $U$.
