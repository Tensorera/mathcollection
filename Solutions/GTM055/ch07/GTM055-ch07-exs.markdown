# Chapter 7 · S.

**Label:** S.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L157-L173) · [Dominated convergence theorem](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L568-L578)

**Status:** Solved

**(i)** Without a lower bound the inequality fails. For counting measure on $\mathbb N$, take $f_n=-\chi_{\{n\}}$. The pointwise limit is zero, whereas every integral is $-1$. Thus the proposed lower-limit inequality would say $0\le-1$.

With the common integrable lower bound $\varphi$, discard the countable union of the exceptional null sets and put $h_n=f_n-\varphi\ge0$ there, assigning zero on that exceptional set. For $g_n=\inf_{k\ge n}h_k$, one has $0\le g_n\le h_n$ and $g_n\uparrow\liminf h_n$. Monotone convergence gives

```math
\int\liminf h_n\,d\mu=\lim_n\int g_n\,d\mu\le\lim_n\inf_{k\ge n}\int h_k\,d\mu=\liminf_n\int h_n\,d\mu.
```

Adding the finite number $\int\varphi\,d\mu$ proves the stated inequality, allowing an infinite positive part on the left. The assertion that the inferior limit is always integrable is false as printed. On a singleton of mass one take $f_n=n$ and $\varphi=0$. Every $f_n$ is integrable but the inferior limit is $+\infty$. Even a finite-valued limit need not be integrable, as shown by $f_n=\chi_{\{1,\ldots,n\}}$ on counting measure on $\mathbb N$. The integrability conclusion is valid if $\liminf_n\int f_n\,d\mu<\infty$, since the negative part is already dominated by $\varphi^-$.

**(ii)** The two bounds give $|f_n|\le|\varphi|+|\Phi|$ almost everywhere. The liminf and limsup obey the same bound and are measurable, hence integrable. Apply the inequality of (i) to $f_n$ and to $-f_n$, the latter with lower bound $-\Phi$. Using $\liminf(-f_n)=-\limsup f_n$ gives

```math
\int\liminf f_n\,d\mu\le\liminf_n\int f_n\,d\mu\le\limsup_n\int f_n\,d\mu\le\int\limsup f_n\,d\mu.
```

For dominated convergence of complex functions assume $f_n\to f$ almost everywhere and $|f_n|\le g$ almost everywhere for integrable $g$. Choose a common full-measure set for these conditions. The limit is measurable in the almost-everywhere sense and $|f|\le g$, so it is integrable. Apply the two-sided result to the real functions $u_n=|f_n-f|$, bounded between zero and $2g$ and converging almost everywhere to zero. The outside integrals in the chain vanish, so $\int|f_n-f|\,d\mu\to0$. Finally $|\int f_n\,d\mu-\int f\,d\mu|\le\int|f_n-f|\,d\mu$ proves convergence of the integrals.
