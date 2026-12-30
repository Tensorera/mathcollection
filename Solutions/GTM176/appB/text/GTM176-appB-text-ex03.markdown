# GTM176 · Exercise B.3

- **Statement:** [ch12-s20-tensor-products.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s20-tensor-products.tex)
- **Status:** Solved

Let $F\in T^{(k+1,l+1)}(V)$. Choose an upper slot $a$ and a lower slot $c$. For fixed values of the other arguments, $F$ is a bilinear function of $(\omega,v)\in V^\ast \times V$, a $(1,1)$-tensor, i.e. $(\omega,v)\mapsto\omega(Av)$ with an endomorphism $A$ of $V$ (Proposition B.1). Its trace is $\mathop{\mathrm{tr}}A=\sum_m\varepsilon^m(AE_m)=\sum_mF(\dots,\varepsilon^m,\dots,E_m,\dots)$ for any basis $(E_m)$ with dual basis $(\varepsilon^m)$. The trace of an endomorphism does not depend on the basis, so this is well defined.

As a function of the remaining arguments, $\sum_mF(\dots,\varepsilon^m,\dots,E_m,\dots)$ is, for a fixed basis, a sum of multilinear functions, so it is an element of $T^{(k,l)}(V)$. The formula is also linear in $F$. So the trace is a well-defined linear map $T^{(k+1,l+1)}(V)\to T^{(k,l)}(V)$. $\blacksquare$
