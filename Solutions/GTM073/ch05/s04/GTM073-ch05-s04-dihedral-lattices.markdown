# Subgroup lattice and intermediate field lattice

**Label:** Subgroup lattice and intermediate field lattice

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch05-s04-ss04-the-galois-group-of-a-polynomial.tex#L166-L176)

Use $r=\sigma$, $s=\tau$, $u=\sqrt[4]2$, $r(u)=iu$, $r(i)=i$, $s(u)=u$, $s(i)=-i$. Put $z=r^2$ and $D=\langle r,s\rangle$. The full list of subgroups and their fixed fields is

| Subgroup | Fixed field |
|---|---|
| $D$ | $\mathbf Q$ |
| $\langle r\rangle$ | $\mathbf Q(i)$ |
| $\langle z,s\rangle$ | $\mathbf Q(\sqrt2)$ |
| $\langle z,rs\rangle$ | $\mathbf Q(i\sqrt2)$ |
| $\langle z\rangle$ | $\mathbf Q(i,\sqrt2)$ |
| $\langle s\rangle$ | $\mathbf Q(u)$ |
| $\langle rs\rangle$ | $\mathbf Q((1+i)u)$ |
| $\langle r^2s\rangle$ | $\mathbf Q(iu)$ |
| $\langle r^3s\rangle$ | $\mathbf Q((1-i)u)$ |
| $1$ | $F$ |

Indeed the five involutions are $z$ and the four reflections. An order-four subgroup is cyclic if it contains $r$ or $r^3$. Otherwise it must contain two reflections whose product is $z$, giving exactly the two listed Klein groups. This exhausts the possible subgroup orders. The group $D$ covers the three order-four groups. The cyclic group covers only $\langle z\rangle$. Each Klein group covers $\langle z\rangle$ and its two reflection subgroups, respectively those with even and odd exponents of $r$. Every order-two group covers $1$. Reversing these edges gives the field inclusions.

Direct substitution shows that each displayed subgroup fixes the indicated generators. The three quadratic fields have degree two, while $\mathbf Q(i,\sqrt2)$ has degree four. Both $u$ and $iu$ satisfy the irreducible $T^4-2$. For $w=(1\pm i)u$ one has $w^2=\pm2i\sqrt2$, so $\mathbf Q(w)$ contains $E=\mathbf Q(i\sqrt2)$. If $w\in E$, writing $w=a+bi\sqrt2$ with rational $a,b$ would give $a^2=2b^2$ from the zero real part of $w^2$, forcing $a=b=0$, impossible. Hence $[\mathbf Q(w):E]=2$. All displayed fields therefore have the required indices, proving the fixed-field equalities.
