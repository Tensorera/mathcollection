# Theorem 2(ii).

**Label:** Theorem 2(ii).

[Source](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch06-s03-euclidean-quadrics.tex#L218) · [Statement](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch06-s03-euclidean-quadrics.tex#L208) · [Theorem 1](../../../../ConvertedLatex%28EN%29/GTM049/chapters/ch06-s03-euclidean-quadrics.tex#L109)

**Status:** Solved

First suppose $\tau$ is nondegenerate. Since $H$ is a hyperplane, $H^{\perp_\tau}$ is a line. By hypothesis it lies in $H$. Choose a $\sigma$-unit generator $a_1$ and put $K=H\cap a_1^{\perp_\sigma}$, taking the latter complement inside $H$. Then $H=\mathbf Ra_1\oplus K$.

The restriction of $\tau$ to $K$ is nondegenerate. Indeed, a vector in its radical is also orthogonal to $a_1$, so belongs to $H^{\perp_\tau}\cap K=0$. By Theorem 1 choose a $\sigma$-orthonormal, $\tau$-orthogonal basis $a_2,\ldots,a_n$ of $K$.

Starting with the prescribed affine origin representative $c$, choose $k\in K$ such that $b=c+k$ satisfies $\tau(b,K)=0$. This is possible by nondegeneracy on $K$. We have $\tau(b,a_1)\ne0$, for otherwise $a_1$ would be orthogonal to $H+\mathbf Rb=V$. Set

$$c'=b-\frac{\tau(b,b)}{2\tau(b,a_1)}a_1.$$

Now $\tau(c',c')=0$, $\tau(c',K)=0$, and $\tau(c',a_1)=\tau(b,a_1)$. The equation in the affine frame with origin $c'$ becomes

$$2\tau(c',a_1)X_1+\sum_{j=2}^n\tau(a_j,a_j)X_j^2=0.$$

Division gives the required normal form.

For general $\tau$, let $R=\operatorname{rad}\tau$. The hypothesis gives $R\subseteq H$. Put $H_0=R^{\perp_\sigma}$ inside $H$ and $V_0=\mathbf Rc\oplus H_0$. Then $V=V_0\oplus R$ and $\tau|_{V_0}$ is nondegenerate, because a vector orthogonal to $V_0$ is automatically orthogonal to $R$. Moreover the orthogonal complement of $H_0$ in $V_0$ for this restriction lies in $H_0$, since orthogonality to $H_0$ implies orthogonality to $H=H_0\oplus R$. Apply the first part in $V_0$, then append a $\sigma$-orthonormal basis of $R$. The additional squared coefficients are zero, giving the asserted form in all dimensions covered by the hypothesis.
