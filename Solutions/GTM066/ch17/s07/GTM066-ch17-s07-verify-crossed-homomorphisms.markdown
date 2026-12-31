# Section 17.7, Crossed homomorphism equivalence verification

**Label:** Section 17.7, Crossed homomorphism equivalence verification

**Source:** [Finite Galois Extensions, line 16](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch17-s07-finite-galois-extensions.tex#L16)

**Status:** Solved

Let $\Gamma$ act on $F$ by group automorphisms. For a crossed homomorphism $f$ and $c\in F$ set $f_c(\sigma)=cf(\sigma)\sigma(c)^{-1}$. Then

```math
\begin{aligned}
f_c(\sigma)\,\sigma(f_c(\tau))
&=cf(\sigma)\sigma(c)^{-1}\sigma(c)\sigma(f(\tau))\sigma\tau(c)^{-1}\\
&=cf(\sigma\tau)\sigma\tau(c)^{-1}=f_c(\sigma\tau).
\end{aligned}
```

Thus each transform is a crossed homomorphism. We have $f_1=f$ and $(f_c)_d=f_{dc}$, so transformation by $c^{-1}$ reverses transformation by $c$, and successive transformations combine into one. This proves the three properties of an equivalence relation. Under the finite Galois tensor identification $a\otimes b\mapsto(\sigma(a)b)_\sigma$, the two images of $c$ are the constant function $c$ and the function $\sigma\mapsto\sigma(c)$. Hence the relation is exactly the descent equivalence of Section 17.6.
