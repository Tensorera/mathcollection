# §3. Flux through closed surfaces

**Label:** §3. Flux through closed surfaces

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch01-s03-some-examples-of-problems-which-motivated-the-development-of-homology-theory-in.tex#L83-L103)

The flux form $\eta=P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy$ satisfies $d\eta=(\operatorname{div}V)\,dx\wedge dy\wedge dz=0$. Thus by Stokes the values are the image of integration on $H_2(U;\mathbf Z)$ under the singular surface convention of line 103. To see realizability, represent a class by a finite smooth singular triangular cycle, using smooth singular homology for manifolds. Repeat triangles according to absolute multiplicity and orient by sign. Pair identical edges with opposite induced signs. The glued complex has vertex links that are unions of circles. Splitting vertices by link components gives closed oriented surfaces with compatible maps to $U$. If connectedness is required, make the maps constant on small disks by radial collapse homotopic to the identity and join the punctured surfaces by tubes mapped along paths in $U$. Tubes have zero flux and the homotopies preserve flux.

Convex sets are contractible and the axis complement retracts radially onto a circle, so both have zero $H_2$. Punctured space retracts onto $S^2$, giving $H_2=\mathbf Z$. For $V=x/\|x\|^3$ the divergence is $3r^{-3}-3r^2r^{-5}=0$, while on an outward sphere the normal component $r^{-2}$ integrates to $4\pi$. Hence the values are $4\pi\mathbf Z$, attained by maps of every integer degree.

**Source qualification.** The domain-bounding language in lines 93–95 requires care for singular surfaces. For a single connected embedded closed surface in punctured space the radial field instead gives only $0,\pm4\pi$, by applying Gauss to the bounded side with a small ball excised if it contains zero.
