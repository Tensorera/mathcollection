# Chapter V, §1, verification of bilinearity from a linear transformation into the conjugate space

**Label:** Chapter V, §1, verification of bilinearity from a linear transformation into the conjugate space

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch05-bilinear-forms-cont02.tex#L66)

**Status:** Solved

Let $V$ be a left space, $W$ a right space over $\Delta$, and $R:W\to V^*$ a right-linear map. Define $g(x,y)=(yR)(x)$. Since $yR$ is a left-linear functional,

```math
 g(ax+bz,y)=a g(x,y)+b g(z,y).
```

Right linearity of $R$ and the pointwise right scalar operation on $V^*$ give

```math
 g(x,yc+wd)=((yR)c+(wR)d)(x)=g(x,y)c+g(x,w)d.
```

These are the two required linearity laws, with the factors in their prescribed order. Similarly, a left-linear map $L:V\to W^*$ defines a bilinear form by $g(x,y)=(xL)(y)$, using the right linearity of each functional $xL$.
