# 11.4.18 (factorization verification)

**Label:** 11.4.18 (factorization verification)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-banach-algebras-and-their-applications.tex#L660-L688)

Take $B=L^1(\mathbb T)$ with normalized Haar measure, and $L=C(\mathbb T)$ or $L^p(\mathbb T)$ for $1\leq p<\infty$. Let $x\cdot f=x*f$. Bilinearity and associativity give (a) and (b), and Young's inequality gives (c) with $c=1$. For (d) use the Fejér kernels $K_N$, which have $L^1$ norm one. Translation continuity and concentration of $K_N$ at zero give

```math
\|K_N*f-f\|_L\leq\int K_N(t)\|T_tf-f\|_L\,dm(t)\longrightarrow0.
```

The same holds in $B$ for every $x_j$. One sufficiently large $N$ works for the finite list, so $d=1$. Hewitt gives $f=x*g$ with $\|x\|_1\leq1$, $\|g-f\|_L\leq\varepsilon$ and $g\in\overline{L^1*f}$. This closure equals the closed translate span by approximation of convolution by translates and of translates by translated Fejér kernels. For $C^k$ the argument also works by applying the approximation to each derivative. More generally it works on any Banach convolution module with isometric strongly continuous translations and the same integral action.

In detail, the integral action is $x*f=\int x(t)T_t f\,dm(t)$. Replacing $T_t f$ on each arc of a finite partition by its value at a sample point costs at most $\|x\|_1$ times the maximum oscillation of the orbit on the arcs, tending to zero with the mesh. Conversely $(T_t K_N)*f\to T_t f$. Consequently $g\in\overline{\mathbf V}_f$ in the notation of 11.1, and $f=x*g$ gives the reverse inclusion of closed translate spans. In particular the factors $g$ and $f$ have identical Fourier zero sets, by continuity of coefficient evaluation and the convolution formula. The proof works unchanged inside any closed translation-invariant subspace.

