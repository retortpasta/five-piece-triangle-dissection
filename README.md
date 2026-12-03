# Two right triangles at dissection distance five

**Yusuke Saito** · 3 December 2026 · Research note, not peer reviewed  
[Illustrated paper (PDF)](paper/main.pdf) · [日本語解説](README.ja.md) · [Exact verifier](verify.py)

A right triangle with legs **3000 and 3** can be cut and reassembled into a right triangle with legs **9000 and 1**. Both have area 4500. **Exactly five pieces are required.** This answers the five-piece case of Nandakumar R.'s 2020 question about prescribed minimum dissection sizes for pairs of triangles. [Original question](https://mathoverflow.net/questions/350735/on-dissecting-a-triangle-into-another-triangle)

![The two labeled tilings. Matching numbers denote congruent pieces. Both panels use a vertical exaggeration of 1000.](figures/dissection.png)

## The five-piece construction

Scale both physical triangles by $1/3000$. The source now has legs $1,h$ and the target has legs $3,h/3$, where $h=1/1000$. Draw them using display coordinates $(x,v)=(x,y/h)$. In the source, cut horizontally at $v=1/3$ and $v=2/3$. Cut the lower strip along the segment from $(0,1/9)$ to $(1,0)$ and the middle strip from $(0,5/9)$ to $(1/2,1/2)$.

Pieces 1, 3 and 5 translate into position. Pieces 2 and 4 make half-turns. The table in the paper gives the vertices and individual motions, which preserve Euclidean distance in physical coordinates. [Construction and proof](paper/main.pdf)

## Two strips rule out four pieces

The target's vertical height at position $x$ is $h(3-x)/9$. If four pieces could be assembled there, the last two in order of leftmost target coordinate would have to start past $0.998$ and $1.999$ respectively. Each piece has diameter less than $1.001$, and together they must cover a span of length 3.

Consider the part of the source with $x\le 0.02$. Each piece's share of that strip can span less than $0.02004$ horizontally after moving. Bounding the area by this width times the available target height forces the first two pieces to carry points from the strip to $x<0.12$.

Now enlarge the source strip to $x\le 0.25$. Its diameter is less than $0.251$, so the first two pieces' shares of this larger strip must lie together at $x<0.371$. The two remaining shares are farther to the right, where the target is shallower. The four shares can occupy at most $0.207417h$ in total. The strip has area $7h/32=0.21875h$. This contradiction rules out four pieces, even allowing reflections.

Gerhard Paseman suggested applying rectangle dissections to triangles in the original discussion. The paper gives explicit cuts and a matching lower bound for this pair. The remaining cases for prescribed minima of six or more are outside its scope. [Original discussion](https://mathoverflow.net/questions/350735/on-dissecting-a-triangle-into-another-triangle) · [Three-piece note](https://github.com/retortpasta/triangle-dissection-distance) · [Four-piece note](https://github.com/retortpasta/four-piece-triangle-dissection)

## Reproduction

Run `python3 verify.py` with Python 3.10 or later to check the tilings and the area inequalities with rational arithmetic. The general geometric argument reducing all four-piece dissections to those inequalities is in the paper. To regenerate the figure, run `python3 figures/make_figure.py` with Inkscape installed. To compile the PDF, run `pdflatex main.tex` twice in `paper/` with TikZ installed. [LaTeX source](paper/main.tex) · [Figure source](figures/make_figure.py)

The paper and figures are licensed under [CC BY 4.0](LICENSE-docs). The verification and figure code are licensed under the [MIT License](LICENSE).
