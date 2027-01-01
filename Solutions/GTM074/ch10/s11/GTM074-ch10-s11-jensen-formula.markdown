# 11 INTEGRAL FUNCTIONS OF ORDER 1

**Label:** §11 — Jensen's formula by factorization

**Status:** Solved

[Source, lines 62–68](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch10-s11-integral-functions-of-order-1.tex#L62-L68)

Assume $f(0)\ne0$ and initially exclude zeros on $|z|=R$. Remove the interior zeros with multiplicities by writing $f(z)=F(z)\prod_{j=1}^n(z-z_j)$. Since $F$ has no zeros on the closed disk, $\log|F|$ is harmonic there and its circular average equals $\log|F(0)|$. For $|z_j|<R$ the average of $\log|Re^{it}-z_j|$ equals $\log R$, because the remaining term $\Re\log(1-z_je^{-it}/R)$ has an absolutely convergent power series with zero average. Adding and evaluating at zero gives

$$\frac1{2\pi}\int_0^{2\pi}\log|f(Re^{it})|\,dt=\log|f(0)|+\sum_{|z_j|<R}\log\frac R{|z_j|}.$$

For a boundary zero the same average is $\log R$ since $\int_0^{2\pi}\log|1-e^{it}|\,dt=0$. This last integral follows by the double-angle identity applied to $\int_0^{\pi/2}\log\sin u\,du$, which equals $-(\pi/2)\log2$. Thus boundary zeros add zero to the sum.
