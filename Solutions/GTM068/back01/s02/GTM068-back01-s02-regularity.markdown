# Appendix A.1, equivalence of (A4) and (A5)

**Label:** Appendix A.1, equivalence of (A4) and (A5)

**Status:** Solved

[Verification](../../../../ConvertedLatex%28EN%29/GTM068/chapters/back01-s02-a-1-definition-of-the-integral.tex#L32)

Assume (A4). Given a nonempty bounded interval $J$, choose a closed box $K$ containing it in its interior. Partition $K\setminus J$ into finitely many disjoint intervals $J_i$. Enlarge each to an open interval $U_i$ by (A4), choosing the errors to sum to less than $\epsilon$. Then $C=K\setminus\bigcup_iU_i$ is compact, lies in $J$, and finite additivity and subadditivity give $\rho(C)>\rho(J)-\epsilon$. All sets used here are finite unions of intervals. If $C$ is nonempty, its closed coordinate bounding box lies in $J$ because $J$ is a product of intervals, and its measure is at least $\rho(C)$. If $C$ is empty the empty interval suffices. This proves (A5).

Conversely choose an open box $K$ containing the closure of $J$. Partition $K\setminus J$ into finitely many disjoint intervals $J_i$, and use (A5) to choose closed subintervals $C_i\subset J_i$ with total loss less than $\epsilon$. Then $U=K\setminus\bigcup_i C_i$ is open, contains $J$, and $\rho(U)<\rho(J)+\epsilon$.

To obtain a single open interval rather than an arbitrary open set, use the following property of the finite collection of closed boxes $C_i$. Each $C_i$ is disjoint from $J$, so at least one coordinate interval of $C_i$ is disjoint from the corresponding interval of $J$. An open interval containing that coordinate of $J$ can be chosen to avoid this closed coordinate interval, retaining an excluded endpoint of $J$ as an open endpoint when necessary. Impose these finitely many restrictions in each coordinate and intersect with the corresponding coordinate interval of $K$. Their product is an open box containing $J$ inside $U$, giving (A4). The empty interval is immediate.
