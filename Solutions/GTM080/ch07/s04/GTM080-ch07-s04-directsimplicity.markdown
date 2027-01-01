# 7.4.4(i) — direct proof without Burnside's theorem

**Label:** 7.4.4(i) — direct proof without Burnside's theorem

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch07-s06-simplicity-of-the-mathieu-groups.tex#L12-L24)

Let $G=M_{11}$ and suppose $1<N<G$ is normal. Exercise 7.2.15 makes $N$ 3-transitive, so $11\cdot10\cdot9$ divides $|N|$. Since $|G|=11\cdot10\cdot9\cdot8$, the index $[G:N]$ divides eight.

Take $P\in\operatorname{Syl}_{11}(N)$, which is also Sylow in $G$. Its generator is an 11-cycle, so $C_G(P)=P$. The quotient $N_G(P)/P$ embeds in $\operatorname{Aut}(P)$ of order ten. If the normalizer had even order it would contain an involution. Such an involution acts by inversion on $P$ because its centralizer is $P$, and fixes some point because the degree is odd. Labeling the other points by powers of the 11-cycle shows the involution is a product of five transpositions. This is impossible since the generators of $M_{11}$ are even. Thus $|N_G(P):P|$ divides five.

The Frattini argument gives $G=NN_G(P)$ and $P\le N$. Hence $[G:N]$ divides five as well as eight. It equals one, a contradiction. This proves simplicity directly.
