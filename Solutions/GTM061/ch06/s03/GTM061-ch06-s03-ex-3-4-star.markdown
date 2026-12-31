# Chapter VI, §3, (3.4*) Theorem

**Label:** Chapter VI, §3, (3.4*) Theorem

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch06-s03-computations-and-examples.tex#L291)

**Status:** Solved

Use the connected universal-cover setting preceding (3.4). Trivialize $p^*G$ by transport from the chosen base lift, writing $T_y:G_0\to G(p(y))$ for the identification. For a local cochain $c$ define an ordinary cochain on the cover by

```math
\widetilde c(w)=T_{w(e_0)}^{-1}c(pw).
```

If $h$ is a deck transformation, the balancing formula $T_{hy}(g)=T_y(gh)$ from (3.4) gives $\widetilde c(hw)=\widetilde c(w)h^{-1}$. This is equivariance for the corresponding left action on $G_0$. Conversely an equivariant cochain defines $c(u)=T_{w(e_0)}\widetilde c(w)$ for any lift $w$ of $u$. The transformation formula makes the value independent of the lift. These constructions are additive inverses of one another.

They commute with coboundary. The leading vertices on faces numbered above zero agree with the original leading vertex. On the zeroth face transport from the new vertex back to the first is exactly the inverse leading-edge transport in the local coboundary formula. The common degree sign is unchanged. Thus $C^*(X;G)$ is isomorphic to $\operatorname{Hom}_{\mathbb Z\Pi}(C_*(\widetilde X),G_0)$ with the corresponding degree convention. Taking cohomology gives (3.4*).
