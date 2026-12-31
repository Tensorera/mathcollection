# Proposition 5.12.

**Label:** Proposition 5.12.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch02-s05-sheaves-of-modules.tex#L243-L257)

**Status:** Solved

(a) The charts $D_+(x)$ for $x\in S_1$ cover $X$. On one such chart multiplication by $x^n$ identifies $(S_x)_0$ with $(S_x)_n$ for every integer $n$, giving a local basis of the twist.

(b) In a localized tensor product, a degree-zero simple tensor of degrees $a,-a$ can be written $(x^{-a}m)\otimes(x^a n)$. This gives the inverse to the natural map $(M_x)_0\otimes_{(S_x)_0}(N_x)_0\to((M\otimes_S N)_x)_0$, since balancing by any homogeneous scalar gives the same expression. The natural maps glue. Apply this to $N=S(n)$ and then to $M=S(m)$ to obtain the two twist formulas.

(c) The inverse image of $D_+(x)$ in $U$ is $D_+(\varphi(x))$. On these affine charts pullback is extension along $(S_x)_0\to(T_{\varphi(x)})_0$. The same redistribution of degrees identifies the extended module with $((M\otimes_S T)_{\varphi(x)})_0$. Direct image has module $(N_{\varphi(x)})_0$ viewed over $(S_x)_0$, exactly the chart module of $(_S N)^{\sim}$. All identifications commute with further localization, so they glue. Taking $M=S(n)$ gives $f^*\mathcal O_X(n)=\mathcal O_Y(n)|_U$. Taking $N=T$ gives $f_*\mathcal O_U=(_S T)^{\sim}$, and taking $N=T(n)$ and using (b) gives $f_*(\mathcal O_Y(n)|_U)=(f_*\mathcal O_U)(n)$.
