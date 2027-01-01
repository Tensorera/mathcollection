# Chapter 12 · L.

**Label:** L.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L153-L159)

**Status:** Solved

The intended space is the bilateral sequence space $(\ell_p)^\#$, with indices in $\mathbb Z$. An invertible $T$ satisfies $\|Tx\|_p\ge\|x\|_p/\|T^{-1}\|$. If $T$ is bounded below by $c>0$, then $Te_n=\delta_ne_{n+1}$ gives $|\delta_n|\ge c$ for every integer $n$. Conversely given this weight bound, define $(Ry)_n=y_{n+1}/\delta_n$. Summing powers or taking suprema gives $\|Ry\|_p\le c^{-1}\|y\|_p$. Coordinate substitution gives $RT=TR=I$, so $R=T^{-1}$. This proves all three conditions equivalent.

Iteration yields $(T^{-m}y)_n=y_{n+m}/(\delta_n\delta_{n+1}\cdots\delta_{n+m-1})$. Translation of integer indices preserves the sequence norm. The norm is therefore at most the supremum of the absolute reciprocal products, and testing $y=e_{n+m}$ gives the corresponding reciprocal product as an output norm for each $n$. Consequently $\|T^{-m}\|=\sup_{n\in\mathbb Z}1/|\delta_n\delta_{n+1}\cdots\delta_{n+m-1}|$ for every positive $m$ and every stated $p$.
