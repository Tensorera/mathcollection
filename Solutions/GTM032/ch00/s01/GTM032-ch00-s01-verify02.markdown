# Introduction, §1 — Verification that $S$ is a homomorphism

**Label:** Introduction, §1, verification that S is a homomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch01-extension-of-homomorphisms.tex#L23)

**Status:** Solved

Define $S(a/b)=s(a)/s(b)$. All denominators are nonzero by hypothesis. Equality $a/b=c/d$ gives $ad=bc$, so applying $s$ and dividing by $s(b)s(d)$ proves independence of representatives. Now

```math
S(a/b+c/d)=\frac{s(a)s(d)+s(b)s(c)}{s(b)s(d)}=S(a/b)+S(c/d),
```

and $S(ac/bd)=s(a)s(c)/(s(b)s(d))=S(a/b)S(c/d)$. Finally $S(1/1)=1$ and $S(a/1)=s(a)$.
