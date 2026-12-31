# Chapter 17 · Example B.

**Label:** Example B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L280-L282)

**Status:** Solved

Restriction to the disjoint components sends $f$ to $(f_\gamma)_\gamma$. The direct-sum measure definition gives $\int_X h\,d\mu=\sum_\gamma\int_{X_\gamma}h\,d\mu_\gamma$ for nonnegative measurable $h$, first for indicators, then simple functions and then by monotone convergence. Consequently $\|f\|_p^p=\sum_\gamma\|f_\gamma\|_p^p$ for finite $p$. A subset is null precisely when all its measurable component sections are null, so $\|f\|_\infty=\sup_\gamma\|f_\gamma\|_\infty$. Conversely choose representatives of a summable or uniformly bounded tuple and paste them on the disjoint components. Componentwise measurability gives measurability in the direct sum, and the null-set characterization makes the resulting class independent of the choices. This proves both onto isometries.

For the operator observation, whenever there are countably many disjoint measurable sets $A_n$ supporting nonzero $L_p$ vectors, multiplication by $\chi_{\cup_{n\in D}A_n}$ for $D\subset\mathbb N$ gives uncountably many operators mutually at distance one, by testing a unit vector on a differing component. Such sets exist for infinite-dimensional $L_p$ by recursively splitting non-atomic pieces or selecting distinct atoms, using finite positive measure pieces for finite $p$. A finite atomic measure algebra gives finite-dimensional spaces. The literal exception in the text needs qualification for arbitrary measures and finite $p$. On an infinite set with all subsets measurable and every nonempty set of infinite measure, $L_p=0$ for finite $p$, although the space need not be a finite union of atoms. The precise finite-$p$ condition concerns the part detected by finite-measure sets, modulo null sets.
