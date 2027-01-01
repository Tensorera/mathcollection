# XVIII.4, action on the finite dual of the ideal

**Label:** XVIII.4, action on the finite dual of the ideal

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch18-from-lie-algebras-to-groups.tex#L170-L192)

The formula after line 186 is missing in the TeX. The indicated expression and mixed bracket identity determine the intended action as $(h\cdot f)(u)=f(uh-hu)$ for $h\in H$, alongside $(k\cdot f)(u)=f(uk)$ for $k\in K$. Also the tensor-product assertion at line 170 is a PBW vector-space and coalgebra identification. It is generally not an ordinary tensor-product algebra identification, since $[H,K]$ can be nonzero.

Put $A=\mathcal U(K)$. The map $d_h(u)=uh-hu$ is a derivation of $A$ since $K$ is an ideal. If $f$ kills a cofinite two-sided ideal $I$, then $k\cdot f$ kills $I$. For $h\cdot f$, the ideal $J=I\cap d_h^{-1}(I)$ is cofinite because it is the kernel on $I$ of the linear map $u\mapsto d_h(u)+I$ into $A/I$. The derivation rule shows $J$ is two-sided. Hence the proposed operations preserve $A'$.

For $k,l\in K$, evaluating the commutator of their actions at $u$ gives $f(u(kl-lk))$. For $h,j\in H$, the commutator gives $f((d_jd_h-d_hd_j)u)=f(d_{[h,j]}u)$ by Jacobi. For the mixed pair the value is $f(d_h(u)k-d_h(uk))=-f(ud_h(k))=f(u[h,k])$. These are exactly the three representation identities. Finally right multiplication by a primitive $k$ is a coderivation, and the commutator derivation $d_h$ is a coderivation because $h$ is primitive. Dualizing their coproduct identities shows their actions are derivations of the convolution algebra.
