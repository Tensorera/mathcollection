# V§2 Theorem 2.20, verification of the universal-class characterization

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s02-reduced-products-and-ultraproducts.tex#L776-L784)

**Label:** V§2 Theorem 2.20, verification of the universal-class characterization

**Status:** Solved

**(a) implies (b).** Isomorphisms preserve all sentences, substructures preserve universal sentences by V§1 Exercise 13, and ultraproducts preserve sentences true in every factor by Łoś's theorem. Apply these facts to every axiom.

**(b) implies (c).** Set $K^*=K$. Closure gives $ISP_U(K)\subseteq K$. Conversely every structure is isomorphic to its ultraproduct over a singleton index set and is a substructure of itself.

**(c) implies (a).** Put $T=\operatorname{Th}_\forall(K^*)$. Every member of $ISP_U(K^*)$ satisfies $T$. Suppose $A\models T$. Let $D(A)$ consist of all true atomic and negated atomic sentences in the language with a name for each element of $A$. Every finite $D_0\subseteq D(A)$ is realized in some expanded member of $K^*$. Otherwise replacing its finitely many new names by distinct variables in the conjunction $\delta$ would give a universal consequence $\forall\bar x\neg\delta(\bar x)$ of $K^*$ contradicted by the named tuple in $A$.

Index these realizations by finite subsets $D_0$ of $D(A)$, interpreting unused names arbitrarily. Extend the filter of cones $\{D_0:D_1\subseteq D_0\}$ for finite $D_1$ to an ultrafilter. By Łoś's theorem the expanded ultraproduct satisfies $D(A)$. Its named elements give an injective map from $A$ preserving operations and preserving and reflecting relations. Thus $A\in ISP_U(K^*)$.

**Source qualification.** The suggested repetition of the elementary-diagram argument with the entire universal diagram would require an additional justification. Finite realizability follows here from the atomic and negated atomic diagram, since the negation of an arbitrary universal formula need not be universal. The smaller diagram suffices for an embedding.
