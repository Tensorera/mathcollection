# Theorem 8.2 (c), unnumbered proof prompt, line 83

[Source and theorem](../../../../ConvertedLatex%28EN%29/GTM006/chapters/ch08-s02-the-semi-nuclei.tex#L45-L108)

**Status:** Solved

A homology with centre $(0)$ and axis $[0]$ preserves each horizontal line and fixes its intercept on the vertical axis. It preserves the ideal line through its centre and fixes $(\infty)$, so its affine map is $(x,y)\mapsto(g(x),y)$ with $g$ a permutation fixing zero. Write $f$ for its permutation of ordinary directions. Then $[m,k]$ maps to $[f(m),k]$, and incidence gives $f(m)g(x)=mx$ for all $m,x$.

Take $a=g^{-1}(1)$ and $b=f^{-1}(1)$. Substituting $x=a$ and $m=b$ gives $f(m)=ma$, $g(x)=bx$. Thus $(ma)(bx)=mx$. In particular $a(bx)=x$ for every $x$, so $L_b=L_a^{-1}$. Substituting $x=ay$ gives $(ma)y=m(ay)$, exactly $a\in N_m^*$. Its inverse within that skewfield is $b$.

Conversely each $a\in N_m^*$ gives $f(m)=ma$ and $g(x)=a^{-1}x$. Then $(ma)(a^{-1}x)=m(a(a^{-1}x))=mx$ by the middle nucleus identities. These permutations, together with the forced line images, preserve all incidences and give the required homology. Its parameter is recovered from $f(1)$, and applying the maps for $a$ followed by $c$ sends a slope $m$ to $(ma)c=m(ac)$. Thus with the book's right-action convention the parameter map identifies the group with $N_m^*$.
