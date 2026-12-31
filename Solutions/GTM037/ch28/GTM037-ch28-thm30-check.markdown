# Theorem 28.30. — Uniqueness of uncountable special models

**Label:** Theorem 28.30.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L439)

**Status:** Solved

Let $\kappa=|A|=|C|$. For successor $\kappa$ the structures are saturated, so 28.22 applies. Otherwise use special chains $A_\mu,C_\mu$ for cardinals $\mu<\kappa$. Each stage is elementary in the corresponding union. Assign each element of either structure a task of including it in the domain or range of a partial elementary map. Give a task rank $\mu$ at which its element belongs to the corresponding stage.

Schedule the $\kappa$ tasks at distinct ordinals $\alpha<\kappa$ satisfying $|\alpha|\ge\mu$ for their respective ranks. This is possible by well-ordering the tasks and recursively choosing an unused ordinal at least the initial ordinal $\mu$. Each such tail has size $\kappa$ and fewer than $\kappa$ positions have been used. Leave unused positions idle.

At position $\alpha$ put $\nu=\max(\aleph_0,|\alpha|)<\kappa$. All previously paired elements lie in $A_\nu,C_\nu$ by monotonicity of these indices. For a domain task take the complete unary type of the specified element over the current domain in $A$ and transport its parameters along the partial elementary map. Its finite existential requirements hold in $C$ and hence in $C_\nu$ by elementarity. There are at most $|\alpha|$ parameters, so $\nu^+$-saturation gives a realization in $C_\nu$. The extended map is partial elementary. Range tasks apply the same construction to the inverse. Skip tasks already met and unite the maps at limits, where finite tuples ensure elementarity persists.

Every task is met and the resulting union is a bijective elementary map. This proves isomorphism without assuming regularity of $\kappa$ or any bound on the sizes of individual special-chain stages.
