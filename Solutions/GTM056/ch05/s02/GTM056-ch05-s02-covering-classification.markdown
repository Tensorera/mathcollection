# §2, Principal problems (a) and (b)

**Label:** §2, Principal problems (a) and (b)

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s03-examples.tex#L146) · [Isomorphism criterion](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s06-homomorphisms-and-automorphisms-of-covering-spaces.tex#L55) · [Existence theorem](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch06-s10-the-existence-theorem-for-covering-spaces.tex#L55)

**Status:** Solved

Fix $x\in X$ and write $G=\pi(X,x)$. The chapter assumes connected, locally arcwise-connected covering spaces.

**(a)** Choose $y_i\in p_i^{-1}(x)$ and put $H_i=(p_i)_*\pi(\tilde X_i,y_i)$. The coverings are isomorphic exactly when $H_1,H_2$ are conjugate in $G$. An isomorphism preserves the subgroup at corresponding points, and changing the chosen point in a fiber conjugates it. Conversely conjugacy allows choices making the two subgroups equal. The lifting criterion applied in both directions gives based covering morphisms, whose composites are identities by uniqueness of lifts.

**(b)** If $X$ admits a universal covering, the isomorphism classes correspond to all conjugacy classes of subgroups of $G$, by Lemma 10.1 and (a). More generally, without the universal-cover hypothesis the precise restriction is as follows. A subgroup $H\le G$ occurs exactly when there is an open cover $\mathcal U$ of $X$ such that $H$ contains every class $[a\ell\bar a]$ with $a$ a path from $x$ to a point of some $U\in\mathcal U$ and $\ell$ a loop there lying in $U$. Necessity follows by taking elementary neighborhoods and lifting the displayed loops.

For sufficiency refine to arcwise-connected open sets. Form classes of paths from $x$ by identifying $a,b$ with the same endpoint when $[a\bar b]\in H$. Above $U$ take the sets of classes $[ac]$ with $c$ any path inside $U$ from the endpoint of $a$. Each such set maps bijectively to $U$ by the endpoint map, since the assumed conjugated loops lie in $H$. Two such sets over the same $U$ coincide or are disjoint by concatenating paths in $U$. Over an intersection, smaller connected open neighborhoods yield the basis-intersection property. Declare these sets a basis. The endpoint map is then a covering, and lifting paths by taking their successive initial segments shows the total space is path connected and the subgroup at the constant path is exactly $H$. This yields the general classification by conjugacy classes of the subgroups just described.
