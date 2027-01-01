# Chapter 17 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L225-L231)

**Status:** Solved

Let $A=\operatorname{Var}\alpha$ and $B=\operatorname{Var}\beta$. The inner integral $F(s)=\int_c^d\Psi(s,t)\,d\beta(t)$ exists by Proposition 17.18. Its difference at $s,s'$ has norm at most $B\sup_t\|\Psi(s,t)-\Psi(s',t)\|$. Uniform continuity on the compact rectangle gives continuity of $F$. The other inner integral is continuous by the analogous estimate with $A$.

For tagged partitions $P,Q$ form the finite double sum $D=\sum_{i,j}\Delta\alpha_i\Delta\beta_j\Psi(s_i,t_j)$. The $Q$ sums approximating $F(s)$ converge uniformly in $s$, since the modulus of continuity in $t$ can be chosen uniformly for all $s$. Explicitly the refinement estimate bounds their errors by $2B\omega(\operatorname{mesh}Q)$ for a common modulus $\omega$ tending to zero. Thus replacing $F(s_i)$ by its $Q$ sum in the outer $P$ sum changes it by at most $2AB\omega(\operatorname{mesh}Q)$. The double sum tends to the first iterated integral as both meshes tend to zero. Reversing the roles gives the same finite double sum and convergence to the second iterated integral. Uniqueness of limits proves equality, including the cases $A=0$ or $B=0$.
