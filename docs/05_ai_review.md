# AI review and decision log
Assistant source-review and design decisions; independent student approval is not claimed.

| ID | Suggestion | Decision | Reason | Evidence (file, test) |
|---|---|---|---|---|
| R-01 | Use native textContent for translation | accepted | Avoid HTML interpolation | src/app.js; T-12 |
| R-02 | Guard localStorage access | accepted | Graceful storage denial | src/app.js; T-10, T-13 |
| R-03 | Add explicit focus and skip navigation | accepted | Keyboard usability | src/styles.css; T-11 |
| R-04 | Publish school name as originally requested | corrected | Public content minimizes personal disclosure | src/content.js; T-08 |
| R-05 | Reuse an existing project as the site | rejected | TSIS requires a distinct personal website | src/index.html; T-06 |
| R-06 | Link generic GitHub homepage | corrected | Provide a relevant public profile link instead | src/index.html, content.js; T-14 |
| R-07 | Localize navigation accessible name and contact CTA | accepted | Consistent three-language experience | src/app.js, content.js; T-15 |

The corrected source is covered by local regression checks. The original hosted screenshot is not evidence of the corrected version; T-18 separately records the student-supplied corrected English page text. Exchanges 07, 02, 11, 10, 09 and 08 document release planning, implementation, hosted observation/testing, debugging, refactoring and review respectively. Earlier partial records are retained and labeled; student evaluation remains necessary. Teacher and student reviews remain open.
