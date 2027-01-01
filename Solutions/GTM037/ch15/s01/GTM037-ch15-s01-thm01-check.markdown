# Theorem 15.1 — Craig's axiomatization theorem

**Label:** Theorem 15.1

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-general-theory-of-undecidability.tex#L8)

**Status:** Solved

An elementary axiom set is recursive, giving (i) to (ii). A recursive axiom set yields a recursively enumerable theorem set by enumeration of proofs, giving (ii) to (iii).

Assume (iii). Choose an elementary function $f$ with range the sentence codes of $\Gamma$. One construction tests bounded computation histories of an enumerator and returns the recorded output when the history is correct, with a fixed logical theorem as default. This works because a theory contains logical theorems.

Let $P_k(\psi)$ denote a fixed parenthesization of the conjunction of $k\ge1$ copies of $\psi$. Take as axioms those sentences $\theta$ of code $u$ for which there are $x\le u$ and $1\le k\le u$ such that $f(x)$ codes a sentence $\psi$ and $\theta=P_k(\psi)$. This test is elementary. One can parse the input word and check its bounded conjunction pattern and identical constituent blocks by bounded quantification over its positions. All syntax tests are elementary in the effectivized language.

Each selected conjunction is a consequence of its constituent $\psi\in\Gamma$. Conversely for any $\psi\in\Gamma$ choose $x$ with $f(x)=g^+\psi$. The codes of the successive conjunctions increase without bound, since conjunction adds symbols and shifts the earlier word to larger primes. Choose $k$ with $g^+P_k(\psi)\ge x$. Its code also bounds its number of copies. Then $P_k(\psi)$ is a selected axiom and entails $\psi$. The selected elementary set therefore axiomatizes exactly $\Gamma$.
