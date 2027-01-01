# Theorem 21.36. — Real-closed ordered fields

**Label:** Theorem 21.36.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L584)

**Status:** Solved

Let $T$ be the theory of real-closed ordered fields. First consider a real-closed ordered field $K$, a transcendental element $b$ in an ordered extension, and the ordered real closure $L$ of $K(b)$. We claim that every existential formula with quantifier-free matrix and parameters from $K$ true in $L$ is true in $K$.

Name every member of $K$ and add a constant $d$. Take the ordinary diagram $D$ of $K$ and the set $C$ consisting of $a<d$ whenever $a<b$ and $d<a$ whenever $b<a$, with $a$ ranging over $K$. In every model of $T\cup D\cup C$, the names embed $K$ as a real-closed ordered subfield. The interpretation of $d$ lies outside that copy because its comparison with every named element is strict. It is transcendental over the copy, since a real-closed field has no proper algebraic ordered extension. By 21.35 the induced isomorphism of rational function fields taking $b$ to $d$ preserves order. Uniqueness of ordered real closures extends it to an embedding of $L$ into the target field over the named copy of $K$.

Let $\sigma$ be the existential assertion true in $L$, with its parameters named. Its witnesses transfer along every such embedding because its matrix is quantifier-free. Hence $T\cup D\cup C\models\sigma$. Compactness gives a finite subset $C_0\subseteq C$ already sufficient together with $T\cup D$. The finitely many strict lower and upper bounds on $d$ are realized in $K$. Between a greatest lower bound and least upper bound use their midpoint, and with just one side bounded choose a point one unit beyond the extreme bound. With neither side bounded choose zero. Interpreting $d$ by this point gives a model on $K$ of $T\cup D\cup C_0$, so $K\models\sigma$. This proves the claim.

Now suppose $A\subseteq B$ are real-closed ordered fields and a primitive formula with parameters from $A$ has witnesses $\vec y$ in $B$. The field $A(\vec y)$ has a finite transcendence basis $b_1,\ldots,b_n$ over $A$. Set $K_0=A$ and let $K_i$ be the ordered real closure of $K_{i-1}(b_i)$ inside $B$. Each $b_i$ remains transcendental over $K_{i-1}$ because that field is algebraic over the preceding rational function field. The witnesses are algebraic over $K_n$, and therefore belong to $K_n$ since it has no proper algebraic ordered extension. The formula holds in $K_n$ by quantifier-free agreement on its witnesses. Repeated application of the claim carries it down to $A$. By 21.27(v) this proves model completeness.

The real algebraic numbers, with their usual order, form a prime model. Every real-closed ordered field contains an ordered copy of the rational numbers, and the ordered real closure of that copy is isomorphic to the real algebraic numbers. Proposition 21.29 now gives completeness. Finally the ordered-field axioms, existence of square roots of positive elements, and the root-existence axioms for all odd-degree polynomials give an effective axiomatization of real-closed ordered fields. Enumerating proofs of a sentence and its negation until one appears decides the consistent complete theory.
