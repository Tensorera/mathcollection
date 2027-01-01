# Chapter 12 · Left and right inverses

**Label:** It is a trivial calculation to verify that if $T$ has both a left inverse $R$ and a right inverse S, then $T$ is invertible and $R = S = T^{-1}$.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex01-problems.tex#L599-L601)

**Status:** Solved

Let $T:E\to F$ and let $R,S:F\to E$ be bounded linear maps with $RT=I_E$ and $TS=I_F$. Associativity gives $R=RI_F=R(TS)=(RT)S=I_ES=S$. The common map is bounded and satisfies both inverse identities, hence equals $T^{-1}$. The same calculation applied to any two two-sided inverses proves uniqueness. When $E=F$, composition and the identity are precisely multiplication and the unit of the operator algebra, so this agrees with algebraic invertibility in that algebra.
