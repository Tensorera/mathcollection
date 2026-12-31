# Lemma 26.41. — Simultaneous witnesses in an extended filter

**Label:** Lemma 26.41.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L1142)

**Status:** Solved

In (i) the assignment on the right must use $a_{\sigma j\delta}$ for formula $\varphi_\sigma$. With the printed common $a_{\nu j\delta}$, take a two-element structure, two copies of $v_0=v_1$ with parameter $v_1$ constantly zero and constantly one respectively, and a third formula $v_0=v_0$. For a finite set containing either equality choose an equality index as $\nu$, and otherwise choose the tautology. The printed (i) and (ii) hold, but the two demanded witness sets are disjoint and cannot both belong to a proper filter. The initial filters and families can be supplied by 26.34 and 26.35.

For the corrected assertion put $\kappa=\mathfrak n^\partial$, enumerate $A=\{c_\xi:\xi<\rho\}$ with $\rho<\kappa$, and write $B_\nu$ for the set in (ii). Choose $g_\nu:\mathfrak n\to\rho$ indexing a witness on $B_\nu$, arbitrarily elsewhere. By 26.38 delete at most $\mathfrak m$ members of $F$ to obtain a family $H$ consistent with $G=\{g_\nu:\nu<\mu\}$ and $D$. Choose $f\in H$, let $F'=H\setminus\{f\}$ and set $b(\delta)=c_{f(\delta)}$ when $f(\delta)<\rho$, using a fixed default otherwise. Generate $D'$ from $D$ and the sets $X_\nu$ in (iii) for this $b$.

For a finite list $M$ of requirements, take the index $\nu$ coding its conjunction by corrected (i). Given $Y\in D$ and a constant test on $F'$, consistency for $H,G,D$ gives a point of $Y\cap B_\nu$ satisfying that test and $f=g_\nu$. At this point $b$ witnesses $\varphi_\nu$ and therefore every requirement in $M$. Thus each remaining constant test meets every generator intersection of $D'$. This gives consistency with empty auxiliary family. The generator and deletion bounds follow from $|\mu|\le\mathfrak m$ and infinitude of $\mathfrak m$.
