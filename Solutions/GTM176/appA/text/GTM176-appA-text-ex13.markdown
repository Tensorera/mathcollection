# GTM176 · Exercise A.13

- **Statement:** [ch12-s11-tangent-vectors.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch12-s11-tangent-vectors.tex)
- **Status:** Solved

$dF_p(v)f=v(f\circ F)$ for $v\in T_pM$, $f\in C^\infty(N)$.

*$dF_p(v)$ is a derivation at $F(p)$:* $f\circ F\in C^\infty(M)$, the map is linear in $f$, and

```math
dF_p(v)(fh)=v((f\circ F)(h\circ F))=f(F(p))\,v(h\circ F)+h(F(p))\,v(f\circ F)=f(F(p))dF_p(v)h+h(F(p))dF_p(v)f .
```

*Linear in $v$:* $dF_p(av+bw)f=(av+bw)(f\circ F)=a\thinspace dF_p(v)f+b\thinspace dF_p(w)f$.

*Identity:* $d(\mathrm{Id})_ p(v)f=v(f\circ\mathrm{Id})=vf$. *Composition:* for $F:M\to N$, $G:N\to Q$, $f\in C^\infty(Q)$,

```math
d(G\circ F)_p(v)f=v(f\circ G\circ F)=dF_p(v)(f\circ G)=dG_{F(p)}(dF_p(v))f.\qquad\blacksquare
```
