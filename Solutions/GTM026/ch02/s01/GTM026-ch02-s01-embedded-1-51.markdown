# Chapter 2, Section 1, (1.51)

**Label:** (1.51)

[Source, line 328](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch02-s01-the-base-category.tex#L328)

**Status:** Solved

Write $I=f(A)$ and factor $f$ as $A\xrightarrow p I\xrightarrow i B$ by corestriction and inclusion.

For the first factorization give $I$ the quotient topology induced by $p$. Then $i$ is continuous since $p^{-1}(i^{-1}(U))=f^{-1}(U)$ is open for every open $U\subseteq B$. It is monic by injectivity. Let $R=\{(a,a'):p(a)=p(a')\}$ with the subspace topology of $A^2$. A continuous map from $A$ equalizing the two projections of $R$ is constant on fibers and therefore factors uniquely as a function through $p$. The factor is continuous by the quotient topology. Hence $p$ is a coequalizer.

For the second factorization give $I$ the subspace topology. Then $p$ is continuous by corestriction and epic by surjectivity. To exhibit $i$ as an equalizer, give $2=\{0,1\}$ the indiscrete topology and take the characteristic function of $I$ and the constant function $1$ from $B$ to $2$. Both are continuous and their agreement set is $I$. Every continuous map into $B$ on which they agree has a unique continuous corestriction to the subspace $I$. Thus $i$ is an equalizer.
