# Definition 4.14 — Exact endomorphisms

**Label:** Definition 4.14 — Exact endomorphisms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s12-non-invertible-transformations.tex#L8-L18)

The tail notation in line 15 requires upper index $\infty$. For a one-sided independent shift, a tail event is independent of every finite initial block. A monotone class argument gives independence from the entire algebra and hence from itself, so its measure is zero or one. This proves exactness. An invertible exact system has full and trivial tail simultaneously and is therefore trivial modulo zero.

For any exact system the orthogonal decomposition of $L^2_0$ is $\bigoplus_{j\ge0}U_T^jW$, where $W=L^2\ominus U_TL^2$. Translating a finite sum of levels sufficiently far makes it orthogonal to any fixed finite sum. Density and the isometry property imply $\langle U_T^nf,g\rangle\to0$ for all centered $f,g$. Taking centered indicators proves strong mixing. Alternatively $E(1_A\mid T^{-n}\mathcal B)\to m(A)$ in $L^1$ and testing against $1_{T^{-n}B}$ gives the same result.

The countably infinite multiplicity assertion in line 18 holds for nontrivial separable systems by the defect-space argument of line 4. It fails in the stated generality. A one-sided shift with an uncountable product of independent fair bits at each time is exact by the same tail argument and has an uncountable orthogonal family of centered current bits.

Indeed, writing $\mathcal F_j=T^{-j}\mathcal B$, the differences $L^2(\mathcal F_j)\ominus L^2(\mathcal F_{j+1})$ are precisely $U_T^jW$ by isometry. Telescoping leaves only constants by reverse martingale convergence and exactness. If $W=0$ all levels coincide, forcing triviality. Conversely the trivial probability algebra is exact with zero centered space, another exception to the stated basis.

In a nontrivial exact system there are no positive atoms. Recurrence would give $A=T^{-r}A$ modulo zero for an atom $A$ and some $r>0$ by equal masses, placing it in every level and forcing $m(A)=1$. Hence $\mathcal F_1$ too is nonatomic by the pullback isomorphism. For nonzero $f\in W$, split a positive set where $E(|f|^2\mid\mathcal F_1)>0$ into infinitely many disjoint positive $\mathcal F_1$ sets. Restricting $f$ to them preserves conditional mean zero and gives infinitely many orthogonal nonzero vectors. Separability then gives a countably infinite basis of $W$, whose translates supply the claimed basis. In the uncountable example each current bit after centering belongs to $W$ by independence of the future.
