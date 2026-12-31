# 6.2.1 Poincaré's Model of the Hyperbolic Plane

**Label:** 6.2.1 — Verification of the line and shortest-curve properties

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch06-s02-ss01-poincare-s-model-of-the-hyperbolic-plane.tex#L3)

Give the open unit disc the length element $ds=2|dz|/(1-|z|^2)$ and define distance by the infimum of lengths of joining curves. For $u$ in the disc the Möbius transformation $T_u(z)=(z-u)/(1-\overline u z)$ maps the disc onto itself and takes $u$ to zero. Direct calculation gives

```math
1-|T_u(z)|^2=\frac{(1-|u|^2)(1-|z|^2)}{|1-\overline u z|^2},\qquad |T_u'(z)|=\frac{1-|u|^2}{|1-\overline u z|^2}.
```

Thus $T_u$ preserves length. It also preserves generalized circles and angles, hence the family of circles and diameters orthogonal to the boundary. The only such lines through zero are diameters: an ordinary circle through zero would have its centre distance equal to its radius, incompatible with orthogonality to the unit circle. Consequently two distinct points determine a unique line by transporting the diameter through zero and $T_u(v)$ back by $T_u^{-1}$.

For a rectifiable curve from zero to a point of modulus $r$, its radial coordinate $s$ satisfies $|ds|\le |dz|$. Its length is therefore at least $\int_0^r2\,ds/(1-s^2)=\log((1+r)/(1-r))$. The radial segment attains equality. Transporting back proves that the line segment is shortest. The positive conformal factor in the length element also explains the agreement of hyperbolic and Euclidean angles.
