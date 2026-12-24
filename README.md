# Reada sample conversions: Korean HWP/HWPX to Markdown

[한국어 설명은 아래에 있습니다](#한국어)

This repository holds a few Korean word-processor documents (HWP 5 and HWPX) and the Markdown that [Reada](https://readasoft.com/en/?ref=gh) produced from them. It is here so you can open an original next to its output and judge the result yourself. Equations typed in the file come out as [LaTeX](#equations).

It does not contain the converter. The engine is not open source. You can run it on your own files at [readasoft.com](https://readasoft.com/en/?ref=gh).

## What is in here

```
samples/
  law-forms/   20 official forms attached to Korean statutes (HWP 5)
  readasoft/   4 sample documents we wrote ourselves (HWP 5, HWPX)
reports/
  law-forms/   one checker report per document
  readasoft/
```

Each original sits next to a `.md` file with the same name. The Markdown is the converter's output exactly as the site returned it, with nothing edited by hand. When the converter changes we re-run the whole set; the last run was 2026-12-24.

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
| readasoft/math.hwpx | Practice math sheet | HWPX | 1 | Equations kept as equations, a simple table |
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

We wrote that sheet ourselves and compared all five of its equations with the original by eye. The checker reports do not measure what an equation means, so please open the original next to the output and compare them yourself.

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

The twenty forms in `law-forms/` were downloaded from the National Law Information Center (국가법령정보센터, law.go.kr). Each one is an attached form (별지 서식) or attached table (별표) of a ministerial or prime-ministerial ordinance. Under Article 7 of the Korean Copyright Act, statutes, ordinances and similar official texts are not protected works.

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

The four files in `readasoft/` were written by us as samples. Their contents and figures are made up.

## Try it on your own files

- Convert: [readasoft.com/demo.html](https://readasoft.com/demo.html?ref=gh). Up to 5 pages without signing up, up to 300 pages with a free account. Files are deleted when the conversion finishes.
- Output formats on the site: Markdown, JSON, HTML, XML, LaTeX. This repository only carries Markdown.

## Checker reports

`reports/` has one report per document, made with the free check at [readasoft.com/audit.html](https://readasoft.com/audit.html?ref=gh) on 2026-12-24. The checker is built separately from the converter: it reads the original file as the answer key and measures, document by document, characters that could not be read, were missed or are wrong, table cells that were dropped, changes in meaning (cell placement, merges, reading order, lists) and broken table rows. Every report also lists what it does not measure yet, such as what an equation means or where some cells sit. A 0 next to those items means "not measured", not "none". Checker fingerprint: 867803a8db8aca0a.

The reports are in Korean. [reports/README.md](reports/README.md) goes through one of them in English, line by line.

Result for this set: 24 of 24 documents with no defects found.

## License

- `law-forms/` originals: not protected under Article 7 of the Korean Copyright Act (see the table above).
- `readasoft/` originals, all `.md` outputs and this README: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), ReadaSoft.

## Contact

saemi@readasoft.com

If your pipeline has to read a batch of HWP files, mail us a few of them. We send back the Markdown and a checker report for each, free of charge.

---

## 한국어

이 저장소에는 한글 문서(HWP 5, HWPX) 몇 개와, 리다([readasoft.com](https://readasoft.com/?ref=gh))가 그 문서를 변환한 Markdown이 들어 있습니다. 원본과 결과를 나란히 열어 보고 직접 판단하실 수 있게 올려 두었습니다. 한글 파일에 입력된 수식은 [LaTeX로 변환](#수식)합니다.

변환 엔진 코드는 들어 있지 않습니다. 엔진은 공개하지 않으며, 내 파일은 [readasoft.com](https://readasoft.com/?ref=gh)에서 변환해 보실 수 있습니다.

### 들어 있는 것

- `samples/law-forms/`: 법령 별지 서식과 별표 20건(HWP 5). 기안문, 영문 품질인증표지, 노사협의회 회의록, 견적서, 임직원 보수 일람표에 더해, 용역표준계약서, 일반중개계약서, 공고, 재직증명서, 사회적협동조합 사업결과 보고서가 있고, 2026-12-23에 심판청구 보정서, 조세심판청구 답변서, 국가연구개발사업 협약서, 정보공개 운영실태, 물품구매표준계약서를, 2026-12-24에 공소장, 안전ㆍ보건관리 업무계약서, 기안문(별지 제1호), 감사보고서, 과징금 부과기준 별표를 더했습니다. 병합된 칸이 많은 서식 위주로 골랐습니다.
- `samples/readasoft/`: 리다소프트가 견본으로 지은 문서 4건(HWP 5, HWPX). 수식, 2단 편집, 표가 들어 있고 내용과 수치는 지어낸 것입니다.
- `reports/`: 문서마다 검증 리포트가 하나씩 있습니다.

원본 옆에 같은 이름의 `.md`가 있습니다. 사이트가 돌려준 결과를 손대지 않고 그대로 담았습니다. 변환기가 바뀌면 묶음 전체를 다시 변환하며, 마지막으로 변환한 날은 2026-12-24입니다. 구형 HWP 3도 변환하지만 이 묶음에는 아직 HWP 3 파일이 없습니다.

### 수식

한글 문서의 수식은 한글 수식 편집기의 문법으로 파일 안에 글자로 저장되어 있습니다. PDF로 저장하면 이 문법이 사라져서, 화면에 보이는 모양만으로 수식을 다시 인식해야 합니다. 리다는 HWP와 HWPX 파일에 입력된 수식을 직접 읽어 LaTeX로 변환하므로 이미지 인식을 거치지 않습니다.

위 영문 「Equations」 표에 `readasoft/math.hwpx`의 정적분, 근의 공식, 행렬이 원본에서 어떻게 저장되어 있고 어떻게 변환되는지 나란히 적어 두었습니다. 이 문서는 저희가 직접 만든 샘플이며, 수식 5개를 모두 원본과 눈으로 대조했습니다. 검증 리포트는 수식의 뜻까지 측정하지는 않으니 원본과 결과를 나란히 열어 확인해 보시기 바랍니다.

### 결과 읽는 법

- 표나 수식이 있는 파일은 첫 줄 `> [형식 안내] …`에 어떤 꼴로 적었는지 나옵니다.
- `<!-- 1쪽 -->`은 쪽이 시작하는 자리입니다. HTML 주석이라 화면에는 보이지 않습니다.
- 표 밖의 굵은 글씨(제목, 소제목 등)는 `**…**`로 적습니다.
- 단순한 표는 Markdown 표로 적습니다. 일부 표는 맨 위에 빈 머리 행이 붙습니다.
- 병합되거나 겹친 표는 HTML `<table>`로 적고, 그 칸 안의 줄바꿈과 굵은 글씨, 글자 색은 HTML(`<br>`, `<strong>`, `<span style>`)로 남깁니다.
- 수식은 `$…$` 꼴로 본문 안에 남깁니다.
- `[쪽 나눔]`, `[단 나눔]`은 원본의 쪽 나눔과 단 나눔 자리입니다.
- `[세로쓰기]`는 원본에서 세로로 쓴 칸이라는 표시입니다.

### 원본 출처

`law-forms/`의 20건은 국가법령정보센터(law.go.kr)에서 받은 부령과 총리령의 별지 서식과 별표입니다. 저작권법 제7조에 따라 법령·고시 등은 보호받는 저작물이 아닙니다. 법령 이름과 공포 번호, 시행일, 서식 번호는 위 영문 표에 적어 두었습니다.

### 직접 해 보기

[readasoft.com/demo.html](https://readasoft.com/demo.html?ref=gh) 에서 가입 없이 5페이지, 가입하면 300페이지까지 무료로 변환해 보실 수 있습니다. 올린 파일은 변환이 끝나면 바로 지웁니다.

### 검증 리포트

`reports/`에 문서마다 리포트가 하나씩 있습니다. [readasoft.com 무료 점검](https://readasoft.com/audit.html?ref=gh)으로 2026-12-24에 만들었습니다. 검증기는 변환기와 따로 만들었고, 원본 파일을 정답지로 놓고 못 읽은 글자, 놓친 글자, 잘못 옮긴 글자, 빠진 표 칸, 뜻이 달라진 곳(칸 위치·병합·읽는 차례·목록), 깨진 표 행을 문서마다 측정합니다. 수식의 뜻이나 일부 칸의 자리처럼 아직 재지 않는 항목은 리포트마다 따로 적어 두었습니다. 그 항목의 0은 「없음」이 아니라 「재지 않음」이라는 뜻입니다. 검증 도구 지문: 867803a8db8aca0a.

이번 묶음 결과: 24건 모두 오류가 나오지 않았습니다.

### 이용 조건

`law-forms/` 원본은 저작권법 제7조의 비보호 저작물입니다. `readasoft/` 원본과 모든 `.md` 결과, 이 설명서는 CC BY 4.0(리다소프트)입니다.

문의: saemi@readasoft.com

AI에 넣어야 할 한글 문서 묶음이 있으시면 몇 개만 메일로 보내 주십시오. 문서마다 변환 결과와 검증 리포트를 무료로 돌려드립니다.
