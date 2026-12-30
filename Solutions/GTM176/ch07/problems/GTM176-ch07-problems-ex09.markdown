# GTM176 · Problem 7-9

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

The Kulkarni–Nomizu product (denoted here by $\odot$) is $(h\odot k)_ {ijlm}=h_{im}k_{jl}+h_{jl}k_{im}-h_{il}k_{jm}-h_{jm}k_{il}$.

**(e)** Here $\langle T,h\odot g\rangle=T^{ijlm}(h_{im}g_{jl}+h_{jl}g_{im}-h_{il}g_{jm}-h_{jm}g_{il})$. By definition $(\mathop{\mathrm{tr}}_ gT)_ {jl}=g^{im}T_{ijlm}$, so the second term is $h_{jl}(\mathop{\mathrm{tr}}_ gT)^{jl}=\langle\mathop{\mathrm{tr}}_ gT,h\rangle$. By the symmetries of an algebraic curvature tensor, $T^{ijlm}=T^{jiml}$, so the first term equals the second. $T^{ijlm}=-T^{jilm}$, so $-T^{ijlm}h_{il}g_{jm}=T^{jilm}h_{il}g_{jm}=\langle\mathop{\mathrm{tr}}_ gT,h\rangle$; and $T^{ijlm}=-T^{ijml}$ gives $-T^{ijlm}h_{jm}g_{il}=T^{ijml}h_{jm}g_{il}=\langle\mathop{\mathrm{tr}}_ gT,h\rangle$. The sum is $4\langle\mathop{\mathrm{tr}}_ gT,h\rangle$.

**(f)** Apply (e) with $T=g\odot h=h\odot g$, an algebraic curvature tensor by (a), and use (c):

```math
|g\odot h|^2=4\langle\mathop{\mathrm{tr}}_g(h\odot g),h\rangle=4\langle(n-2)h+(\mathop{\mathrm{tr}}_gh)g,h\rangle=4(n-2)|h|^2+4(\mathop{\mathrm{tr}}_gh)^2,
```

since $\langle g,h\rangle=\mathop{\mathrm{tr}}_ gh$. $\blacksquare$
