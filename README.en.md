# Korean HWP/HWPX to Markdown: sample conversions and accuracy benchmark

[한국어](README.md)

This repository holds 31 Korean word-processor documents (HWP 5 and HWPX, the Hancom Office formats) and the Markdown that Reada, a converter by ReadaSoft, produced from them. It is here so you can open an original next to its output and judge the result yourself before feeding Korean documents to an LLM or a RAG pipeline. Equations typed in the file come out as [LaTeX](#equations).

**[Try it on your own HWP file](https://readasoft.com/en/hwp-to-markdown.html?ref=gh): up to 5 pages, no sign-up.** If your HWP files are scattered across a Windows PC, the free [Reada app](https://readasoft.com/en/app.html?ref=gh) finds and lists them (the app's interface is in Korean).

This repository does not contain the converter, and the engine is not open source. More about the service: [readasoft.com](https://readasoft.com/en/?ref=gh).

## Benchmark for HWP parsers and converters

The [benchmark](benchmark/) folder has 99 Korean administrative-rule forms and tables with nested tables, merged cells, footnotes and equations, an answer key built from the original files, and a scoring script. You can score the Markdown from any HWP parser or converter with the same rules. The folder's notes are in Korean.

Two more folders were added in January 2027, also with notes in Korean:

- [benchmark-datagokr](benchmark-datagokr/): per-document scores for 1,004 HWP and HWPX files from Korea's public data portal (data.go.kr), converted with Reada. 99.33% of 2,314,261 table cells match the original in position and text after removing Reada's own annotation markers (97.58% with the markers left in).
- [benchmark-public-markdown](benchmark-public-markdown/): 142 Markdown files that one Korean public institution published next to its HWPX originals. 99.9% of body characters are kept, but none of the 3,795 merged cells are marked as merged. These files were not converted with Reada.

## What is in here

```
samples/
  law-forms/   25 official forms attached to Korean statutes (HWP 5)
  readasoft/   6 sample documents we wrote ourselves (HWP 5, HWPX)
reports/
  law-forms/   one checker report per document
  readasoft/
benchmark/     99 documents, answer key and scoring script
benchmark-datagokr/          scores for 1,004 public data portal documents
benchmark-public-markdown/   142 published Markdown files compared with the originals
```

Each original sits next to a `.md` file with the same name. The Markdown is the converter's output exactly as the site returned it, with nothing edited by hand. When the converter changes we re-run the whole set; the last run was 2026-12-28.

| File | What it is | Format | Pages | What to look at |
|---|---|---|---|---|
| law-forms/draft-document.hwp | 기안문, the standard draft form for government documents | HWP 5 | 1 | 11-column approval grid, merged cells, a table nested inside a cell |
| law-forms/liquor-quality-certificate.hwp | Liquor Quality Certificate, an English-language form | HWP 5 | 1 | English text inside a merged-cell layout |
| law-forms/labor-council-minutes.hwp | 노사협의회 회의록, minutes of a labor-management council | HWP 5 | 2 | Front and back pages, row and column spans |
| law-forms/quotation.hwp | 견적서, a quotation form | HWP 5 | 1 | 8-column form with row spans |
| law-forms/payroll-statement.hwp | 임직원 보수 일람표, a staff pay schedule | HWP 5 | 2 | Wide landscape table, a code table on the back page |
| law-forms/service-contract.hwp | 용역표준계약서, the standard service contract for government procurement | HWP 5 | 2 | Vertical labels in spanning cells, a signature block, a cost sheet on the back page |
| law-forms/brokerage-contract.hwp | 일반중개계약서, a real-estate brokerage agreement | HWP 5 | 2 | Contract clauses as running text inside a table, checkbox lines, two forms on the back page |
| law-forms/public-notice.hwp | 자전거 이용 활성화계획 공고, a public notice form | HWP 5 | 1 | 21-column plan table with two header rows |
| law-forms/employment-certificate.hwp | 재직증명서, a certificate of employment | HWP 5 | 1 | Small tables nested inside a cell |
| law-forms/cooperative-annual-report.hwp | 사회적협동조합 사업결과 보고서, an annual report form for social cooperatives | HWP 5 | 4 | Four pages of 16-column grids with many merged cells |
| law-forms/appeal-correction.hwp | 심판청구 보정서, a correction filing in an administrative appeal | HWP 5 | 1 | Filing form with a nested table and a process-flow strip at the bottom |
| law-forms/tax-appeal-reply.hwp | 조세심판청구에 대한 답변서 제출, a tax office's cover reply to a tax appeal | HWP 5 | 1 | Official letter laid out on a 21-column grid, bracket checkboxes, an attachment list |
| law-forms/rnd-agreement.hwp | 국가연구개발사업 협약서, the agreement form for national R&D projects | HWP 5 | 9 | 27 tables over nine pages: budget grids by year and funding source, signature blocks, nested tables |
| law-forms/disclosure-status.hwp | 정보공개 운영실태, a yearly statistics form on information disclosure | HWP 5 | 2 | Statistics grids up to 27 columns wide with multi-level headers |
| law-forms/goods-purchase-contract.hwp | 물품구매표준계약서, the standard goods purchase contract for government procurement | HWP 5 | 1 | Vertical labels in spanning cells, amount lines, a signature block |
| law-forms/indictment.hwp | 공소장, an indictment form used by military prosecutors | HWP 5 | 1 | Running text with blanks to fill in, laid out inside a table |
| law-forms/safety-service-contract.hwp | 안전ㆍ보건관리 업무계약서, a contract for outsourced workplace safety management | HWP 5 | 1 | A 36-row, 15-column grid with bracket checkboxes |
| law-forms/draft-document-1.hwp | 기안문 (form 1), the letter-style draft form for government documents | HWP 5 | 1 | Letterhead and approval lines on a 15-column grid, small tables nested inside a cell |
| law-forms/audit-report.hwp | 감사보고서, an auditor's report for a private school foundation | HWP 5 | 1 | A full-page letter held in one table cell |
| law-forms/penalty-criteria-table.hwp | 과징금 부과기준, a table of penalty rates for government contractors | HWP 5 | 9 | One table that runs over nine pages, numbered conditions on the left and rates on the right |
| law-forms/disclosure-ledger.hwp | 정보공개처리대장, a register of information disclosure requests | HWP 5 | 2 | A 13-column register with multi-level headers, filling-in notes on the back page |
| law-forms/personal-data-file-sheet.hwp | 개인정보파일 상세내역서, a description sheet for a personal data file | HWP 5 | 1 | A 17-row form with row and column spans |
| law-forms/software-project-record.hwp | 소프트웨어사업 수행 실적 증명서, a certificate of completed software projects | HWP 5 | 1 | A 27-row, 12-column grid with merged cells, a project list and notes |
| law-forms/expenditure-resolution.hwp | 지출결의서, an expenditure approval form | HWP 5 | 1 | A 19-row, 8-column form with an approval grid, notes below the table |
| law-forms/litigation-power-of-attorney.hwp | 소송대리인위임장, a power of attorney for litigation | HWP 5 | 1 | Running text with blanks and bracket checkboxes inside a table |
| readasoft/math.hwpx | Practice math sheet | HWPX | 1 | Equations kept as equations, a simple table |
| readasoft/math-linear-algebra.hwpx | Matrices and systems of equations | HWPX | 1 | 17 equations as LaTeX, equations inside a table |
| readasoft/chemistry.hwpx | Chemical formulas and reactions | HWPX | 1 | 18 equations as LaTeX, formulas inside a table |
| readasoft/plan.hwpx | Research plan | HWPX | 1 | Table with a bold header row, an equation in the text |
| readasoft/news.hwp | Two-column newsletter | HWP 5 | 1 | Reading order across columns |
| readasoft/report.hwp | Short report | HWP 5 | 1 | Numbered paragraphs, a simple table |

HWP 3 (the 1990s format) is supported by the converter, but this set has no HWP 3 file yet.

## Equations

Hancom Office stores an equation as text, in its own equation script. Saving the file as PDF drops that script, and the equation then has to be worked out again from how it looks on the page. Reada reads the script in the HWP or HWPX file directly and writes it as LaTeX, so no image recognition is involved.

These three are from `readasoft/math.hwpx`:

| Equation script in the file | LaTeX in the output |
|---|---|
| `int _{0} ^{1} x ^{2} dx = 1 over 3` | `\int_{0}^{1} x^{2} \,dx = \frac{1}{3}` |
| `x = {-b +- sqrt {b ^{2} -4ac}} over {2a}` | `x = \frac{-b \pm \sqrt{b^{2} -4ac}}{2a}` |
| `A = pmatrix {1 & 2 # 3 & 4}` | `A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}` |

Matrices, determinants and systems of equations are in `readasoft/math-linear-algebra.hwpx`, and chemical formulas and reactions are in `readasoft/chemistry.hwpx`. We wrote these three documents ourselves and compared all 40 of their equations with the originals one by one. The checker reports do not measure what an equation means, so please open the original next to the output and compare them yourself.

## Reading the output

A few conventions show up in the Markdown:

- When a file has tables or equations, `> [형식 안내] …` on the first line says which notation it uses.
- `<!-- 1쪽 -->` marks where page 1 starts (쪽 means page). These are HTML comments, so they do not render.
- Bold text outside tables, such as titles and headings, is written as `**…**`.
- Simple tables become Markdown tables. Some of them start with an empty header row.
- Tables with merged or nested cells become HTML `<table>`. Line breaks, bold and text color inside those cells are kept as HTML (`<br>`, `<strong>`, `<span style>`).
- Equations are written inline as `$…$`.
- `[쪽 나눔]` and `[단 나눔]` mark a page break and a column break in the original.
- `[세로쓰기]` marks a cell whose text runs vertically in the original.

## Where the originals come from

The twenty-five forms in `law-forms/` were downloaded from the National Law Information Center (국가법령정보센터, law.go.kr). Each one is an attached form (별지 서식) or attached table (별표) of a ministerial or prime-ministerial ordinance, or of a rule of the National Election Commission (중앙선거관리위원회규칙). Under Article 7 of the Korean Copyright Act, statutes, ordinances and similar official texts are not protected works.

| File | Statute (Korean name) | Form | Ordinance, effective date | law.go.kr form id |
|---|---|---|---|---|
| draft-document.hwp | 행정업무의 운영 및 혁신에 관한 규정 시행규칙 | 별지 제2호서식 | 행정안전부령 제408호, 2023-06-28 | 16123077 |
| liquor-quality-certificate.hwp | 전통주 등의 산업진흥에 관한 법률 시행규칙 | 별지 제10호서식 | 농림축산식품부령 제768호, 2026-05-21 | 18148765 |
| labor-council-minutes.hwp | 근로자참여 및 협력증진에 관한 법률 시행규칙 | 별지 제3호서식 | 고용노동부령 제381호, 2023-06-08 | 15498719 |
| quotation.hwp | 식물신품종 보호법 시행규칙 | 별지 제16호서식 | 농림축산식품부령 제277호, 2017-07-12 | 6981788 |
| payroll-statement.hwp | 사회복지법인 및 사회복지시설 재무·회계 규칙 | 별지 제4호의2서식 | 보건복지부령 제928호, 2023-01-01 | 15143419 |
| service-contract.hwp | 국가를 당사자로 하는 계약에 관한 법률 시행규칙 | 별지 제9호서식 | 재정경제부령 제59호, 2026-12-10 | 18687663 |
| brokerage-contract.hwp | 공인중개사법 시행규칙 | 별지 제14호서식 | 국토교통부령 제1611호, 2026-08-28 | 18379907 |
| public-notice.hwp | 자전거 이용 활성화에 관한 법률 시행규칙 | 별지 제1호서식 | 행정안전부령 제586호, 2025-10-31 | 17713079 |
| employment-certificate.hwp | 지방공무원 인사기록ㆍ통계 및 인사사무 처리 규칙 | 별지 제28호서식 | 행정안전부령 제306호, 2022-01-13 | 14145101 |
| cooperative-annual-report.hwp | 협동조합 기본법 시행규칙 | 별지 제24호서식 | 총리령 제2123호, 2026-06-24 | 18216713 |
| appeal-correction.hwp | 행정심판법 시행규칙 | 별지 제36호서식 | 총리령 제2121호, 2026-06-16 | 18193903 |
| tax-appeal-reply.hwp | 국세기본법 시행규칙 | 별지 제36호서식 | 재정경제부령 제18호, 2026-03-20 | 18068073 |
| rnd-agreement.hwp | 국가연구개발혁신법 시행규칙 | 별지 제2호서식 | 과학기술정보통신부령 제173호, 2026-08-20 | 18390241 |
| disclosure-status.hwp | 공공기관의 정보공개에 관한 법률 시행규칙 | 별지 제12호서식 | 행정안전부령 제576호, 2025-09-19 | 17619611 |
| goods-purchase-contract.hwp | 국가를 당사자로 하는 계약에 관한 법률 시행규칙 | 별지 제8호서식 | 재정경제부령 제59호, 2026-12-10 | 18687661 |
| indictment.hwp | 군검찰 사건사무규칙 | 별지 제136호서식 | 국방부령 제1225호, 2026-10-02 | 18526435 |
| safety-service-contract.hwp | 산업안전보건법 시행규칙 | 별지 제5호서식 | 고용노동부령 제490호, 2026-12-08 | 18679657 |
| draft-document-1.hwp | 행정업무의 운영 및 혁신에 관한 규정 시행규칙 | 별지 제1호서식 | 행정안전부령 제408호, 2023-06-28 | 16123075 |
| audit-report.hwp | 사학기관 재무ㆍ회계 규칙에 대한 특례규칙 | 별지 제9호서식 | 교육부령 제303호, 2023-06-01 | 15481559 |
| penalty-criteria-table.hwp | 국가를 당사자로 하는 계약에 관한 법률 시행규칙 | 별표 4 | 재정경제부령 제59호, 2026-12-10 | 18687645 |
| disclosure-ledger.hwp | 선거관리위원회 정보공개규칙 | 별지 제3호서식 | 중앙선거관리위원회규칙 제669호, 2026-10-23 | 18578443 |
| personal-data-file-sheet.hwp | 선거관리위원회 개인정보 보호에 관한 규칙 | 별지 제2호서식 | 선거관리위원회규칙 제596호, 2024-03-15 | 16113177 |
| software-project-record.hwp | 소프트웨어 진흥법 시행규칙 | 별지 제28호서식 | 과학기술정보통신부령 제149호, 2025-04-30 | 17188179 |
| expenditure-resolution.hwp | 정치자금사무관리 규칙 | 별지 제35호서식 | 중앙선거관리위원회규칙 제662호, 2026-07-10 | 18290553 |
| litigation-power-of-attorney.hwp | 국가를 당사자로 하는 소송에 관한 법률 시행규칙 | 별지 제33호서식 | 법무부령 제1128호, 2026-10-02 | 18492199 |

The six files in `readasoft/` were written by us as samples. Their contents and figures are made up.

## Try it on your own files

- Convert: [readasoft.com/en/hwp-to-markdown.html](https://readasoft.com/en/hwp-to-markdown.html?ref=gh). Up to 5 pages without signing up, up to 300 pages with a free account. Files are deleted when the conversion finishes.
- Output formats on the site: Markdown, JSON, HTML, XML, LaTeX. This repository only carries Markdown.

## Checker reports

`reports/` has one report per document, made with the free check at [readasoft.com/audit.html](https://readasoft.com/audit.html?ref=gh) on 2026-12-28. The checker is built separately from the converter: it reads the original file as the answer key and measures, document by document, characters that could not be read, were missed or are wrong, table cells that were dropped, changes in meaning (cell placement, merges, reading order, lists) and broken table rows. Every report also lists what it does not measure yet, such as what an equation means or where some cells sit. A 0 next to those items means "not measured", not "none". Checker fingerprint: 2e16f347057031b5.

The reports are in Korean. [reports/README.en.md](reports/README.en.md) goes through one of them in English, line by line.

Result for this set: 31 of 31 documents with no defects found.

## License

- `law-forms/` originals: not protected under Article 7 of the Korean Copyright Act (see the table above).
- `readasoft/` originals, all `.md` outputs and both READMEs: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), ReadaSoft.

## Contact

saemi@readasoft.com

If your pipeline has to read a batch of HWP files, mail us a few of them. We send back the Markdown and a checker report for each, free of charge.
