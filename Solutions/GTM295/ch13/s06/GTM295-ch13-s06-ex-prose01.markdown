# GTM295 · Cycle sums in the proof of Theorem 13.27

- **Statement:** [Unnumbered exercise, line 58](../../../../ConvertedLatex%28EN%29/GTM295/chapters/ch13-s04-ss13-ergodic-theorems.tex#L58)
- **Status:** Solved

Fix $0\le i<k$. On $\{T_k=m\}$ the return times $T_i,T_{i+1}$ are at most $m$. Split this event according to their values $r,s$, with $0\le r<s\le m$. Every piece belongs to $\mathfrak F_m$ by the stopping-time property. On that piece $Z_i(f)=\sum_{j=r}^{s-1}f(\mathbf X_j)$ is determined by observations through $m$. Thus each Borel preimage sliced at $T_k=m$ belongs to $\mathfrak F_m$. The sums are full-path measurable by the same countable splitting, defining missing cycles as zero on exceptional paths (recurrence ensures finite returns almost surely). This gives $\mathfrak F_{T_k}$-measurability for every indicated cycle.
