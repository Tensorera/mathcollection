# Theorem 4.7

**Label:** Theorem 4.7

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s04-remarks.tex#L10-L24) · [Lemma 4.6](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L226-L230)

Let $A_1,\ldots,A_k$ be the atoms of the finite algebra and put $q_{i,n}=E(\chi_{A_i}\mid\mathcal F_n)$ and $q_i=E(\chi_{A_i}\mid\mathcal F)$, with $\mathcal F=\bigvee_{n\ge1}\mathcal F_n$. All these functions take values in $[0,1]$ almost everywhere. By Lemma 4.6, $q_{i,n}\to q_i$ in $L^2$ for each $i$.

Define $s(t)=-t\log t$ with $s(0)=0$. This function is uniformly continuous and bounded by $1/e$ on $[0,1]$. Given $\varepsilon>0$, choose $\delta>0$ making $|s(u)-s(v)|<\varepsilon$ whenever $|u-v|<\delta$. Then

```math
\int|s(q_{i,n})-s(q_i)|\,dm\le\varepsilon+\frac{1}{e\delta^2}\|q_{i,n}-q_i\|_2^2.
```

Take the upper limit and then let $\varepsilon$ decrease to zero. Summing over the finite set of atoms gives $H(\mathcal A\mid\mathcal F_n)\to H(\mathcal A\mid\mathcal F)$. The indices denoted by $\alpha$ on line 10 represent an infinite increasing sequence. The indicator in line 15 must vary with $i$ for this argument.
