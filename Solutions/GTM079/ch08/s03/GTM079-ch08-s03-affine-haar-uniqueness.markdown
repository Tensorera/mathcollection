# §8.3 Haar measure and uniqueness for affine transformations

**Label:** §8.3 Haar measure and uniqueness for affine transformations

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s04-remarks.tex#L48-L50)

Write $Tx=aA(x)$ with $A$ a continuous surjective endomorphism as in §1.3. Normalized Haar measure $m$ is invariant and maximizes entropy by Theorem 8.11. Assume $h_m(T)<\infty$. If $m$ is not ergodic, its normalized restrictions to a nontrivial invariant set and its complement are distinct invariant probabilities. Both maximize by Theorem 8.1, since their strict convex combination attains the finite maximum.

For the converse assume $m$ ergodic and let $\mu$ be any maximizing measure. We use one deep input beyond the chapter, the Bernoulli theorem for compact group automorphisms (Miles and Thomas). A Haar-ergodic continuous automorphism of a compact metrizable group is measurably isomorphic with Haar measure to a two-sided Bernoulli shift. We will apply this only to a group automorphism, with no translation.

**Reduction to invertibility.** Form the compact metrizable group of histories $(g_i)_{i\le0}$ with $Ag_i=g_{i+1}$ for $i<0$. Coordinatewise $A$ is an automorphism (its inverse shifts toward the past). Choose a history $b$ with $b_0=a$ by surjectivity. The affine map $Sg=bA(g)$ projects at coordinate zero to $T$. The coordinates $x_{-j}=(S^{-j}g)_0$ give a homeomorphism onto the histories $Tx_{-j}=x_{-j+1}$, since each $x_{-j}$ is a fixed left translate of $g_{-j}$ and the relations are equivalent. Each invariant probability lifts uniquely by prescribing its law at every $x_{-j}$, since the earliest coordinate determines any finite block and the laws are consistent. Haar lifts to Haar by surjectivity of the coordinate projections.

Entropy is unchanged. Partitions read at any one past coordinate have the same rates as downstairs by time translation, and these increasing coordinate algebras generate, so finite partitions are approximated with arbitrarily small conditional entropy (use $h(S,P)\le h(S,Q)+H(P\mid Q)$). Ergodicity also lifts, since an invariant event approximated in measure by past-coordinate events can by time translation be approximated at coordinate zero, hence belongs modulo null sets to that factor. Thus it suffices to prove equality of the two lifts. Resume the original notation with $A$ invertible.

**A subgroup on which $A$ is ergodic.** Write $m_H$ for normalized Haar on a closed subgroup $H$. Choose a minimal closed subgroup satisfying
$$
A(H)=H,\qquad \mu*m_H=m,
$$
where convolution is the law of the ordered product of independent variables. Indeed $G$ qualifies, and along a decreasing chain Haar probabilities converge weakly to Haar on the intersection. Every cluster point is supported there by compactness and invariant under its translations. Convolution is weakly continuous here by integration of continuous functions, so Zorn's lemma applies.

If $A|_H$ is not ergodic, some nontrivial irreducible unitary representation $\pi$ of $H$ has finite orbit up to equivalence under composition with $A$. Indeed by Peter–Weyl the mutually orthogonal coefficient spaces are permuted, and a nonzero invariant mean-zero function has equal projection norms along each orbit, impossible on an infinite orbit with nonzero projection. Let $N$ be the intersection of the kernels in that finite orbit. It is proper, closed, normal in $H$ and $A(N)=N$. On $H/N$ the maximum of $\|\pi_i(h)-I\|$ over orbit representatives defines a continuous distance from the identity invariant under $A$ (use operator norm). Its zero set is just the identity coset.

Let $U_j$ be the subset of $H$ where this maximum is less than $1/j$. Normalizing $m_H$ on $U_j$ gives $A$-invariant probabilities $\nu_j$ converging to $m_N$ by the same support and translation argument, since each is invariant under $N$. Now $\mu*\nu_j$ is $T$-invariant by $T(xh)=T(x)A(h)$ and dominated by $m/m_H(U_j)$. Ergodicity forces equality with $m$ (the invariant density is constant). Passing to the limit contradicts minimality. Hence $B=A|_H$ is ergodic for $m_H$, and its entropy is finite by Theorem 8.11 and $h(B)\le h(A)=h_m(T)$.

**Independence.** The invertible change $(x,h)\mapsto(xh,h)$ commutes with $T\times B$. It sends $\mu\times m_H$ to an invariant joining $\lambda$ with marginals $m,m_H$ and entropy
$$
h_\lambda(T\times B)=h_\mu(T)+h_{m_H}(B)=h_m(T)+h_{m_H}(B)
$$
by product additivity. We show this forces the product joining.

For finite marginal partitions $P,Q$ write $P^n,Q^n$ for their length-$n$ names. The limit of
$$
n^{-1}I(P^n;Q^n)=n^{-1}\big(H(P^n)+H(Q^n)-H(P^n\vee Q^n)\big)
$$
is zero. Indeed it is nonnegative and increases under refinement by the chain rule. Refine both partitions along increasing finite sequences generating the marginal algebras. The joint partitions then generate the product algebra, so the three entropy rates converge to the corresponding full entropies by conditional entropy approximation. Their limiting difference is zero by the finite equality above.

In the Bernoulli model take $Q$ any finite partition of a block of $k\ge1$ consecutive symbols. Its translates $Q_i=B^{-ik}Q$ are independent for $0\le i<r$. Therefore
$$
I(P^{rk};Q^{rk})\ge I(P^{rk};\bigvee_{i<r}Q_i)
\ge\sum_{i=0}^{r-1} I(T^{-ik}P;Q_i)=r I(P;Q).
$$
The second inequality uses additivity of the unconditioned block entropies and subadditivity after conditioning on $P^{rk}$. Division by $rk$ and passage to the limit give independence for every such pair. Finite blocks generate, so $\lambda=m\times m_H$. Applying the inverse change preserves this product by right invariance of Haar, proving $\mu=m$.

For the full two-sided shift on $k$ symbols the direct argument of Theorem 8.9 avoids the deep input. The uniform product measure attains $\log k$, and every maximizer has length-$n$ block entropy between $n\log k$ (by the generator entropy infimum) and $\log k^n$. Equality forces uniformity on every block, determining the product law.
