# 16.2.3(2)

**Label:** 16.2.3(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s02-operators-commuting-with-translations-and-convolutions-m-operators.tex#L56)

Put $u_n=Ue_n$. Commutation and linearity give $T_au_n=e^{-ina}u_n$ for all $a$. Taking the $k$th Fourier coefficient gives $(e^{-ika}-e^{-ina})\widehat u_n(k)=0$. If $k\ne n$, choose $a=\pi/(k-n)$ to make the factor nonzero. Hence only the $n$th coefficient can survive. With $\phi(n)=\widehat u_n(n)$, uniqueness yields $u_n=\phi(n)e_n$.

Linearity now gives $Ut=\sum_n\widehat t(n)\phi(n)e_n$ for every polynomial $t$. This formula uses only finite sums. Extending it to an arbitrary $f$ by approximation would require a suitable approximation property and continuity of $U$, neither of which is assumed here.
