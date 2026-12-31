# Proposition 14.10 — Axiomatizability and omega-consistency of R

**Label:** Proposition 14.10

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L163)

**Status:** Solved

**(i)** The five axiom families of 14.9 are recursive sets of sentence codes. Parse an input and test the finitely many possible schemas. Numerals are recognized by counting successor symbols above zero. For the addition and multiplication schemas compute the corresponding integer result and compare with the output numeral. For the inequality schema compare the two indices. For the bounded enumeration and comparability schemas reconstruct the prescribed formula from the displayed bound and compare the finite words. These tests decide their finite union, which axiomatizes $R$.

**(ii)** The ordinary natural-number structure satisfies every axiom. In particular the defined order $u\le v$ means that some natural $w$ satisfies $w+u=v$, which is the usual order. If $\varphi(\mathbf n)\in R$ for every natural $n$, the standard model satisfies every such instance. Its domain consists precisely of the values of these numerals, so it satisfies $\forall x\varphi(x)$. Therefore $\exists x\neg\varphi(x)$ cannot belong to $R$. This is $\omega$-consistency. The final occurrence of $\Gamma$ in the printed proof should read $R$.
