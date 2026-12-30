# Shared slide style guide

This guide is authoritative for reusable RevealJS conventions in `classlib`
consumers. It provides the teaching-deck baseline; research talks may define a
shared profile where their needs genuinely differ. Consumer repositories
should record only deck structure, terminology, notation, local components,
and intentional exceptions.

For specialized diagrams, also follow
[`revealjs-diagram-construction.md`](revealjs-diagram-construction.md).

## Slide writing

- Slides prompt spoken explanation; they are not prose documents.
- Write punch points: short phrases, compact clauses, and equations that the
  audience can scan while listening. Avoid paragraph-shaped exposition and
  sequences of complete explanatory sentences.
- Omit terminal periods from visible slide prose, bullets, and exercise prompts,
  including punctuation before a closing HTML tag. A complete sentence does
  not need a final period on a slide. Keep periods required by mathematics,
  abbreviations, quotations, or citations; presenter notes may use ordinary
  prose punctuation. Use complete sentences only when precision genuinely
  requires them, as in definitions, policies, quotations, or warnings.
- Preserve mathematical precision while removing words that add little
  information.
- Never use boldface for emphasis in slide prose. Highlight a short term or
  phrase with `[key concept]{.alert}`; use `.key-point` or `.main-message` for
  a complete takeaway. Bold mathematical vector glyphs remain appropriate;
  write them with the consumer's vector notation or macro.
- Before finishing a deck edit, inspect the changed slide source for Markdown
  `**...**` or `__...__`, HTML `<b>` or `<strong>`, and LaTeX `\textbf{...}`.
  Replace prose-emphasis uses with the semantic highlight style; retain only
  mathematical bold notation or an explicitly documented exception.
- Keep links visibly identifiable; do not color an entire link as an alert.
- Prefer `\implies` to `\Rightarrow` for mathematical implication.
- Use progressive disclosure only when it improves understanding.

## RevealJS heading structure

- Use `#` for a major section and `##` for an individual slide.
- Use `###` within a `##` slide only for a real third-level heading; use
  `####` only for genuinely subordinate labels.
- Do not place `###` directly after `#`; begin the individual slide with `##`.
- Use raw `<h3>` or `.h3` for heading-like styling without hierarchy changes.
- Use title case for `#` headings and sentence case for `##` and `###`, apart
  from proper nouns, acronyms, and mathematical notation.

## Teaching-deck navigation

A teaching deck should show its place in the larger sequence and its internal
structure. The standard opening pattern is:

1. A generated title slide identifying the course or presentation and deck.
2. A Course Map or comparable overview showing the larger sequence and the
   current deck's major sections.
3. Instructional sections in presentation order.

When using section-outline slides:

- Repeat each linked `#` heading exactly in the overview.
- List subordinate `##` slides on the section slide in presentation order;
  omit `###` subheadings.
- Update outlines whenever slides are added, removed, renamed, or reordered.
- Put brief framing above links and examples or figures below them. Move dense
  content to its own `##` slide.

Consumer metadata should define deck titles and previous/next navigation. Keep
sequence length, textbook coverage, footer labels, cumulative indexes, and
other course architecture local.

The shared navigation helper starts a new horizontal section at its overview
when using arrows, while explicit slide links and browser address/history
jumps retain the requested child slide. Named anchors can identify a heading
inside a slide. Verify such links in a browser across section boundaries;
checking that an anchor exists does not verify its navigation behavior.
Run `node --test tests/test_reveal_nav_reset.cjs` when changing this helper.

### Deck references

In all teaching decks, refer to other decks by their metadata-defined short
titles and link to the destination deck or relevant slide. Use the full title
when the short title would be ambiguous. Apply this convention to visible
slide text, Course Maps, navigation, and presenter notes, and use named deck
references in associated student-facing pages and notebooks.

For example, write `[{{< meta decks.d02.short_title >}}]({{< meta decks.d02.file >}}#relevant-slide)`
rather than a link labeled `Deck 02`. A topic-specific label may combine the
deck name and topic, such as `Generating Samples: inverse transforms`.

Keep numeric IDs and ordered filenames for source organization. Use a deck
number in prose only when the numbering or sequence is itself being discussed.

### Course Map themes

