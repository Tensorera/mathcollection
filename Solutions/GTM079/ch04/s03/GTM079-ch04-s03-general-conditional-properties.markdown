# §4.3 — extension of Theorem 4.3 to general conditioning

**Label:** §4.3 — extension of Theorem 4.3 to general conditioning

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L208-L222) · [Properties (i)–(x)](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L44-L70)

Keep the algebras whose uncertainty is measured finite. Allow the conditioning sigma-algebra $\mathcal F$ to be arbitrary. Let $s(t)=-t\log t$ with $s(0)=0$, and write $p_i=E(\chi_{A_i}\mid\mathcal F)$ and $r_{ij}=E(\chi_{A_i\cap C_j}\mid\mathcal F)$ for atoms of finite algebras $\mathcal A,\mathcal C$.

**(i)** We have $\sum_jr_{ij}=p_i$. Set $q_{ij}=r_{ij}/p_i$ where $p_i>0$ and set it to zero elsewhere. The function $\sum_i\chi_{A_i}q_{ij}$ is a version of $E(\chi_{C_j}\mid\mathcal A\vee\mathcal F)$. Indeed its integral over $A_i\cap F$ for $F\in\mathcal F$ is $\int_Fp_iq_{ij}\,dm=\int_Fr_{ij}\,dm=m(F\cap A_i\cap C_j)$. These tests suffice because such sets generate the joined algebra by finite unions. Pointwise entropy decomposition gives $\sum_{i,j}s(r_{ij})=\sum_i s(p_i)+\sum_i p_i\sum_j s(q_{ij})$. Integration and the conditional-expectation identity on $A_i$ give the chain rule

```math
H(\mathcal A\vee\mathcal C\mid\mathcal F)=H(\mathcal A\mid\mathcal F)+H(\mathcal C\mid\mathcal A\vee\mathcal F).
```

**(ii)** Trivial conditioning recovers the unconditional chain rule.

**(iii)–(iv)** If $\mathcal A\subseteq\mathcal C$, their join equals $\mathcal C$. The chain rule and nonnegativity of the remaining entropy give monotonicity in the finite algebra being measured. Trivial conditioning gives its unconditional form.

**(v)–(vi)** If $\mathcal F\subseteq\mathcal G$, the tower property gives $E(\chi_{A_i}\mid\mathcal F)=E(E(\chi_{A_i}\mid\mathcal G)\mid\mathcal F)$. Conditional Jensen for concave $s$ shows that the entropy sum for $\mathcal F$ has integral at least the integral of the entropy sum for $\mathcal G$. With $\mathcal F$ trivial this gives $H(\mathcal A)\ge H(\mathcal A\mid\mathcal G)$.

**(vii)–(viii)** In the conditional chain rule replace $H(\mathcal C\mid\mathcal A\vee\mathcal F)$ by its upper bound $H(\mathcal C\mid\mathcal F)$ from (v). This gives conditional subadditivity. Trivial conditioning gives unconditional subadditivity.

**(ix)–(x)** For measure-preserving $T$, $E(\chi_{T^{-1}A_i}\mid T^{-1}\mathcal F)=p_i\circ T$ almost everywhere. The right side is measurable for the required algebra, and its integral over $T^{-1}F$ equals $\int_Fp_i\,dm=m(F\cap A_i)=m(T^{-1}F\cap T^{-1}A_i)$. Substituting these versions and using preservation of integrals proves the conditional pullback identity. Trivial conditioning proves the unconditional one.

These direct arguments require neither a countable basis nor invertibility of $T$. Definition 4.8 requires the first algebra in each conditional entropy to be finite, which is the scope of the extension here.
