# Definition 16.9. — Justification of the first definitional expansion

**Label:** Definition 16.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L178)

**Status:** Solved

The empty-set axiom gives existence of $0$, and extensionality gives uniqueness. The adjunction axiom gives $\operatorname{Op}(x,y)$ with members exactly those of $x$ together with $y$, again unique by extensionality. Hence $\{x\}=\operatorname{Op}(0,x)$, $\{x,y\}=\operatorname{Op}(\{x\},y)$ and $Ux=\operatorname{Op}(x,x)$ are uniquely defined total operations. Their membership conditions follow by substitution.

The new predicates $\subseteq$, $\operatorname{Trans}$ and $J$ are explicitly defined by the displayed old-language formulas. In particular $Jz$ states that for every $x\subseteq z$ and every $y$ the intersection of $x$ with $y$ exists. If $Jz$ and $x\subseteq z$ hold, this gives a unique intersection by extensionality. Otherwise the prescribed output is uniquely $0$. These exclusive and exhaustive cases justify the total ternary operation $x\cap_z y$ without assuming unrestricted intersection existence. Thus all nine clauses constitute successive definitional extensions.
