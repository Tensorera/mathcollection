# GTM176 · Problem 10-1

- **Statement:** [ch10-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-ex01-problems.tex)
- **Status:** Solved

Let $v,w\in\mathbb R^n\cong T_pM$, $\gamma(t)=(tv^1,\dots,tv^n)$ and $J(t)=tw^i\partial_i|_ {\gamma(t)}$. By Lemma 10.9 (or Proposition 10.10) $J$ is the Jacobi field with $J(0)=0$, $D_tJ(0)=w$. Let $f(t)=|J(t)|^2=t^2g_{ij}(tv)w^iw^j$.

*Derivatives of $f$ from the Jacobi equation.* Write $J'=D_tJ$ etc. $J''=-R(J,\gamma')\gamma'$, so $J''(0)=0$. $J'''=-(\nabla_{\gamma'}R)(J,\gamma')\gamma'-R(J',\gamma')\gamma'$, so $J'''(0)=-R(w,v)v$. So

```math
f(0)=f'(0)=0,\quad f''(0)=2|w|^2,\quad f'''(0)=6\langle J'',J'\rangle+2\langle J''',J\rangle=0,
```

```math
f''''(0)=2\langle J'''',J\rangle+8\langle J''',J'\rangle+6|J''|^2=-8\langle R(w,v)v,w\rangle=-8Rm(w,v,v,w).
```

So $f(t)=t^2|w|^2-\frac13t^4Rm(w,v,v,w)+O(t^5)$, and

```math
g_{ij}(tv)w^iw^j=\delta_{ij}w^iw^j-\tfrac13t^2R_{iklj}(p)w^iv^kv^lw^j+O(t^3).
```

*Conclusion.* Let $g_{ij}(x)=a_{ij}+b_{ij}(x)+c_{ij}(x)+O(|x|^3)$ be the Taylor series, with $b$ linear and $c$ quadratic in $x$. Comparing coefficients of powers of $t$ with $x=tv$, for all $v,w$: $a_{ij}w^iw^j=|w|^2$, $b_{ij}(v)w^iw^j=0$, $c_{ij}(v)w^iw^j=-\frac13R_{iklj}v^kv^lw^iw^j$. The matrices $a,b,c$ are symmetric, and so is $\sum_{k,l}R_{iklj}v^kv^l$, since $R_{jkli}=R_{lijk}=R_{ilkj}$. So by polarization $c_{ij}(x)=-\frac13\sum R_{iklj}(p)x^kx^l$. $\blacksquare$
