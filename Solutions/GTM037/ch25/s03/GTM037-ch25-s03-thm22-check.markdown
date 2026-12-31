# Theorem 25.22 — Positive axioms and surjective homomorphisms

**Label:** Theorem 25.22

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch25-s03-positive-sentences.tex#L32)

**Status:** Solved

Positive formulas pass along surjective homomorphisms by induction. Terms commute with the map, giving the atomic cases. Conjunction and disjunction preserve the implication, existential witnesses map forward, and every element for a universal quantifier has a preimage. Thus (i) implies (ii).

Conversely assume (ii) and consistent $\Gamma$. If $B_0$ satisfies every positive consequence, 25.21 yields $A_0\models\Gamma$ with $A_0\mathrel{\mathrm{pos}}B_0$. Apply 25.19 to get $B_1\succcurlyeq B_0$ and $f_0:A_0\to B_1$ preserving all positive truths with parameters. In the language naming those parameters apply 25.20 to obtain $A_1\succcurlyeq A_0$ and representatives $g_1(b)$ for $b\in B_1$ with positive transfer to the corresponding $b$, retaining the old pairs $(a,f_0(a))$.

Repeat. At stage $n\ge1$, apply 25.19 in the language naming the old pairs and $(g_n(b),b)$ to obtain $B_{n+1}\succcurlyeq B_n$ and $f_n:A_n\to B_{n+1}$. Preservation of names gives $f_n|_{A_{n-1}}=f_{n-1}$ and $f_n(g_n(b))=b$ for every $b\in B_n$. Applying 25.20 with the pairs $(a,f_n(a))$ named gives the next elementary source extension and representatives. The union of the $f_n$ is a homomorphism since every finite tuple lies at one stage. It is onto since every target element belongs to some $B_n$ with $n\ge1$. Both unions are elementary extensions of their initial structures. The source union models $\Gamma$, so by (ii) the target union and hence $B_0$ model $\Gamma$.

Under the literal syntax of 25.18 the inconsistent case is a counterexample. The empty class is image-closed, whereas the one-element structure with all relations full satisfies every positive sentence. Admitting positive $\bot$ or requiring consistency fixes this exception.
