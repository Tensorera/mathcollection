# §3. Verification of the tensor slant boundary formula

**Label:** §3. Verification of the tensor slant boundary formula

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch08-s03-an-overall-view-of-the-various-products.tex#L120-L141)

Write $S_u(a\otimes b)=(-1)^{pi}a\otimes u(b)$ for $|a|=i$, $|u|=p$, suppressing the unchanged final coefficient. The first factor of the source Hom must be $C_p(Y)$, since $u$ evaluates chains.

The $\partial a$ term of $(-1)^pS_u\partial(a\otimes b)$ has coefficient $(-1)^{p+p(i-1)}=(-1)^{pi}$, exactly that of $\partial S_u$. Its other term is $(-1)^{p+i+pi}a\otimes u(\partial b)$. Thus with $d_0u=u\partial$ the precise identity is $\partial S_u=(-1)^{p+1}S_{d_0u}+(-1)^pS_u\partial$.

**Source defect.** The plus-sign formula at line 135 requires $\delta u=(-1)^{p+1}u\partial$. Line 141 instead specifies $(-1)^pu\partial$, which makes the first term of line 135 negative. For instance take $p=i=0$, a point chain $a$, an interval $b$, and a zero-cochain taking values $0,1$ at its endpoints. The printed right side gives twice $a$ over the integers while the left side vanishes.
