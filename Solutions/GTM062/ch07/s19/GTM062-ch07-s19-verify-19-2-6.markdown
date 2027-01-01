# 19.2.6. Theorem.

**Label:** 19.2.6. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s19-ss02-soluble-groups-satisfying-the-maximal-condition.tex#L65)

**Status:** Solved

We first prove by induction on $|G|$ that a finite nontrivial supersoluble group has a normal Sylow subgroup for its largest prime divisor $p$. A normal cyclic-factor series has a first nonidentity term that is cyclic and normal. Its unique subgroup of any prime order dividing its order is characteristic there, so $G$ has a normal subgroup $H$ of prime order $q$.

If $G/H$ has order divisible by $p$, its Sylow $p$-subgroup is normal by induction, since the quotient is supersoluble and $p$ is still its largest prime divisor. If $q=p$, the inverse image of this subgroup is a normal Sylow $p$-subgroup of $G$, also covering the case where $G/H$ has no $p$-part by using the trivial subgroup there.

Suppose $q\ne p$. Then $p>q$. Let $P/H$ be the normal Sylow $p$-subgroup of $G/H$, so $P\trianglelefteq G$ and $|P|=p^a q$ where $p^a$ is the full $p$-part of $|G|$. The number of Sylow $p$-subgroups of $P$ divides $q$ and is congruent to one modulo $p$. As $q<p$, it is one. This unique Sylow subgroup is characteristic in $P$, hence normal in $G$, and has the required order $p^a$.

Now let $S$ be this normal Sylow $p$-subgroup. Apply induction to the supersoluble quotient $G/S$ to obtain a Sylow series there, and take inverse images of its terms. Prepending $1<S$ gives a normal series for $G$ whose factors remove the prime-power parts of its order in strictly decreasing prime order. This is the required Sylow series.
