# Remark after Definition 4.8

**Label:** Remark after Definition 4.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L208-L220)

Let $q_i=E(\chi_{A_i}\mid\mathcal F)$. Positivity and preservation of constants give $0\le q_i\le1$ almost everywhere, and linearity gives $\sum_iq_i=1$ almost everywhere. Since there are only finitely many indices, all these assertions hold on a common conull set.

Put $s(t)=-t\log t$ for $0<t\le1$ and $s(0)=0$. Its derivative is $-1-\log t$ and its second derivative is $-1/t$, so the maximum is $s(e^{-1})=1/e$. Consequently $0\le\sum_i s(q_i)\le k/e$ almost everywhere. Integrating gives finite conditional entropy. In fact the probability-vector bound yields the sharper estimate $H(\mathcal A\mid\mathcal F)\le\log k$.

Line 217 prints $ke$ for $k\max s$. The exact product is $k/e$. The displayed finiteness conclusion remains valid.
