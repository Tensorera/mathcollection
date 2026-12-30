# GTM176 · Problem 8-10

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** in (d) a 1-dimensional factor has no sectional curvature; there the number $c_i$ is to be read as $0$ (e.g. $\mathbb R\times\mathbb R^2$ is flat with $n_1=1$, $c_2=0$)

**(a)** By Problem 5-7(a) a curve $(\gamma_1,\gamma_2)$ is a geodesic if and only if both components are. The submanifold $M_1\times\lbrace p_2\rbrace$ with the induced metric is isometric to $M_1$, and its geodesics are $(\gamma_1(t),p_2)$ with geodesics $\gamma_1$ of $M_1$. These are geodesics of $M_1\times M_2$. So $M_1\times\lbrace p_2\rbrace$ is totally geodesic; the same for the other factor.

**(b)** By Problem 7-6, $Rm(v_1,v_2,v_2,v_1)=Rm_1(v_1,0,0,v_1)+Rm_2(0,v_2,v_2,0)=0$.

**(c)** Let $\Pi$ be spanned by $v=(v_1,v_2)$, $w=(w_1,w_2)$. $Rm(v,w,w,v)=Rm_1(v_1,w_1,w_1,v_1)+Rm_2(v_2,w_2,w_2,v_2)$. Each term is a sectional curvature times $|v_i\wedge w_i|^2\ge0$ (or $0$ if $v_i,w_i$ are dependent). So if both $\sec_i\ge0$, the sum is $\ge0$, and if both $\sec_i\le0$, it is $\le0$.

**(d)** By Proposition 8.36 $Rc_i=(n_i-1)c_ig_i$, so $Rc=(n_1-1)c_1\pi_1^\ast g_1+(n_2-1)c_2\pi_2^\ast g_2$. This is $\lambda(\pi_1^\ast g_1+\pi_2^\ast g_2)$ with a constant $\lambda$ if and only if $(n_1-1)c_1=(n_2-1)c_2$.

If $n_1=n_2=1$, $M$ is a 2-manifold with the product metric, which is flat by (b); if $c_1=c_2=0$, $Rm=0$. So in these cases the sectional curvature is constant ($0$). Conversely suppose $M$ has constant sectional curvature. By (b) the constant is $0$, so $Rm=0$, $Rm_1=Rm_2=0$, and $c_i=0$ for each $i$ with $n_i\ge2$. $\blacksquare$
