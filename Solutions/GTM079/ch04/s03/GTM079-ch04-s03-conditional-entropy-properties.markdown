# Theorem 4.3 (i)–(x)

**Label:** Theorem 4.3 (i)–(x)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L44-L70)

Use atom indices $i,j,l$ for the outcomes of $\mathcal A,\mathcal C,\mathcal D$. Write $p_{ijl}$ for their joint probabilities, $p_{il}=\sum_jp_{ijl}$ and $p_l=\sum_ip_{il}$. Throughout, terms with zero joint probability contribute zero.

**(i)** For $p_{ijl}>0$ factor $p_{ijl}/p_l=(p_{il}/p_l)(p_{ijl}/p_{il})$. Taking negative logarithms, multiplying by $p_{ijl}$ and summing gives

```math
H(\mathcal A\vee\mathcal C\mid\mathcal D)=H(\mathcal A\mid\mathcal D)+H(\mathcal C\mid\mathcal A\vee\mathcal D).
```

Knowing $\mathcal D$, one can learn the joint outcome by first learning $\mathcal A$ and then what remains unknown about $\mathcal C$.

**(ii)** Taking $\mathcal D$ trivial gives $H(\mathcal A\vee\mathcal C)=H(\mathcal A)+H(\mathcal C\mid\mathcal A)$. This is the same two-stage experiment without prior information. The label `(11)` on line 48 is the second item.

**(iii)** If $\mathcal A\subseteq\mathcal C$, their join is $\mathcal C$. Part (i) expresses $H(\mathcal C\mid\mathcal D)$ as $H(\mathcal A\mid\mathcal D)$ plus a nonnegative conditional entropy. A finer outcome includes the information in its coarsening.

**(iv)** Trivial conditioning in (iii) gives $H(\mathcal A)\le H(\mathcal C)$. Recording a finer outcome cannot reduce the information gained.

**(v)** If $\mathcal C\subseteq\mathcal D$, each positive $\mathcal C$-atom is partitioned by $\mathcal D$-atoms. Its conditional $\mathcal A$ distribution is the weighted average of theirs, with weights given by their relative probabilities. Concavity of $-t\log t$ applied coordinatewise shows its entropy is at least the corresponding average entropy. Multiply by the coarse atom's probability and sum to obtain $H(\mathcal A\mid\mathcal C)\ge H(\mathcal A\mid\mathcal D)$. Additional knowledge reduces expected remaining uncertainty.

**(vi)** Taking $\mathcal C$ trivial in (v) gives $H(\mathcal A)\ge H(\mathcal A\mid\mathcal D)$. Information about $\mathcal D$ cannot increase average uncertainty about $\mathcal A$.

**(vii)** In (i), part (v) gives $H(\mathcal C\mid\mathcal A\vee\mathcal D)\le H(\mathcal C\mid\mathcal D)$. This proves conditional subadditivity. Learning the two outcomes jointly avoids counting their shared information twice. The argument applies to any first finite algebra, including the symbol $\mathcal S$ used on line 58.

**(viii)** Set $\mathcal D$ trivial in (vii). Then $H(\mathcal A\vee\mathcal C)\le H(\mathcal A)+H(\mathcal C)$. Joint uncertainty cannot exceed the sum of the individual uncertainties.

**(ix)** Under a measure-preserving $T$, the probabilities of $T^{-1}C_j$ and $T^{-1}A_i\cap T^{-1}C_j=T^{-1}(A_i\cap C_j)$ equal their original probabilities. The conditional distributions and averaging weights are unchanged. Hence $H(T^{-1}\mathcal A\mid T^{-1}\mathcal C)=H(\mathcal A\mid\mathcal C)$. Observing both experiments after applying $T$ preserves their joint law.

**(x)** Taking trivial conditioning in (ix) gives $H(T^{-1}\mathcal A)=H(\mathcal A)$. The distribution of a single experiment is likewise unchanged. Neither pullback identity needs invertibility.