Every developed teaching deck's Course Map must include a concise summary
statement, equation, or diagram directly below **In this deck** and above
the linked section-heading list. This deck theme gives the audience a
memorable preview of the central idea; the list supplies the structure.

- Lead with the deck's purpose or payoff. A computational theme should show
  what the method accomplishes, and a geometric theme should show the action
  or meaning. Combine a brief lead phrase with a few closely related
  equations only when they capture distinct central ideas.
- Treat an instructor's proposed theme as a starting point for useful
  refinements in clarity, visual impact, and mathematical accuracy. Preserve
  the teaching intent and briefly explain substantive refinements.
- Make the theme visually prominent. Center phrase themes and use
  `[key concept]{.alert}` selectively; a small, meaningful icon can help.
- Begin with normal-size mathematics and use available space. Shorten or
  wrap a long expression before reducing the font. Preserve necessary
  conditions, vector notation, and distinctions between mathematical roles.
- Keep column proportions consistent across decks within one course.
  Different courses may choose different proportions; record the values in
  their local guides.
- Keep every section link visible and readable, with clear separation from
  the theme and footer. Inspect the complete rendered Course Map at the
  standard slide size and an ordinary browser size.
- Add the theme when a placeholder deck gains substantive content; do not
  invent a summary from undeveloped headings.

## Shared theme and semantic classes

Use `hickernell-slides.scss` before adding local CSS. Add consumer-wide CSS
only for conventions shared by that consumer and deck-specific CSS only for a
genuine one-deck exception.

Shared features include:

- a consistent content rail and projector-safe heading banners;
- coordinated title, footer, slide-number, control, and navigation styling;
- `.headerless` to suppress a banner and `.hidden` to hide an element;
- `data-state="goldborder"` for the standard gold border;
- `.key-point`, `.main-message`, and `.alert` for semantic emphasis;
- `.h3`, `.small`, `.indent`, `.hanging`, `.refs`, and `.ref-label`;
- `.flexline`, `.pushright`, `.line-right`, and `.right` for established line
  layouts;
- `.vspace-sm`, `.vspace`, `.vspace-lg`, and `.text-end` for standard spacing
  and alignment.

Use these classes according to meaning, not incidental appearance.

The shared footer scales its text with the browser width to keep its single
line clear of the slide counter. After changing deck or course labels, inspect
the complete footer at the standard slide size and an ordinary browser width.

Load course metadata after the shared slide template. Set `copyright_year`
to the course year and `course_homepage` to the public homepage URL. The
footer and title slide use this URL, falling back to `course_website` for
older decks. Keep `course_website` as the base path for figures and other
course assets, which can be relative in local previews.

## Columns and layout

- Prefer shared semantic components to inline or consumer-local styling.
- For two adjacent ideas, use the Pomona gutter by default: 47% content, 6%
  empty gutter, and 47% content. Adjust when content balance requires it.
- Use explicit grid placement for specialized diagrams and follow the shared
  diagram guide's accessibility and visual-inspection rules.
- Position an overlay element itself rather than changing RevealJS's slide
  positioning model.

## Tables and bullets

- Use Markdown tables and rely on the shared theme for projector-friendly
  headers, rules, padding, and row differentiation.
- Unordered lists use en-dashes by default. Use `.dash-bullets` or
  `.circle-bullets` when that choice fits the slide.
- Preserve distinct nested markers and shared indentation.

## Exercises

Use `.exitem` with `$\exstar$` so multiline exercise text aligns reliably:

```markdown
::: {.exitem}
<span class="exbullet">$\exstar$</span>
<span>
Exercise description goes here and may wrap across lines.

<span class="exsub">Indented follow-up line.</span>
</span>
:::
```

Do not put a Markdown list inside `.exitem`. Use `<p>` for multiple paragraphs
and `.exsub` for indented follow-up lines.

For ordered exercise subparts, add one modifier to `.exitem`: `.lettered`
produces `a.`, `b.`, and so on; `.numbered` produces `1.`, `2.`, and so on;
and `.roman` produces `i.`, `ii.`, and so on. The labels come from CSS
counters, so do not type them into the `.exsub` text. Without a modifier,
`.exsub` retains its default en-dash marker.

## Key points

Use `.key-point` rather than a generic callout for an important conclusion:

```markdown
::: {.key-point}
Important idea goes here.
:::
```

