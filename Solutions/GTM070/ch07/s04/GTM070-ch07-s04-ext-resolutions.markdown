# §4. Independence and equivalence of the two definitions of Ext

**Label:** §4. Independence and equivalence of the two definitions of Ext

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch07-s04-the-universal-coefficient-theorem-for-cohomology-groups.tex#L146-L166)

Write the resolutions as $0\to F_1\xrightarrow{d}F_0\xrightarrow{p}A\to0$ and $0\to B\xrightarrow{i}D_0\xrightarrow{r}D_1\to0$. For $a:F_1\to B$, injectivity extends $ia$ to $t:F_0\to D_0$ with $td=ia$. Then $rt$ kills $dF_1$, so $rt=bp$ for a unique $b:A\to D_1$. Send $[a]$ to $[b]$.

Two extensions differ by $sp$ for $s:A\to D_0$, hence change $b$ by $rs$. Replacing $a$ by $a+cd$ permits replacing $t$ by $t+ic$, leaving $b$ unchanged. Sums of choices work for sums, so the map is additive.

Conversely, lift $bp$ to $t$ by freeness of $F_0$. Then $td=ia$ uniquely. Changing the lift by $ic$ changes $a$ by $cd$, and replacing $b$ by $b+rs$ permits $t+sp$, leaving $a$ unchanged. These constructions are inverse because the same $t$ works both ways. Holding one resolution fixed compares any two choices of the other. Compatibility with resolution maps follows by precomposing or postcomposing $t$ with the corresponding degree-zero map, so the comparisons are canonical.
