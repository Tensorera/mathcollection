# Theorem 13.5 and Corollary 13.6 — Successor decision procedures

**Label:** Theorem 13.5. and Corollary 13.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s14-the-theory-of-omega-s.tex#L95) · [Corollary](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s14-the-theory-of-omega-s.tex#L112)

**Status:** Solved

First test whether the input is a sentence of the effective language. Reject invalid codes. Apply Lemma 13.4 to a sentence $\varphi$. The resulting Boolean combination has no free variables. A basic equation $s^m v_i=t$ with $v_i$ absent from $t$ necessarily has a free variable, so the only remaining basic sentence is $0=0$. Evaluate the finite Boolean expression with that atom assigned truth. Equivalence in $(\omega,s,0)$ shows that the output decides membership in $\Gamma_1$.

For the language containing successor alone, test that the sentence uses no zero constant and regard it as a sentence of the larger language. Its truth is unchanged upon adding the interpretation of zero, since it never mentions that symbol. The same decision algorithm therefore decides the theory of $(\omega,s)$.
