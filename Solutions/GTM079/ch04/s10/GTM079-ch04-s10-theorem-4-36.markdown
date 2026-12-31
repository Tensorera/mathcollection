# Theorem 4.36 (Rohlin)

**Label:** Theorem 4.36 (Rohlin)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s10-the-pinsker-sigma-algebra-of-a-measure-preserving-transformation.tex#L16-L20)

Use the Rohlin–Sinai generating-algebra theorem in its general Lebesgue automorphism form. It supplies a sigma-algebra $D$ with $T^{-1}D\subset D$, $\bigvee_{n\ge0}T^nD=\mathcal B$ and $\bigcap_{n\ge0}T^{-n}D=P$, the Pinsker algebra, modulo zero. This structural theorem is the substantive external input.

Put $U=U_T$, $V=L^2(D)$ and $W=V\ominus UV$. The spaces $U^jW$, $j\in\mathbb Z$, are mutually orthogonal by nesting. Telescoping the differences $U^jV\ominus U^{j+1}V$ and using convergence of conditional expectations at both ends gives their closed sum as $L^2(\mathcal B)\ominus L^2(P)$.

Here is why $W$ is infinite dimensional. It is nonzero since equality $UV=V$ would imply $P=\mathcal B$. Every atom $A$ of $D$ lies modulo zero in $T^{-1}D$. Indeed $A$ and $T^{-n}A$ are disjoint or $A\subset T^{-n}A$, and recurrence gives a positive intersection for some $n>0$. Equal measures then give equality. Consequently the atomic part of $T^{-1}D$, whose atoms are precisely pullbacks of $D$-atoms, consists of $D$-atoms too (each such atom is periodic). Every $f\in W$ vanishes there. On the remaining nonatomic part take nonzero $f\in W$ and split the measure $E(|f|^2\mid T^{-1}D)\,dm$ on $T^{-1}D$ into infinitely many disjoint positive pieces. Restricting $f$ to them gives mutually orthogonal nonzero members of $W$. Separability gives a countably infinite orthonormal basis of $W$. Its bilateral translates are the required basis. The complementary summand is the Koopman space of the zero-entropy factor.
