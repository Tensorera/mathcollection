# GTM176 · Problem 8-29

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

$\odot$ denotes the Kulkarni–Nomizu product. $\frac12(g\odot g)(v,w,x,y)=\langle v,y\rangle\langle w,x\rangle-\langle v,x\rangle\langle w,y\rangle$.

If $Rm=\frac12c\thinspace g\odot g$, then for orthonormal $v,w$, $\sec(v,w)=Rm(v,w,w,v)=c$.

Conversely let $\sec\equiv c$, and let $T=Rm-\frac12c\thinspace g\odot g$, an algebraic curvature tensor. $T(v,w,w,v)=\sec(v,w)|v\wedge w|^2-c|v\wedge w|^2=0$ for all $v,w$. An algebraic curvature tensor with this property is zero: this is Proposition 8.31 (the values $T(v,w,w,v)$ determine $T$). So $Rm=\frac12c\thinspace g\odot g$.

*Consequences.* $Rc=\mathop{\mathrm{tr}}_ gRm=\frac c2\cdot2(n-1)g=(n-1)cg$ by Lemma 7.22(d); $S=\mathop{\mathrm{tr}}_ gRc=n(n-1)c$. From $\langle R(v,w)x,y\rangle=c(\langle v,y\rangle\langle w,x\rangle-\langle v,x\rangle\langle w,y\rangle)$ for all $y$: $R(v,w)x=c(\langle w,x\rangle v-\langle v,x\rangle w)$. In components $R_{ijkl}=c(g_{il}g_{jk}-g_{ik}g_{jl})$ and $R_{ij}=(n-1)cg_{ij}$. $\blacksquare$
