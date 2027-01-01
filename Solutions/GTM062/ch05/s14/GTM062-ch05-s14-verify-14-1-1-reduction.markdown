# 14.1.1. Theorem. Reduction properties (1)–(6).

**Label:** 14.1.1. Theorem. Reduction properties (1)–(6).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch05-s14-ss01-definition.tex#L51)

**Status:** Solved

Process a word from right to left, keeping a reduced suffix. When a letter $a$ is read, remove the initial letter of the suffix if it is $a^{-1}$, and otherwise prepend $a$. This gives the stated reduction $\rho$.

(1) Each removal deletes an adjacent inverse pair, so $\rho(u)\sim u$.

(2) If $u$ is already reduced, the procedure never removes a letter and $\rho(u)\equiv u$.

(3) Processing $uv$ first processes exactly the suffix $v$, leaving $\rho(v)$. The remaining steps are precisely those for $u\rho(v)$.

(4) Put $r=\rho(u)$ and $a=x_i^\varepsilon$. If $r$ begins with $a$, write $r\equiv as$. Processing $a^{-1}$ removes the initial $a$, and processing $a$ restores it because $as$ was reduced. Otherwise processing $a^{-1}$ prepends it and the next $a$ removes it. Both cases give $\rho(aa^{-1}u)\equiv r$.

(5) By (3) and (4), $\rho(uaa^{-1}v)\equiv\rho(u\rho(aa^{-1}v))\equiv\rho(u\rho(v))\equiv\rho(uv)$.

(6) Reduce $u$ by its finite sequence of deletions while leaving the suffix $v$ in place. Each deletion preserves the reduction of the whole word by (5). Consequently $\rho(uv)\equiv\rho(\rho(u)v)\equiv\rho(\rho(u)\rho(v))$ by (3).

In particular insertion or deletion anywhere preserves $\rho$, and equivalent reduced words are identical by (2).
