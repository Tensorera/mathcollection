# GTM069 — Chapter 14, §1, Lemma 1.1

**Label:** Lemma 1.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch14-s01-the-p-adic-gamma-function.tex#L13) · [Reader prompt](../../../../ConvertedLatex%28EN%29/GTM069/chapters/ch14-s01-the-p-adic-gamma-function.tex#L31)

The assertion fails for $p=2,N=2,k$ odd. For example $f(1)=-1$ and $f(5)=-15$ have different residues modulo four. Each block of $2^N$ consecutive integers contributes all odd residue classes once and no sign change. Their product is $1$ modulo two and $-1$ modulo four. For $N\ge3$ inverse pairs cancel except the four solutions of $t^2=1$, namely $\pm1,\pm(1+2^{N-1})$. Indeed one of $t-1,t+1$ has valuation one and the other must have valuation at least $N-1$. The four residues multiply to one modulo $2^N$. Thus the claimed congruence holds except precisely the stated case, and the corrected range $N\ge3$ suffices for uniform continuity and extension to $\mathbf Z_2$.
