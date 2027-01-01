# Theorem 15.8. — Uniform independent sentences

**Label:** Theorem 15.8.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L36)

**Status:** Solved

Let $A$ be the theorem codes of $\Gamma$ and $B$ the codes of sentences whose negations belong to $\Gamma$. Fix a total recursive productive function $p$ for $(A,B)$. Given $e$, uniformly construct indices $a(e),b(e)$ for

$$U_e=W_e\cup(\omega\setminus\mathrm{SentCodes}),\qquad V_e=\{\ulcorner\theta\urcorner:\theta\text{ a sentence and }\ulcorner\neg\theta\urcorner\in W_e\}.$$

These indices exist effectively by the parameter theorem, since sentence recognition and negation coding are recursive. Put $h(e)=p(a(e),b(e))$.

Whenever $W_e$ is the theorem-code set of a consistent extension $\Delta$ of $\Gamma$, we have $A\subseteq U_e$, $B\subseteq V_e$ and $U_e\cap V_e=\varnothing$. The output avoids both sets. Since all nonsentence codes belong to $U_e$, it codes a sentence $\theta$. Avoidance of $U_e$ means $\theta\notin\Delta$, and avoidance of $V_e$ means $\neg\theta\notin\Delta$. The function is total recursive independently of whether an arbitrary index satisfies the promised hypothesis.