Thus $L^1*L=L$ as sets of single products. Moreover
```math
\inf_{x*g=f}\|x\|_1\|g\|_L=\|f\|_L
```
by (c), (g) and (h), including $f=0$. This covers the uses of 7.5.1 in 15.3.4 ($L=L^1$) and Section 15.5, equation (15.5.5) and the step following it ($L=L^{p'}$ with finite $p'$). For the latter application an $L^\infty$ extension of the second factor's Fourier data yields a continuous extension after convolution with $x$, since translations of $x$ are continuous in $L^1$. In fact $L^1*L^\infty=C$ as classes modulo null sets, by this inclusion and the factorization for $C$.

Even a compact family $F\subset L$ admits a common first factor. Apply Hewitt to $C(F,L)$ with pointwise module action and the inclusion map $u\mapsto u$. The operator norm bound gives continuity of the action on sections, and convergence of $K_N*u$ is uniform on $F$ by a finite net and contractivity. Evaluation gives $u=x*g_u$ with $g_u$ continuous in $u$, uniformly within $\varepsilon$ of $u$ and in its closed translate span by (f). For a null sequence include zero in $F$ to obtain $g_u\to0$ since $g_0=0$.

The remark after Exercise 13.20 also cites 7.5.3 concerning strict inclusion for $1<p<\infty$. Indeed Young's inequality gives $L^p*L^p\subset L^{p/(2-p)}$ for $1<p<2$, and Cauchy–Schwarz gives inclusion in $L^\infty$ for $2\le p<\infty$. Both target spaces are strictly smaller than $L^p$, as witnessed near zero by $|t|^{-\alpha}$ with $\max(0,2/p-1)<\alpha<1/p$. At $p=\infty$ the product lies in $C$ by the preceding continuity argument, excluding the indicator of a semicircle.

**[Volume I, §7.5](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch07-s05-application-to-factorization-problems.tex#L6-L122).** The argument above proves 7.5.1, the $L^\infty$ exception in 7.5.2 and the strict inclusions in 7.5.3. In particular every finite $C^k$ with the sum of the uniform norms of derivatives through order $k$ has isometric strongly continuous translations by uniform continuity of each derivative. For a homogeneous Banach space as in 6.1.2 these translation properties hold by definition. Its continuous inclusion into $L^1$ identifies the Banach-space integral above with ordinary convolution by Fubini, since $\int |x(t)|\|T_t f\|_1\,dm(t)<\infty$. Thus associativity follows in $L^1$ and the integral triangle inequality gives (c) in the homogeneous norm.

**7.5.4(1)–(2).** The bound (h) alone does not ensure positivity or unit mass. We refine the Banach algebra argument using positive approximate identities. For a nonempty compact $F\subset L$ take $M=C(F,L)$ as above, $v(u)=u$ and $\delta>0$. Adjoin the convolution identity $e$ (unit point mass at zero) to $B$, with norm $\|ae+b\|=|a|+\|b\|_1$ for $b\in B$, letting $e$ act as the identity on $M$. Young's inequality and completeness of the direct sum give a unital Banach algebra with contractive action. Put $q_N=(3e+K_N)/4$. Since $\|e-q_N\|\le1/2$, the Neumann series gives $\|q_N^{-1}\|\le2$.

Start with $P_0=e$, $v_0=v$. At step $j\ge1$ write $P_{j-1}=ae+b$ and choose $N$ so large that
```math
\|K_N*b-b\|_1<2^{-j},\qquad
\|K_N\cdot v_{j-1}-v_{j-1}\|_M<\delta 2^{-j}.
```
The second estimate follows by uniform approximation on the compact image $v_{j-1}(F)$. Set $P_j=P_{j-1}q_N$ and $v_j=q_N^{-1}\cdot v_{j-1}$. Then $P_j\cdot v_j=v$ and
```math
\|v_j-v_{j-1}\|_M
\le 2\|(e-q_N)\cdot v_{j-1}\|_M<\delta 2^{-j}/2.
```
Each $P_j$ is a probability measure with point mass $(3/4)^j e$ and a nonnegative $L^1$ density for the remainder, by expanding the product. Hence $a=(3/4)^{j-1}$ and
```math
\|P_j-P_{j-1}\|\le (2a+\|K_N*b-b\|_1)/4.
```
Both increment bounds are summable. The scalar part tends to zero, so $P_j\to h\in L^1$ with $h\ge0$ and integral one by norm convergence of the densities. For $w=\lim v_j$ we obtain $h\cdot w=v$ by continuity and $\|w-v\|_M\le\delta/2<\delta$. Each $w(u)$ belongs to the closed translate span of $u$ since every $v_j(u)$ is obtained by the unitized action on $u$. Taking $F=\{f\}$ gives (7.5.10)–(7.5.11).

If $E_1\subset\bigcup_{i\ge1} A_i$ with each $A_i$ compact in $L$, omit empty pieces and put
```math
s_i=\frac{2^{-i}}{1+\sup_{u\in A_i}\|u\|_L},\qquad
F=\{0\}\cup\bigcup_i s_i A_i.
```
Every neighborhood of zero contains all but finitely many compact pieces, so $F$ is compact. For $f\in A_i$ take $g=s_i^{-1}w(s_i f)$. Then $f=h*g$ with the same probability density for the entire family.

**7.5.4(3).** Write $m(u)=\int u\,dm$. For $f\in C^1$, factor $f'=u*h$ by 7.5.1 with $u\in C$, $h\in L^1$. Replacing $h$ by $h-m(h)$ leaves this convolution unchanged because $m(u)m(h)=m(f')=0$. The resulting mean-zero function has a periodic absolutely continuous primitive $H$ by integration in the angular variable. Choose its constant so $m(H)=m(f)$ and set $U=u-m(u)+1$. For any continuous $U$ and periodic absolutely continuous $H$,
```math
(U*H)(t)-(U*H)(0)=\int_0^t (U*H')(s)\,ds
```
by absolute continuity and Fubini, since $\|U\|_\infty |H'(s-y)|$ is integrable over any bounded $s$ interval times the circle in $y$. Thus $U*H\in C^1$ since $U*H'$ is continuous. For our choices its derivative is $f'$ because $m(H')=0$, and its mean is $m(f)$ because $m(U)=1$. Hence $U*H=f$, proving both inclusions in (7.5.12).

**Smooth endpoint of 7.5.2.** For $f\in C^\infty$, repeated integration by parts gives $|\widehat f(n)|=O((1+|n|)^{-r})$ for every integer $r\ge0$. Set $a_n=|\widehat f(n)|^{1/2}$ and $b_n=\widehat f(n)/a_n$ if $a_n>0$, with $b_n=0$ otherwise. Both sequences decay faster than any power (use exponent $2r$), so their Fourier series and all differentiated series converge absolutely and uniformly. They define smooth functions whose convolution equals $f$ by multiplication of coefficients and Fejér convergence. The reverse inclusion follows from the finite $C^k$ inclusions for every $k$.
