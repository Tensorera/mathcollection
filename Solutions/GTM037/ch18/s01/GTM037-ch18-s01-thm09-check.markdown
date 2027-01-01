# Theorem 18.9. — Model existence and the omitted closure checks

**Label:** Theorem 18.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L102)

**Status:** Solved

Let $\kappa=|C|$. Enumerate sentences and primitive terms in $\kappa$ stages. Start with $\Gamma$. At stage $\alpha$ adjoin the enumerated sentence if permitted by $S$. If it is admitted and is a disjunction, adjoin an admissible disjunct by (C4). If it is existential, adjoin a witness by (C6). Add an equation naming the enumerated term by (C9), obtaining $\Delta_\alpha$, and pass to $f_\alpha(\Delta_\alpha)$. Take unions at limits. This separates the witness stage from the preceding stage, which share a superscript in the printed recursion.

For uncountable $\kappa$, support at stage $\alpha<\kappa$ has cardinal at most $|\operatorname{supp}\Gamma|+|\alpha|+\aleph_0$. At a successor this follows from admissibility and the finitely many explicit additions. At a limit it follows by taking the union of at most $|\alpha|$ sets of that bounded cardinality. This bound is strictly below $\kappa$, even when $\kappa$ is singular, so (C10) applies. For $\kappa=\aleph_0$ the intermediate stages are finite ordinals and (C11) holds there. Write $T$ for the final union.

Any finite set of members of $T$ occurs together at a stage. This proves (1) by (C1). If a sentence $\theta$ can be adjoined at a stage at or after its own enumeration, downward closure implies that it was admitted at its enumeration. Applying this observation to (C2), (C3), (C5), (C7) and (C8) proves (2), (3), (5), (7) and (8). In (8) the premise must be $\varphi(\tau)$ and the conclusion $\varphi(c)$, as in (C8). Every disjunction or existential in $T$ was admissible at its enumeration by (C0), so the explicit choices give (4) and (6). The naming stages give (9), and $\Gamma\subseteq f_\alpha(\Delta_\alpha)\subseteq T$ gives (10).

Define $c\sim d$ by $c=d\in T$. Symmetry follows from (7), transitivity by substituting into $d=e$, and reflexivity by naming $d$ and using symmetry and transitivity. Substitution one argument at a time makes membership invariant under equivalent names. Interpret relations on classes by membership of the corresponding atomic sentence. Interpret $O([\vec c])$ by $[d]$ whenever $d=O(\vec c)\in T$. Such a name exists by (9). Two possible names are equivalent by substituting into the other naming equation. Replacement of equivalent arguments preserves these equations, so both operations and relations are well defined.

For an atomic sentence or its negation in $T$, replace an innermost primitive term by its chosen name, using (8) on the entire signed sentence. This reduces the number of operation occurrences outside $C$ while preserving truth in the constructed structure. At zero occurrences the positive case follows from the definitions and the negative case from (1). This proves both (19) and (20).

Induct simultaneously on formulas for the positive and negative assertions of (21). Double negation uses (2). Positive conjunction uses (3), negative conjunction uses (2) and (4), correcting the reference to (3) in the text. Positive disjunction uses (4), negative disjunction uses (2) and (3). A universal sentence holds because every named instance holds by (5) and every element is named. A negated universal has a named counterexample by (2) and (6). Consequently every sentence of $T$ holds. The quotient has at most $\kappa$ elements and realizes every required $f_\alpha(\Delta_\alpha)$.
