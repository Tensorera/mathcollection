# IV. Geometric probabilities. — straight lines in a euclidean plane

**Label:** IV. Geometric probabilities. — straight lines in a euclidean plane

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss02-geometric-probabilities.tex#L11)

**Status:** Solved

Use the double cover by signed $p$ and normal $n_\theta=(\cos\theta,\sin\theta)$, identifying $(p,\theta)$ with $(-p,\theta+\pi)$. A rotation shifts $\theta$ and a translation by $a$ adds $a\cdot n_\theta$ to $p$. Both maps have absolute Jacobian one. Invariance under rotations makes the density independent of angle almost everywhere, by averaging over rotations. Translation invariance then makes it constant in $p$ as well. Indeed by Fubini, for almost every angle the density is unchanged almost everywhere in $p$ for almost every translation vector, hence for almost every scalar shift by projecting onto the normal. Thus the density is constant almost everywhere in the two variables.

Choose $p>0$ off the null family through the origin. Then $u=n_\theta/p$ has polar radius $1/p$, so $du_1du_2=p^{-3}dp\,d\theta$ in absolute value. Therefore $d\mu=c|u|^{-3}du_1du_2$. For the transformation $x'=a+Qx$ in the hint, substitution into $u'\cdot x'=1$ gives $u=Q^Tu'/(1-a\cdot u')$. Lines 17 and 21 have the opposite translation sign. The absolute Jacobian is $|1-a\cdot u'|^{-3}=|u|^3/|u'|^3$ by the rank-one determinant formula.

For circles the radius is invariant, so any density $h(r)\,dr$ times center area is invariant. There is no unique choice up to scale when radii vary. Fixing the radius leaves the unique center-area measure up to scale.
