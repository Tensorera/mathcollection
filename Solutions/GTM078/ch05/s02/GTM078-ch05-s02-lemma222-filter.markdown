# V§2 Lemma 2.22(b), verification that the combined filter is a filter

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s02-reduced-products-and-ultraproducts.tex#L810-L825)

**Label:** V§2 Lemma 2.22(b), verification that the combined filter is a filter

**Status:** Solved

For $S\subseteq I$ write $H(S)=\{j:S\cap I_j\in F_j\}$. The combined family is $\widehat F=\{S:H(S)\in F\}$. Each $F_j$ is proper, so $H(I)=J$ and $H(\varnothing)=\varnothing$. Thus $I\in\widehat F$ and $\varnothing\notin\widehat F$.

If $S\subseteq T$ then $H(S)\subseteq H(T)$ by upward closure of each $F_j$. Also $H(S\cap T)=H(S)\cap H(T)$ since a filter contains an intersection exactly when it contains both sets. Upward closure and closure under intersections of $F$ now give the corresponding properties of $\widehat F$. Hence it is a proper filter and the displayed reduced product is defined.
