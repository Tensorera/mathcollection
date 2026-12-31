# Lemma 2.27

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s16-inverse-image-sheaves.tex#L16)

**Label:** Lemma 2.27

**Status:** Solved

Given $u:\mathcal G\to\psi_*\mathcal F$, define $k(u)=\rho_{\mathcal F}\circ\psi^*u$. Concretely, for a local inverse-image section represented on $U\subseteq\psi^{-1}V$ by $a\in\mathcal G(V)$, its image is $u_V(a)|_U$. Equality of representative germs implies agreement of the images on a neighborhood of each point, by naturality of $u$. The sheaf axiom then gives a well-defined image on arbitrary sections.

For $u=\mathrm{id}_{\psi_*\mathcal F}$ this sends the canonical inverse-image representative of $b\in\mathcal F(\psi^{-1}V)$ back to $b$ itself. Thus $h(\rho_{\mathcal F})=\mathrm{id}$. More generally $h(k(u))_V(a)=u_V(a)$ by the same calculation. If $\theta:\psi^*\mathcal G\to\mathcal F$, then $k(h(\theta))$ agrees with $\theta$ on every basic representative by compatibility of $\theta$ with restriction. Every section is locally of this form, proving equality everywhere. Both constructions respect the group operations whenever the sheaves carry them.
