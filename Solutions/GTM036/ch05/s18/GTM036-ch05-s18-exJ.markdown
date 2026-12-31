# GTM036 · 18J

- **Statement:** [ch05-ex03-problems.tex · 18J](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex03-problems.tex)
- **Status:** Solved

As in 13G the disks $\overline{T(U)}$ are decreasing Hausdorff Cauchy by (ii), and scalar since replacing $U$ by $tU$ scales its image for $0<t<1$. By 18I they converge. Their intersection is zero by 11H and (i), so convergence gives continuity at zero.

(a) implies (b) by quotient inheritance in 18I. Given a map $S$ in (c), factor out its closed kernel. The induced continuous bijection has a closed graph by Hausdorffness, hence so does its inverse. The inverse satisfies (ii) by the somewhere dense hypothesis and the quotient neighborhood description. Apply (b) to get continuity of the inverse, proving (c).

For (c) to (a) let $M$ satisfy the trace test and $N=M_\circ$. Give $F/N$ uniform convergence on $K_U=M\cap U^\circ$ for closed disk neighborhoods $U$. These weak-star compact disks cover $M$ and are directed by shrinking $U$. Their seminorms separate cosets and the quotient map is continuous. The new dual is exactly $M$ since each continuous functional is bounded by a multiple of one seminorm and thus lies in a multiple of $K_U$ by bipolarity. The closure of the image of $U$ is the prepolar of $K_U$ downstairs by separation in this duality, hence a neighborhood. Thus (c) makes this the quotient topology, whose dual is $N^\perp$. This says $M=N^\perp$, proving weak-star closedness.

For the last implication pull back any target barrel by a continuous surjection from barrelled $F$. Its inverse image is a barrel, hence a neighborhood. For a somewhere dense map its image closure is a neighborhood inside the closed barrel. Thus the target is barrelled and (c') applies.
