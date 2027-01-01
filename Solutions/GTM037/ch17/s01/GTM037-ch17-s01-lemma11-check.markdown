# Lemma 17.11. — Positive introspection

**Label:** Lemma 17.11.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch17-unprovability-of-consistency.tex#L555)

**Status:** Solved

Put $a=\ulcorner\psi\urcorner$ and write the proof relation as $R_F$. Inside $\Gamma$ assume $Prf(\bar a,p)$. Then $F(\bar a,p)=1$. By 17.10 there exists a coded proof that $F$ applied to the numeral terms for $a,p$ equals the numeral for $F(\bar a,p)$. Substitution of the assumed value changes the latter code to $Nm(1)$. Instantiate the fixed defining equivalence for $R_F$ on those two term codes and append modus ponens. This gives a coded proof of the proof relation on the two numerals. Append existential introduction on its second argument, using the term coded by $Nm(p)$. The resulting last formula is $Pr(\bar a)$ by (12). These proof extensions are uniform by 17.9, so existential elimination on $p$ gives $Pr(\bar a)\to Pr(\overline{\ulcorner Pr(\bar a)\urcorner})$.
