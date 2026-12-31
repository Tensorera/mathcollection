# Example 2.3(c) — Jacobian calculation for the canonical bundle of projective space

**Label:** Example 2.3(c) — Jacobian calculation for the canonical bundle of projective space

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s02-kodaira-s-vanishing-theorem.tex#L89)

On $\mathbf C^{n+1}\setminus\{0\}$ put $\Psi=\sum_{j=0}^n(-1)^jt_j\,dt_0\wedge\cdots\widehat{dt_j}\cdots\wedge dt_n$. It is contraction of the coordinate volume form with the radial vector field. For a nowhere-zero scalar function $a$, replacing $t$ by $at$ multiplies $\Psi$ by $a^{n+1}$. To see this, evaluate it on $n$ tangent vectors as the determinant whose first column is $at$ and whose remaining columns are $a\,dt(v)+da(v)t$. Every term containing $da(v)t$ has repeated proportional columns and vanishes.

The section $s_\alpha([t])=t/t_\alpha$ pulls $\Psi$ back to $\Phi_\alpha=(-1)^\alpha\bigwedge_{j\ne\alpha}d(t_j/t_\alpha)$ in increasing index order, since the $\alpha$ coordinate is constant one. On overlaps $s_\alpha=(t_\beta/t_\alpha)s_\beta$, hence $\Phi_\alpha=(t_\beta/t_\alpha)^{n+1}\Phi_\beta$. Reversing the frame factor to get fibre-coordinate transition functions gives $(t_\alpha/t_\beta)^{n+1}$. The chosen signs remove the otherwise occurring orientation factors and establish $K_{\mathbf P^n}\cong U^{n+1}$.
