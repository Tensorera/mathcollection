# Definition 2.9 — two-sided (1/2, 1/2)-shift

**Label:** Definition 2.9 — two-sided (1/2, 1/2)-shift

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch02-s05-spectral-isomorphism.tex#L58-L77)

For a finite subset $F\subset\mathbb Z$, set $g_F(x)=\prod_{j\in F}(-1)^{x_j}$, including $g_\varnothing=1$. Independence and the zero mean of a fair sign give $\langle g_F,g_H\rangle=\int g_{F\triangle H}\,dm$, which is one if $F=H$ and zero otherwise.

For any finite coordinate set $D$, the $2^{|D|}$ functions with $F\subseteq D$ are an orthonormal family in the $2^{|D|}$-dimensional space of functions of these coordinates. They form a basis of that space. Finite-coordinate functions are dense in the product $L^2$ because cylinder sets generate the sigma-algebra. Consequently the full family is complete.

The left shift satisfies $U_Tg_F=g_{F+1}$. Every nonempty finite subset of $\mathbb Z$ is uniquely $F_0+n$ with $\min F_0=0$ and $n=\min F$. Enumerate the countably infinitely many such $F_0$ as $F_1,F_2,\ldots$ and put $f_j=g_{F_j}$. Distinct pairs $(j,n)$ give distinct sets, so $\{1\}\cup\{U_T^nf_j:j\ge1,n\in\mathbb Z\}$ is the required orthonormal basis.
