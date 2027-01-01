# Chapter 11 · M.

**Label:** M.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L145)

**Status:** Solved

Since $1$ lies in the closed unit disk $D^-$, $G\subset D^-G$. The reverse inclusion is precisely balancedness. For a zero neighborhood $V$, continuity of scalar multiplication at $(0,0)$ gives an open zero neighborhood $V_1$ and $r>0$ with $D_r^-V_1\subset V$, shrinking the scalar radius if needed. Set $W=D_r^-V_1$. Products of a scalar of modulus at most one with a scalar of modulus at most $r$ stay in that disk, so $W$ is balanced. It contains the open zero neighborhood $rV_1$, and it is open since it is the union of the open sets $aV_1$ for $0<|a|\le r$, which already contain zero.

More generally the interior of a balanced zero neighborhood is balanced because multiplication by a nonzero scalar is a homeomorphism, while zero lies in the interior. For an arbitrary balanced set the zero-scalar step may fail if the interior is nonempty but omits zero. In fact this cannot occur for a balanced set with nonempty interior in one dimension, but can in higher dimensions, for example the balanced set $\{(x,y):|y|<|x|\}\cup\{0\}$ in $\mathbb C^2$. Thus the hint about interiors should be restricted to balanced neighborhoods, which suffice here.

The closure of a balanced set is balanced by continuity of each scalar multiplication. Choose a balanced open zero neighborhood $W'$ so small that $W'+W'\subset V$, using L(i) and the open construction. If $x\in\overline{W'}$, the open neighborhood $x-W'$ meets $W'$, implying $x\in W'+W'$. Thus $\overline{W'}\subset V$ is a balanced closed zero neighborhood. These constructions give both requested bases. For real spaces replace disks by symmetric intervals.
