# GTM027 · Chapter 3 · F

- **Statement:** [ch03-ex01-problems.tex, F](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch03-ex01-problems.tex)
- **Status:** Solved

(a) The printed inequality is reversed. Constant zero converges to one in this topology. Use the extended limsup $L=\inf_n\sup_{m\ge n}S_m$, coinciding with the stated decreasing limit when defined. The real-only definition can fail, e.g. for $-n$. Eventual membership below every $a>s$ implies $L\le a$ for each such $a$, hence $L\le s$. Conversely this bound gives a tail supremum below each $a>s$.

(b) Inverse images of strict lower rays are exactly complements of the closed superlevel sets. Apply the net criterion with corrected (a), using extended values as needed.

(c) Near $x$ each function is below its value plus $\epsilon$, so the sum is below its value plus $2\epsilon$. Positive scaling rescales thresholds and zero gives a constant.

(d) Each superlevel set is the intersection of corresponding closed superlevel sets.

(e) The indicated decreasing bounded net tends to its infimum $h(x)$ by 2.F. This dominates $f(x)$. If $h(x)<a$, some open neighborhood has supremum below $a$, forcing $h<a$ throughout. Any upper semicontinuous majorant $g$ bounds $f$ locally by $g(x)+\epsilon$, hence $h(x)\le g(x)$.

(f) Oscillation is a sum of two upper envelopes, so apply (c). Continuity makes the upper and lower local bounds approach $f(x)$ by the neighborhood criterion. Conversely if they coincide they equal the intervening $f(x)$, and intersecting neighborhoods realizing each bound within $\epsilon$ proves continuity.

(g) For $f(x)<a$ the open region $t<a$ contains the entire slice. Upper semicontinuity gives a saturated open neighborhood inside that region. Pull back along the continuous zero section to obtain a neighborhood where $f<a$. Conversely an open set containing the slice contains a relative rectangle $U\times[0,f(x)+\delta)$ intersected with $G$ by covering the compact vertical interval with finitely many ambient open rectangles and intersecting their horizontal factors (their vertical union extends past the endpoint). Shrink $U$ by $f<f(x)+\delta$ to obtain complete slices.
