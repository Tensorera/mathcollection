# Section 9.4, Dual coalgebra module verification

**Label:** Section 9.4, Dual coalgebra module verification

**Source:** [Irreducible Representations of Abelian Group Schemes, line 8](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch09-s04-irreducible-representations-of-abelian-group-schemes.tex#L8)

**Status:** Solved

Let $C$ be the finite-dimensional coefficient coalgebra of the representation $\rho:V\to V\otimes C$. Give $C^D$ convolution multiplication $(fg)(c)=(f\otimes g)\Delta c$ and define $f\cdot v=(1\otimes f)\rho(v)$. For $f,g\in C^D$, coassociativity gives

```math
\begin{aligned}
f\cdot(g\cdot v)&=(1\otimes f\otimes g)(\rho\otimes1)\rho(v)\\
&=(1\otimes f\otimes g)(1\otimes\Delta)\rho(v)=(fg)\cdot v.
\end{aligned}
```

The counit is the convolution unit and acts as the identity by the counit axiom. Bilinearity is immediate from the defining formula. Thus this is a left module structure.

For a basis $c_i$ of $C$ with dual basis $f_i$ we have $\rho(v)=\sum_i(f_i\cdot v)\otimes c_i$. Hence a subspace stable under $C^D$ is a subcomodule. The converse follows by applying $1\otimes f$ to its coaction. This proves the irreducibility transfer used in the proof.
