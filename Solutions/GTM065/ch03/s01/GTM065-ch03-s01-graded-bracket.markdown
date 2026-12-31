# Equation (1.19) — bracket and Jacobi identity

**Label:** Equation (1.19) — bracket and Jacobi identity

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch03-s01-hermitian-differential-geometry.tex#L392)

Use juxtaposition for wedge multiplication with matrix composition. For homogeneous forms $A,B$ of degrees $p,q$, the product in the new frame is $(g^{-1}Ag)(g^{-1}Bg)=g^{-1}ABg$ since $g$ has degree zero. The reverse product transforms in the same way, hence so does $[A,B]=AB-(-1)^{pq}BA$. The resulting bracket is globally defined and satisfies $[A,B]=-(-1)^{pq}[B,A]$.

To verify Jacobi, associativity gives $[A,BC]=[A,B]C+(-1)^{pq}B[A,C]$ by cancellation of the two middle terms. Apply this to $BC-(-1)^{qr}CB$, where $r=\deg C$, and group the terms to obtain $[A,[B,C]]=[[A,B],C]+(-1)^{pq}[B,[A,C]]$. This is the graded Jacobi identity. The source's Lie algebra terminology must be understood in the graded sense. For example an odd matrix-valued one-form can have $[A,A]=2A\wedge A\ne0$, so ordinary antisymmetry need not hold.
