---
id: 8
date: 2026-12-06
tool: ChatGPT
model: GPT-6.2
stage: review and correction planning
---
## Prompt summary
review and correction planning
## Exact prompt
все недостающие и неправильные моменты исправь
## Complete response
Я проверил содержимое файлов непосредственно в GitHub и нашёл конкретные недочёты, а не просто отсутствующие галочки.

**Текущий релиз v1.0 уже опубликован, поэтому его нельзя бездумно изменять:** преподаватель проверяет именно SHA, указанный в Microsoft Forms.

## Что необходимо исправить

| Недочёт | Необходимое исправление |
|---|---|
| README.md | Убрать устаревший статус Release Candidate |
| submission.json | Обновить сведения о публикации релиза |
| 04_Demo.txt | Убрать отметку о неподтверждённом теге |
| Deployment documentation | Указать фактический статус GitHub и v1.0 |
| AI Evidence | Дополнить реальными диалогами |
| Report и Reflection | Согласовать с текущим состоянием проекта |
| Professional contact | Заменить общую ссылку GitHub на подходящую профессиональную ссылку |
| Hosted tests | Добавить подтверждённые результаты |
| Manual testing | Записать реальные результаты проверки другим человеком |

Название школы и другие идентифицирующие сведения не следует добавлять на открытый сайт без учёта приватности.

## Что уже проверено

- Репозиторий публичный.
- Все пять обязательных файлов присутствуют.
- Все восемь обязательных секций сайта реализованы.
- Тег `v1.0` существует.
- SHA действительный.
- CSV-файлы имеют необходимые столбцы и идентификаторы.

## Важный момент

Вижу, что ты отметил проверку трёх языков, мобильной версии, тестирование другим человеком и отправку Microsoft Forms как выполненные.

Если форма уже отправлена, после исправления материалов потребуется указать новый SHA и повторно отправить форму, если преподаватель разрешает это.

**Пока я не изменял опубликованный релиз.** Также не буду выдумывать отзывы другого тестировщика или подтверждения преподавательских checkpoints. Эти сведения должны отражать то, что действительно произошло.
## Output used
Identified stale documents and contact deficiency.
## Problems found
The assumption about completed checkboxes was not supported by evidence; student later clarified the form was not submitted. No peer tests inferred.
## Changes made
See correction package and review log.
## Verification sources
docs/05_ai_review.md; docs/tests.csv; docs/06_deployment.md
