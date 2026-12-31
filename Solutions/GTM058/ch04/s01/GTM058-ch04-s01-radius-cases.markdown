# Chapter IV, §1, embedded verification of the radius-of-convergence cases

**Label:** Chapter IV, §1, embedded verification of the radius-of-convergence cases

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s01-elementary-functions.tex#L28) · [Radius definition](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch04-s01-elementary-functions.tex#L15)

**Status:** Solved

**Source qualification.** The exponent in the displayed formula on line 15 is malformed. Use the explicit explanation on line 18, namely $L=\limsup_{n\to\infty}|a_n|_p^{1/n}$ and $r=1/L$, with $1/0=\infty$ and $1/\infty=0$.

For nonzero $x$ with $|x|_p>r$, choose $C$ strictly between $1/|x|_p$ and $L$, allowing $L=\infty$. Infinitely many $n$ satisfy $|a_n|_p^{1/n}>C$. Along that subsequence $|a_nx^n|_p>(C|x|_p)^n$, which tends to infinity. The terms cannot tend to zero, so the series diverges.

If $r=\infty$, then $L=0$. For any nonzero $x$, eventually $|a_n|_p^{1/n}<1/(2|x|_p)$, giving $|a_nx^n|_p<2^{-n}\to0$. At zero all positive-degree terms vanish. Completeness and the strong triangle inequality give convergence everywhere.
