# Theorem 17.2 — Löb's theorem

**Label:** Theorem 17.2

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch17-unprovability-of-consistency.tex#L21)

**Status:** Solved

Write $\Box A$ for $Pr(\overline{\ulcorner A\urcorner})$ and work in $\Gamma$. Substituting a numeral into a coded formula is elementary by the coding operations of Chapter 10, using a fixed default on malformed inputs. Strong representability on numerals therefore yields the diagonal sentence $D$ satisfying $D\leftrightarrow(\Box D\to\varphi)$, by applying the representing operation to the code of the open formula and itself.

Necessitate $D\to(\Box D\to\varphi)$ by (i). Two applications of (iii) yield $\Box D\to(\Box\Box D\to\Box\varphi)$. By (ii) we get $\Box D\to\Box\varphi$. The assumed reflection for $\varphi$ gives $\Box D\to\varphi$, so the reverse fixed-point implication yields $D$. Applying (i) gives $\Box D$, and modus ponens gives $\varphi$.
