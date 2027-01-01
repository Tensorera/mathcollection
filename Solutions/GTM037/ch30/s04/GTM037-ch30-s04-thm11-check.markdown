# Theorem 30.11 — Coding weak second-order models in omega logic

**Label:** Theorem 30.11.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L269)

**Status:** Solved

Use $N,c_n,R,S$ and the translation of lines 274–279. Require the names to be distinct members of $N$, $R(u,b)\to N(u)$ and $S(u,b,x)\to R(u,b)$. For each $n$ add the two schemes

$$\forall b\bigl(R(c_n,b)\to\exists x_0\cdots x_{n-1}\forall z(S(c_n,b,z)\to\bigvee_{i<n}z=x_i)\bigr),$$

$$\forall x_0\cdots x_{n-1}\exists b\bigl(R(c_n,b)\land\forall z(S(c_n,b,z)\leftrightarrow\bigvee_{i<n}z=x_i)\bigr).$$

Use the false disjunction for $n=0$. Add all $\varphi^*$ for $\varphi\in\Theta$. In any omega-model each admissible pair has a finite section by the first scheme and exhaustion of $N$ by the names. Every finite subset is a section by the second scheme, including the empty set. Membership is expressed by $S$, so induction on formulas identifies weak satisfaction with translated satisfaction. Thus every reduct satisfies $\Theta$.

Conversely, for infinite $A$ choose an injection $a:\omega\to A$ and a bijection $f:A\to[A]^{<\omega}$. Interpret $N$ as the range of $a$, $c_n$ as $a(n)$, $R(a(n),b)$ as $|f(b)|\le n$, and $S(a(n),b,z)$ as $R(a(n),b)\land z\in f(b)$. All remaining pairs and triples are false. The two schemes hold and the same induction supplies the translations. This establishes omega-projectivity. The displayed source axioms require correction because their unrestricted existence and extensionality clauses do not hold in this coding.
