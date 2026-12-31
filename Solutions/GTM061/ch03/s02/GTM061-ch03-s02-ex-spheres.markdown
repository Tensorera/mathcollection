# Chapter III, §2, verification of the sphere and cone identifications

**Label:** Chapter III, §2, verification of the sphere and cone identifications

[Sphere formula](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch03-s02-spaces-with-base-points.tex#L155) · [Cone formula](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch03-s02-spaces-with-base-points.tex#L157)

**Status:** Solved

The initial circle parametrization identifies the two endpoints and is one-to-one on the remaining interval. Its displayed source pair must be $(I,\partial I)$ rather than $(I,I)$.

Set $e=e_0$, $a=h_n(x)$ and $d=1-a\cdot e\ge0$. In the sphere formula put $u=\sin^2(\pi t)$. The first $n+1$ coordinates are $b=e+u(a-e)$ and the last is $z=\sqrt{d/2}\sin(2\pi t)$. Directly $\lVert b\rVert^2=1-2du(1-u)$ and $z^2=2du(1-u)$, so the image belongs to the unit sphere. Its inverse image of $(e,0)$ is exactly $u=0$ or $a=e$, the designated collapsed subspace.

For any other point $(b,z)$ of that sphere, $b\ne e$ and $1-b\cdot e>0$. The ray from $e$ through $b$ meets the unit sphere of the first $n+1$ coordinates again at a unique point $a$. Algebraically $u=\lVert b-e\rVert^2/(2(1-b\cdot e))$ and $a=e+(b-e)/u$. The condition $\lVert b\rVert\le1$ gives $0<u\le1$. The sign of $z$ determines which half of the interval contains $t$, with the unique value $t=1/2$ when $u=1$. The norm identity gives the required magnitude of $z$. Thus every nonbase point has exactly one preimage. The induced continuous bijection from the compact quotient to the Hausdorff sphere is a homeomorphism, giving the asserted relative homeomorphism as well.

For the cone use $u=\sin^2(\pi t/2)$, strictly increasing from zero to one. The map is $e+u(a-e)$. The same ray calculation for any $b$ in the closed ball other than $e$ gives unique $a,u$ and hence $t$. The collapsed set consists exactly of $t=0$ or $a=e$. Compactness and Hausdorffness again give the homeomorphism, and $t=1$ recovers the specified boundary identification.
