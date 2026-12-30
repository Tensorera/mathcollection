# GTM060 · App. 1 C, 3

- **Statement:** [back01-ss03-c-the-riemannian-curvature-of-a-surface.tex](../../../../ConvertedLatex%28EN%29/GTM060/chapters/back01-ss03-c-the-riemannian-curvature-of-a-surface.tex)
- **Status:** Solved

Let $\mathbf e_1,\mathbf e_2$ be an orthonormal frame of tangent vectors and $\mathbf n$ the unit normal. The covariant derivative on the surface is the tangential component of the derivative in space, so (Problem 2 of subsection B) $\theta=\langle d\mathbf e_1,\mathbf e_2\rangle$ and $\Omega=-d\theta$. Put $a=\langle d\mathbf e_1,\mathbf n\rangle$, $b=\langle d\mathbf e_2,\mathbf n\rangle$. Then

```math
d\mathbf e_1=\theta\,\mathbf e_2+a\,\mathbf n,\qquad d\mathbf e_2=-\theta\,\mathbf e_1+b\,\mathbf n .
```

Differentiate $\theta=\sum_id(\mathbf e_1)_ i(\mathbf e_2)_ i$ (components in space): $d\theta=-\sum_id(\mathbf e_1)_ i\wedge d(\mathbf e_2)_ i=-\langle d\mathbf e_1\wedge d\mathbf e_2\rangle$. In this product only the components along $\mathbf n$ are common, so $d\theta=-a\wedge b$ and

```math
\Omega=a\wedge b .
```

Now $a(\xi)=-\langle\mathbf e_1,d\mathbf n(\xi)\rangle$, $b(\xi)=-\langle\mathbf e_2,d\mathbf n(\xi)\rangle$, by differentiating $\langle\mathbf e_i,\mathbf n\rangle=0$. At a given point choose $\mathbf e_1,\mathbf e_2$ along the principal directions, where $d\mathbf n(\mathbf e_i)=-k_i\mathbf e_i$ (Rodrigues' formula), $|k_i|=1/R_i$, and $k_1,k_2$ have the same sign if the centres of curvature are on the same side and opposite signs otherwise. Then $a(\mathbf e_1)=k_1$, $a(\mathbf e_2)=0$, $b(\mathbf e_1)=0$, $b(\mathbf e_2)=k_2$, and

```math
K=\Omega(\mathbf e_1,\mathbf e_2)=k_1k_2=\pm\frac1{R_1R_2}.
```

(It was used that the covariant derivative of the induced metric is the tangential part of the ordinary derivative: it is linear, satisfies the product rule and has the properties 3 and 4 of Problem 1 in subsection G, which determine it.) $\blacksquare$
