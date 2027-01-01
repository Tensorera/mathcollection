# 16.4.5(3) (realization of monotone Fourier coefficients)

**Label:** 16.4.5(3) (realization of monotone Fourier coefficients)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s04-multipliers-of-type-l-p-l-q.tex#L158)

Let $1\leq p<\infty$, $a_n\downarrow0$, and $\sum_n n^{p-2}a_n^p<\infty$. Consider the even cosine series $2\sum_{n\geq1}a_n\cos(nx)$ and the odd series $2i\sum_{n\geq1}a_n\sin(nx)$. For $1<p<\infty$, the monotone-coefficient criterion of 7.3.4–7.3.5 gives $L^p$ convergence to functions with the asserted coefficients. One can see the relevant bound by splitting at $N=\lfloor1/|x|\rfloor$. The head is bounded by $2\sum_{n\leq N}a_n$ and the tail by $C a_{N+1}/|x|$ using summation by parts. Integration on $1/(N+1)<|x|\leq1/N$ and the weighted Hardy inequality $\sum_N N^{-2}(\sum_{n\leq N}a_n)^p\leq C_p\sum_n n^{p-2}a_n^p$ give the claim, with the bound uniform in the truncation.

At $p=1$, the condition is $\sum_n a_n/n<\infty$. For the head, interchange sums to obtain $\sum_NN^{-2}\sum_{n\leq N}a_n\leq C\sum_n a_n/n$. The same splitting bounds the integrated tail by $C\sum_n a_n/n$. These estimates give an integrable majorant for partial sums, and Dirichlet convergence away from zero and dominated convergence identify the Fourier coefficients in both cases. The displayed series criterion uses finite $p$, as powers with exponent $\infty$ are undefined.