When a `.key-point` contains two or more distinct statements, put each
statement in its own paragraph so that the ideas read separately. Insert a
standalone `&nbsp;` paragraph between them when at least one statement is long
enough to occupy roughly two-thirds of a line or to wrap at the standard slide
viewport. Omit the spacer when the statements are shorter, because the extra
empty space weakens rather than clarifies the grouping. Treat this as a visual
heuristic, not a source-text character count.

Reserve `.main-message` for a stronger central takeaway.

## Mathematics and shared macros

- Prefer displayed equations, avoid overcrowding, and preserve accuracy.
- Use parentheses for function evaluation. Use ordinary parentheses for
  simple arguments and matched scalable parentheses such as
  $f\bigl(g(x)\bigr)$ for nested or visually tall arguments. Reserve curly
  braces for notation in which they carry mathematical meaning, including
  sets, events, sample sets, and alternatives in expressions such as
  $\min\{1,\ldots\}$. Established probability and expectation operator
  grouping may retain its existing convention.
- Write **low discrepancy** without a hyphen, including in *low discrepancy
  sequence* and *randomized low discrepancy estimator*.
- Check `hickernell-latex-macros.js` before spelling out notation. Use an
  existing semantic macro whenever its meaning matches.
- Prefer macros such as `\Bern`, `\Bin`, `\Unif`, `\Norm`, `\Exp`, `\Gam`,
  `\Pois`, `\Prob`, `\Ex`, `\var`, `\cov`, `\reals`, and `\dif` rather than
  duplicating their expansions.
- Use `\varrho` for probability mass and density functions and reserve `\rho`
  for correlation or other meanings.
- Use `gather*` for successive displays, `align*` for shared alignment points,
  and `multline` for one long equation that must wrap.
- Propose a shared macro for recurring shared notation, not merely to shorten
  a one-off expression. Keep JavaScript and TeX definitions aligned when both
  outputs require it.
- Render mathematical plot labels in a serif math font consistent with the
  displayed mathematics.

Consumer-local guides should state indexing and specialized notation choices.

## Figures and sourced images

- Preserve useful figures, prefer vector graphics, and center them unless
  another placement serves the explanation.
- Use descriptive alternative text and meaningful filenames.
- For a sourced image, link the image and add `.image-source` to the link:

```markdown
[![](assets/images/example.jpg){fig-alt="Concise image description"}](https://example.com/original){.image-source target="_blank" rel="noopener" style="width: 95%;" title="View image source"}
```

Put display width on the link, use `fig-alt` for non-visible alternative text,
and retain `target="_blank" rel="noopener"` for external sources.

## References and metadata

- Load recurring books and papers from shared metadata when available rather
  than repeating citation text or publisher URLs.
- Use bibliography citations and metadata shortcodes; avoid raw URLs.
- Keep event identity, course-specific references, deck structure, local
  marker presets, and one-off scientific layouts in the consumer.

## Validation

Before finishing every deck edit, make a separate source-text pass for
unnecessary terminal periods in visible slide content and exercise prompts,
including text inside HTML spans. Exclude presenter notes from this check.
Also check for bold prose as required above. Do this after content edits so
new exercises and examples receive the same review as existing slides.
Use `rg -n '\.(</[^>]+>)?[[:space:]]*$' path/to/deck.qmd` to collect likely
terminal periods, then inspect matches outside presenter notes; the scan is a
review aid, not an instruction to remove punctuation with mathematical or
source meaning.

Render every affected representative deck, inspect it at its standard
viewport, verify navigation and internal links, and check the browser console
when relevant. Validate a shared change in at least one real consumer and in
each consumer whose local conventions changed.

For local review across decks, render every changed deck and refresh the
assembled output served by the preview. A preview watching one deck may not
rebuild the others, although links can open their already-rendered files.
Local review works with uncommitted source and does not require a Git push.

## Math rendering runtime

Use the bundled MathJax runtime selected by `hickernell-slides.yml`. Keep
the full `classlib/quarto/assets/mathjax/` directory available at the shared
asset URL in both independent slide previews and the assembled website.
Avoid consumer overrides pointing to a remote CDN: a stalled download can
leave all equations as raw TeX even while slide navigation remains usable.
The runtime version, source, and license are recorded beside the bundle.
