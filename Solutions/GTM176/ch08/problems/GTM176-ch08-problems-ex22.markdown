# GTM176 · Problem 8-22

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Let $n\ge2$, $v\in T_pM$ a unit vector, $V=v^\perp\subseteq T_pM$, $\dim V=n-1$. $S_v^\perp$ is the unit sphere of $V$. For $w\in S_v^\perp$, $\sec(v,w)=Rm(v,w,w,v)=\langle Aw,w\rangle$, where $A:V\to V$ is the endomorphism with $\langle Aw,w'\rangle=Rm(v,w,w',v)$. By Problem 8-21 for $V\cong\mathbb R^{n-1}$

```math
\int_{S_v^\perp}\sec(v,w)dV_{\widehat g}=\frac1{n-1}(\mathop{\mathrm{tr}}A)\mathop{\mathrm{Vol}}(\mathbb S^{n-2}).
```

For an orthonormal basis $(b_2,\dots,b_n)$ of $V$, $\mathop{\mathrm{tr}}A=\sum_{i\ge2}Rm(v,b_i,b_i,v)=\sum_{i\geq2}\sec(v,b_i)=Rc_p(v,v)$ (Proposition 8.32). $\blacksquare$
