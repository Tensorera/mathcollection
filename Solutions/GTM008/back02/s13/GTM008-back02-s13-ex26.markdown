# 26.

[Problem List, Section 13](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s13-problem-list-section-13.tex#L10) · [Ramified interpretation](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch09-boolean-valued-relative-constructibility.tex#L602) · [Reflection](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch09-boolean-valued-relative-constructibility.tex#L332) · [Comprehension](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch09-boolean-valued-relative-constructibility.tex#L920) · [Name embedding](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch15-an-elementary-embedding-of-v-f-0-in-v-b.tex#L12)

**Status:** Solved

The first sentence prints ‘regular open sets of $\mathbf B$’. The cones $[k]$ and the specified map give the meaningful reading $B=\operatorname{RO}(K)$. Interpret the ground predicate in the target by checked objects and the added predicate by the name $H$ with domain $\{\check k:k\in K\}$ and weights $f_0(k)$. The following construction uses the actual membership of the two different arguments, avoiding the repeated first argument in clause 4 of Definition 15.1.

**Construction and atomic values.** Write $[\ ]_T$ for the given term semantics. Put $I(\underline a)=\check a$. For $s=\hat x^\beta\psi(x)$ define $I(s)$ on $\{I(t):t\in T_\beta\}$ with coefficient at $w$ equal to the join of $[\psi(t)]_T$ over $t\in T_\beta$ with $I(t)=w$. This recursion uses only lower-rank images. Combining duplicate keys by joins leaves the membership sum unchanged. For a ground constant its analogous expansion uses the constants for its members with unit coefficients.

Simultaneously induct on the natural sum of the ranks of a pair of terms. Membership expands as a join of equality values with lower-rank terms in the second argument, multiplied by their defining weights. The induction hypothesis converts it to exactly the term membership clause. For equality, test the two inclusions on the generating domain terms of the two names. Each test compares a generating coefficient to membership in the other name, already covered at smaller rank sum. These tests agree with term equality. Indeed each generating coefficient is below the membership value of its generator, and conversely every membership is the join of those coefficients times equality to the generators. Substitution therefore extends the tests to every term, which is precisely extensional equality in Definition 9.27. This proves both atomic identities, including empty domains. The rank bound on ground objects that can equal a term also follows directly from these expansions, or from the checked-rank bound of Chapter 14. Thus the joins for the ground predicate and for $H$ agree with their rank-restricted term clauses.

**Enough representatives.** We show every Boolean name equals an image with value one. In the term model there is a term $h$ for $\{x\in\underline K:F(x)\}$, by comprehension at a stage containing the ground parameters and all constants for elements of $K$. Its memberships on ground $k$ have values $f_0(k)$. There is consequently a term $g$ for the set of $b\in\underline B$ such that some $k\in h$ belongs to the ground open set $b$. The bounded formula defining it can be used at a stage containing these parameters and checked domains. For each $b\in B$,

```math
[\underline b\in g]_T=\bigvee_{k\in b}f_0(k)=b.
```

The last equality follows since each regularized cone for $k\in b$ is contained in the regular open $b$, and their union contains every point of $b$.

For each ground name code $u$, consider the ordinary set recursion evaluating $\underline u$ at $g$ by collecting the values of subcodes whose coefficients belong to $g$. The checked ground rank labeling makes the code well-founded internally, so ZF in the term model gives a unique evaluation with value one. Here is why a term realizing a unique evaluation exists even without assuming a general maximum principle. For the defining formula $E(y)$, Theorem 9.14 supplies a stage on which $\bigvee_t[E(t)]_T=1$. Take a larger reflecting stage for $\exists y(E(y)\land x\in y)$ by Theorem 9.18, including all parameters. Comprehend this formula over that stage using Theorem 9.35. On the piece $[E(t)]_T$ for each earlier witness, uniqueness makes the resulting term agree in membership with $t$ on the entire stage. The defined-over-stage property of Theorem 9.34 extends agreement to all terms. Extensionality and the join of the pieces give a term $s_u$ with $[E(s_u)]_T=1$.

Induct on the rank of $u$. The evaluation recursion gives for every term $t$

```math
[t\in s_u]_T=\bigvee_{z\in\operatorname{dom}u}u(z)[t=s_z]_T.
```

By atomic preservation and induction this equals $[I(t)\in u]$. This suffices for equality of $I(s_u)$ and $u$ with value one. The domain of the former consists of images, and each element $z$ of the latter's domain equals the image $I(s_z)$ with value one. Thus both inclusion tests hold. This proves the representative claim.

**Elementarity and literal maps.** Induct on formulas. Boolean connectives preserve the identities already proved. In an existential join every target name may be replaced by an image equal to it with value one, by substitution. Hence the join over all names equals the join over terms. Universal quantification follows by duality. This proves the requested Boolean elementarity.

As a map of raw codes this construction need not be injective. At stage zero distinct abstractions with different matrices and empty domain both map to the empty name. It is not literally onto either. A name of domain $\{w\}$ with coefficient zero, where $w$ is a nonempty name, is not a check name and cannot be an abstraction image, since every nonempty abstraction domain contains the empty name from the ground constant for zero. Modulo equality of value one the map is bijective by atomic preservation and the representative argument. Boolean names themselves describe sets by the recursive rule that a subname contributes its interpretation exactly when its coefficient is accepted by the interpreting generic filter.
