# Theorem 15.20. — Diagonal fixed point

**Label:** Theorem 15.20.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L367)

**Status:** Solved

Define a total recursive function $d$ by sending the code $n$ of a formula $A(v_0)$ with no other free variable to the code of $A(\mathbf n)$, and returning a fixed default on invalid inputs. Syntax recognition and numeral substitution are effective. By hypothesis a formula $D(u,w)$ syntactically defines $d$ in $\Gamma$.

For the given $\varphi$ form $\theta(u)=\exists w(D(u,w)\wedge\varphi(w))$, renaming all bound variables to avoid capture. Let $a=\ulcorner\theta\urcorner$, put $\psi=\theta(\mathbf a)$ and let $b=\ulcorner\psi\urcorner=d(a)$. The defining clauses give $\Gamma\models D(\mathbf a,\mathbf b)$ and $\Gamma\models\forall w(D(\mathbf a,w)\to w=\mathbf b)$.

If $\varphi(\mathbf b)$ holds, the witness $\mathbf b$ proves $\psi$. Conversely any witness of $\psi$ equals $\mathbf b$ by the uniqueness clause, and equality replacement gives $\varphi(\mathbf b)$. Thus $\Gamma\models\psi\leftrightarrow\varphi(\overline{\ulcorner\psi\urcorner})$, the desired fixed point.
