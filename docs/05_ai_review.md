# AI review and decision log
The following are assistant design and source-review proposals, not independent student approvals or six separate historical AI exchanges.

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
|---|---|---|---|---|
| R-01 | Use native textContent for translation | accepted | Avoid HTML interpolation | src/app.js; T-12 |
| R-02 | Guard localStorage access | accepted | Graceful storage denial | src/app.js; T-10, T-13 |
| R-03 | Add explicit focus and skip navigation | accepted | Keyboard usability | src/styles.css; T-11 |
| R-04 | Publish school name as originally requested | corrected | Public content minimizes personal disclosure | src/content.js; T-08 |
| R-05 | Reuse an existing project as the site | rejected | TSIS requires a distinct personal website | src/index.html; T-06 |

No claim of student independent approval. Next: translation review, another-person test, hosted HTTPS checks.
