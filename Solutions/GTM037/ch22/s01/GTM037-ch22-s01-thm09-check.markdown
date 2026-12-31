# Theorem 22.9. — Reznikoff's independent axiomatization theorem

**Label:** Theorem 22.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L410)

**Status:** Solved

Use 22.6 for countable languages. Otherwise write $C(\varphi)$ for the finite set of nonlogical symbols in $\varphi$. Starting with $n=0$, put $\Delta_n=\{\varphi\in\Gamma:|C(\varphi)|=n\text{ and }\bigcup_{i<n}\Delta_i\not\models\varphi\}$. Let $D=\bigcup_{n<\omega}\Delta_n$.

Every $\varphi\in\Gamma$ with $n$ symbols either belongs to $\Delta_n$ or follows from earlier stages. Hence $D$ axiomatizes $\Gamma$. Furthermore, if $\varphi\in\Delta_n$ and $\chi\in\Gamma$ uses fewer than $n$ symbols, the earlier stages entail $\chi$. Thus $\chi$ cannot entail $\varphi$, by the definition of $\Delta_n$.

Suppose a finite conjunction $\alpha$ of members of $D$ entails $\varphi\in D$ while omitting a symbol of $\varphi$. Craig interpolation gives $\alpha\models\chi\models\varphi$ with $C(\chi)\subseteq C(\alpha)\cap C(\varphi)$. Because $\Gamma$ is deductively closed and entails $\alpha$, it contains $\chi$. The omitted symbol gives $|C(\chi)|<|C(\varphi)|$, contradicting the preceding paragraph. Thus $D$ satisfies 22.8(i), and that lemma supplies an independent axiomatization of $\Gamma$.
