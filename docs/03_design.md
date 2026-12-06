# Design
One-page semantic HTML, eight anchor-linked sections, persistent language controls, content dictionary, JS renderer, CSS. English static fallback works without JavaScript. No backend. Local storage only for language preference; exceptions are caught.

Decision 1: one page versus multiple pages. One page keeps language selection and navigation in context; trade-off is a longer scroll. Decision 2: native HTML/CSS/JS versus framework. No package installs and straightforward static hosting; trade-off is manually maintaining dictionary parity. Decision 3: no login or contact form; reduced privacy and security exposure, but no direct messaging. Editable diagrams in diagrams/.

The editable sequence diagram `diagrams/sequence.mmd` models language selection and storage failure; `components.mmd` documents dependencies between the semantic page, CSS, renderer, dictionary and local preference.
