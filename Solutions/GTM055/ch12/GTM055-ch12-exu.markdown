# Chapter 12 · U.

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L275-L297)

**Status:** Solved

(i) The identity $T(x+h)-Tx=Th$ and the fact that translations are homeomorphisms transfer continuity at any point to zero and from zero to every point. Addition and scalar multiplication in $F$ are continuous, so linear combinations of continuous linear maps are continuous. For endomorphisms composition is continuous as a composition of maps, and the identity belongs to the collection. This gives the asserted unital algebra.

(ii) A separated finite-dimensional domain has the ordinary coordinate topology. In a basis $T(\sum t_ie_i)=\sum t_iTe_i$ is continuous by the vector space operations. If $F$ is separated, continuity makes $\ker T$ closed. Conversely, for closed $K=\ker T$, the quotient $E/K$ is separated and has dimension at most $\dim F$ when $F$ is finite dimensional. The induced linear map $E/K\to F$ is continuous by the first assertion, and composition with the quotient map gives $T$.

(iii) The target sets $\{y:v_\beta(y)<\varepsilon\}$ form a subbase at zero. Their inverse images must contain basic source neighborhoods, which are finite intersections of the corresponding source sets. Taking the minimum of the finitely many radii gives exactly the stated common $\delta$. Conversely the condition gives neighborhoods in the inverse images of every subbasic set and therefore of every basic set. Use (i).

(iv) Apply (iii) with target radius one. Saturation permits a single source pseudonorm $\sigma_\alpha$ dominating the finite maximum, so $\sigma_\alpha(x)<\delta$ implies $\sigma_\beta(Tx)<1$. For positive $\sigma_\alpha(x)$ scale $x$ by $\delta/(2\sigma_\alpha(x))$ to obtain the desired bound with $M=2/\delta$. If $\sigma_\alpha(x)=0$, apply the implication to every positive multiple of $x$ to obtain $\sigma_\beta(Tx)=0$. Conversely the bound gives (iii) with radius $\varepsilon/M$.
