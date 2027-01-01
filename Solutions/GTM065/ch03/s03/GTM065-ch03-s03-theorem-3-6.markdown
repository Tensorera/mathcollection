# Theorem 3.6(a)–(d)

**Label:** Theorem 3.6(a)–(d)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s03-chern-classes-of-differentiable-vector-bundles.tex#L314)

(a) Use the pulled-back local frames on $Y$. Pulling back the connection transformation law gives the required transformation law for $\varphi^*\theta$, since pullback commutes with $d$ and products. Its curvature is $\varphi^*\Theta$, so the determinant defining the Chern form pulls back as well. Hence $c(\varphi^*E)=\varphi^*c(E)$.

(b) On $E\oplus E'$ define $D^{\oplus}(s,s')=(Ds,D's')$. This obeys the Leibniz rule and has block diagonal connection and curvature matrices in adapted frames. The determinant of the block diagonal matrix $I+i\Theta^{\oplus}/(2\pi)$ is the product of the two determinants. Passing to cohomology gives $c(E\oplus E')=c(E)c(E')$.

(c) For an isomorphism $a:E\to E'$ transport $D$ by $D'=aDa^{-1}$, extending $a$ on the bundle factor of forms. Its curvature is $a\Theta a^{-1}$. Conjugation invariance gives identical Chern forms and thus identical classes.

(d) Define the dual connection by $(D^*\lambda)(s)=d(\lambda(s))-\lambda(Ds)$. Its matrix in the dual frame is $-\theta^t$. Reversing the one-form factors contributes a minus sign under transposition, so its curvature is $-\Theta^t$. Homogeneity and transpose invariance give $c_j(E^*)=(-1)^jc_j(E)$, including $j=0$.
