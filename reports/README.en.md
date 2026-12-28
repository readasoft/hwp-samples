# How to read a checker report

[한국어](README.md)

The reports in this folder are in Korean, because the free check at [readasoft.com](https://readasoft.com/en/audit.html?ref=gh) prints them in Korean. This page goes through one report in English, section by section. All the reports here have the same layout, so it works as a key for the others.

The example is [`law-forms/employment-certificate.report.md`](law-forms/employment-certificate.report.md). It is the report for [`employment-certificate.hwp`](../samples/law-forms/employment-certificate.hwp), a certificate of employment form, and [the Markdown made from it](../samples/law-forms/employment-certificate.md).

## What the checker does

The checker is built separately from the converter. It takes two files, the original HWP or HWPX and a Markdown conversion of it, reads the original as the answer key, and counts where the Markdown differs. The Markdown can come from any tool.

A report has no text from the document and no file name in it. A document appears only as a short fingerprint.

## 1. The first table

| In the report | Meaning | In the example |
|---|---|---|
| 무료 점검 리포트 | Free check report (the title) | |
| 검증한 날 | Date of the check | 2026-12-28 |
| 검증 도구 지문 | Fingerprint of the checker. Reports with the same value were made by the same version of the checker. | 2e16f347057031b5 |
| 받은 문서 | Documents received | 1 |
| 잰 문서 | Documents measured | 1 |
| 찾은 오류 없는 문서 | Documents in which no errors were found | 1 |

## 2. 못 잰 문서: documents that could not be measured

A table of reasons (까닭) and the number of documents (문서) for each reason. `없음 | 0` means there were none.

## 3. 유형별 오류가 난 문서: documents with errors, by type

The checker sorts what it finds into six types. This table gives the number of documents that had errors of each type. In the example every line is 0.

| In the report | Name on the English site | Counted in | What it covers |
|---|---|---|---|
| 못 읽음 | unreadable | characters | characters that could not be read |
| 놓침 | overlooked | characters | characters that were missed |
| 누락 | missing | items | table cells that were dropped |
| 오류 | wrong | characters | characters that came out wrong |
| 다른 의미 | changed meaning | items | cell placement, merges, reading order, lists |
| 깨짐 | broken | items | broken table rows |

## 4. 문서마다: one line per document

The sentence above the table says that unreadable, overlooked and wrong are counted in characters, and that missing, changed meaning and broken are counted in items.

| Column | Meaning | In the example |
|---|---|---|
| 번호 | Number of the document within this report | 1 |
| 지문 | Fingerprint of the document | 1ba6d47f9c14 |
| 형식 | Format of the original. In this repository it is `hwp5` or `hwpx`. | hwp5 |
| 못 읽음, 놓침, 누락, 오류, 다른 의미, 깨짐 | The six types from section 3 | 0 in every column |

## 5. 옮겨진 원문 글자: characters carried over from the original

| Column | Meaning | In the example |
|---|---|---|
| 번호 | Number of the document within this report | 1 |
| 원문 글자 | Characters counted in the original | 164 |
| 놓친 글자 | Characters that were missed | 0 |
| 옮겨진 비율 | Share of the counted characters that reached the Markdown | 100.00% |

This covers characters only. It says nothing about the items in the next section.

## 6. 이 리포트가 재지 않은 것: what this report did not measure

Read this part before you rely on a row of zeros. Its first sentences say that the check does not measure the items below, so for them 0 does not mean "no errors". It means "not measured". Each line begins with the type it belongs to.

| In the report | In English |
|---|---|
| 다른 의미 — 표 칸 · 글상자 · 머리말 덩이의 차례 | changed meaning: the order of table cells, text boxes and header blocks |
| 다른 의미 — 일부 표 칸이 놓인 곳(수식 · 그림만 든 칸 · 같은 글 칸 · 작은 표 · 되풀이 서식) | changed meaning: where some table cells sit (cells that hold only an equation or an image, cells with the same text, small tables, repeated forms) |
| 다른 의미 — 빈 칸 · 같은 글 칸의 병합 | changed meaning: merges of empty cells and of cells with the same text |
| 다른 의미 — 수식의 뜻이 바뀐 경우(분수의 위아래가 뒤집힌 것 등) | changed meaning: equations whose meaning changed (for example, a fraction turned upside down) |
| 다른 의미 — 목록 들임 수준(짧은 항목 · 표 안 목록) | changed meaning: indent levels of lists (short items, lists inside tables) |
| 다른 의미 — 글상자 · 개체가 놓인 곳 | changed meaning: where text boxes and objects sit |
| 다른 의미 — 수식이 대부분인 문단의 차례 | changed meaning: the order of paragraphs that are mostly equations |
| 다른 의미 — 한 문단 안 줄의 차례 | changed meaning: the order of lines inside one paragraph |
| 다른 의미 — 양식 개체(체크 상자 · 라디오)의 상태 | changed meaning: the state of form controls (check boxes, radio buttons) |
| 다른 의미 — HWP 문서에서 쪽이 나뉘는 곳(HWPX 만 잼) | changed meaning: where pages break in HWP documents (measured for HWPX only) |
| 놓침 — 문서 안에 되풀이되는 글의 빠짐 · 바뀜 | overlooked: text that repeats within a document and is dropped or changed |
| 못 읽음 — 그림 안 글자 | unreadable: text inside images |
| 오류 — HWP 3 특수 글자 | wrong: special characters in HWP 3 |
| 다른 의미 — 취소선이 그어진 글의 표시 | changed meaning: how struck-through text is marked |
| 놓침 — 자동으로 매겨진 표 · 그림 번호 | overlooked: automatically assigned table and figure numbers |
| 다른 의미 — 메모가 달린 위치 | changed meaning: where a comment is attached |
| 놓침 — 차트 · 글맵시 안의 글 누락 | overlooked: text missing from charts and word art |
| 놓침 — 가린 글자가 실제로 개인정보인지, 가리지 못한 개인정보가 남아 있는지 | overlooked: whether masked text is really personal data, and whether any personal data was left unmasked |

## Running the check on your own files

- The free check is at [readasoft.com/en/audit.html](https://readasoft.com/en/audit.html?ref=gh). An account gets 3 free checks, one document of up to 20 pages each time.
- Upload the original and the Markdown together, with the same file name apart from the extension, for example `contract.hwp` and `contract.md`.
- Files are processed in server memory and deleted when the check ends. The report is not kept on the server, so save it if you need it later.
