# Boundary distortion of polar sets by starlike maps

[Read the paper](output/pdf/paper.pdf) · [LaTeX source](paper.tex) · [Proof audit](AUDIT.md) · [Literature search](LITERATURE.md)

### Pommerenke's boundary-length question

[Hayman and Lingham, Problem 6.55](https://arxiv.org/pdf/1809.07200#page=139) records a question dating to [1977](https://doi.org/10.1112/blms/9.2.129). Must a normalized bounded starlike function send a set of logarithmic capacity zero on the unit circle to a set of zero length? What if the original set has zero logarithmic measure?

**The proposed answer to both questions is no.** A single example has both null properties and its image has Hausdorff dimension two. That image still has planar area zero. The function extends homeomorphically to the closed disk.

### Two results

For the gauges $h_s(r)=(\log(1/r))^{-s}$ near zero, write $\dim_{\log}$ for the associated critical exponent. The paper proves

$$
\dim_{\mathrm H} f(E)\le \min\{2,1+\dim_{\log} E\}.
$$

- For every $0<d\le1$ the construction attains $1+d$ with a polar compact set of logarithmic dimension $d$ and zero $h_d$ measure. Taking $d=1$ answers the original question.
- A Borel subset of the circle has zero-length image under **every** bounded normalized starlike map exactly when it is countable. From any uncountable Borel set one can select a compact subset of logarithmic dimension zero whose image under a suitable map has non-$\sigma$-finite length. This also attains the dimension bound at zero.

The examples can be made arbitrarily close to the identity uniformly, with starlikeness of any fixed order less than one. The first theorem uses a Cantor set with prescribed scales. The second uses a separate construction inside a given perfect set.

### Guide to the proof

Page 2 bounds how much the angle can change. Page 3 gives the shorter counterexample using an ordinary binary expansion for the log radius. Pages 4–6 give the optimal dimension construction. A small fraction of the binary digits controls the radius. The full sequence separates the arguments.

### Checks and status

An AI-assisted research draft by [Letian Cheng](https://orcid.org/0009-0000-6761-4654). The proof is unconditional and has been checked internally. It awaits independent mathematical review. No formal verification or claim of certified priority is made.

Run `python check.py` with Python 3.10 or later to test the finite algebra and conditional digit counts using exact arithmetic. The proof of the infinite construction is analytic. To rebuild the PDF, install pdfLaTeX with the packages in the preamble, PyMuPDF, pypdf and reportlab, then run `python build.py`.
