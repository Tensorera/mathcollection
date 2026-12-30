# GTM176 · Problem 8-2

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

**(a)** Extend $X,Y\in\mathfrak X(M)$ to $\widetilde M$. Along $M$, $YF=0$, since $Y$ is tangent to a level set of $F$; as $X$ is tangent to $M$, $X(YF)=0$ along $M$. So

```math
\widetilde\nabla^2F(X,Y)=X(YF)-(\widetilde\nabla_XY)F=-\langle\widetilde\nabla_XY,\mathop{\mathrm{grad}}F\rangle=-|\mathop{\mathrm{grad}}F|\langle\widetilde\nabla_XY,N\rangle=-|\mathop{\mathrm{grad}}F|\,h(X,Y).
```

**(b)** *The lemma.* Let $w\in V$ be a unit vector and $A(w^\perp)\subseteq w^\perp$, $Bx=Ax-\langle x,w\rangle Aw$. $Bw=0$ and $B=A$ on $w^\perp$. In an orthonormal basis $(w,e_2,\dots)$, $\mathop{\mathrm{tr}}B=0+\sum\langle Ae_i,e_i\rangle=\mathop{\mathrm{tr}}(A|_ {w^\perp})$.

$N$ is a unit vector field on a neighborhood of the given point in $\widetilde M$. Let $A:T_p\widetilde M\to T_p\widetilde M$, $Av=\widetilde\nabla_vN$. $\langle\widetilde\nabla_vN,N\rangle=\frac12v|N|^2=0$, so the whole image of $A$ is in $N_p^\perp=T_pM$; in particular $\langle AN,N\rangle=0$. So $\mathop{\mathrm{tr}}A=\mathop{\mathrm{tr}}(A|_ {T_pM})+\langle AN,N\rangle=\mathop{\mathrm{tr}}(A|_ {T_pM})$ (this also follows from the lemma). By the Weingarten equation $A|_ {T_pM}=-s$. By Problem 5-14 $\mathop{\mathrm{div}}_ {\widetilde g}N=\mathop{\mathrm{tr}}(\widetilde\nabla N)=\mathop{\mathrm{tr}}A=-\mathop{\mathrm{tr}}s=-nH$. So $H=-\frac1n\mathop{\mathrm{div}}_ {\widetilde g}\Big(\frac{\mathop{\mathrm{grad}}F}{|\mathop{\mathrm{grad}}F|}\Big)$. $\blacksquare$
