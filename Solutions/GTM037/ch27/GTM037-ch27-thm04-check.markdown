# Theorem 27.4 — Omitting types

**Label:** Theorem 27.4

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch27-types.tex#L57)

**Status:** Solved

Given (i), put $\Gamma'=\operatorname{Th}A$ for the omitting model. If $\exists\bar x\,\psi$ is consistent with this complete theory, it holds in $A$. A witnessing tuple fails some $\varphi\in\Delta_n$, and therefore witnesses $\exists\bar x(\psi\land\neg\varphi)$ in $A$. This gives (ii).

Conversely fix $\Gamma'$ as in (ii), add countably many fresh constants and build finite sets of extra sentences maintaining consistency with $\Gamma'$. Enumerate all tasks of deciding a sentence, providing a Henkin witness for an existential sentence, and, for each $n\in N$ and each length-$n$ tuple of closed terms $\bar t$, forcing failure of some member of $\Delta_n$ at $\bar t$. There are countably many tasks. Decisions are possible by consistency. For a witness task add $\exists x\,\eta(x)\to\eta(c)$ with a fresh constant $c$, preserving consistency by interpreting $c$ as a witness when needed.

At an omission task let $\sigma$ conjoin the current finite conditions. Replace all new constants in $\sigma,\bar t$ by distinct variables $\bar z$, and form $\psi(\bar x)=\exists\bar z(\sigma(\bar z)\land\bigwedge_{i<n}x_i=t_i(\bar z))$. Its existential closure is consistent with $\Gamma'$. By (ii) it has a realization failing some $\varphi\in\Delta_n$. Interpret the new constants by the corresponding witnesses for $\bar z$, proving that adjoining $\neg\varphi(\bar t)$ preserves consistency. This also handles repeated terms and the empty tuple.

The union with $\Gamma'$ is consistent by compactness and decides every sentence. Its Henkin term model is countable, satisfies $\Gamma'$ by the truth lemma, and every tuple has closed-term representatives. The corresponding omission task ensures it fails a member of the specified set. Its reduct proves (i).
