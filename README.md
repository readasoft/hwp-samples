# 한글 파일(HWP, HWPX) 마크다운 변환 샘플과 정확도 벤치마크

[English](README.en.md)

한글 파일을 AI에 올렸더니 표가 흐트러지거나 수식이 사라진 적이 있으십니까? 이 저장소에는 [리다소프트(ReadaSoft)](https://readasoft.com/?ref=gh)가 한글 문서(HWP, HWPX)를 마크다운(Markdown)으로 변환한 샘플 31건과, HWP 파서와 변환 프로그램의 정확도를 측정하는 벤치마크 99건이 있습니다. RAG나 LLM에 넣을 한글 문서를 어떻게 변환할지 정하실 때 참고하실 수 있습니다.

샘플은 공소장, 계약서, 기안문, 감사보고서처럼 실무에서 사용하는 서식이며, 원본과 변환 결과, 원본과 대조한 검증 리포트를 나란히 열어 비교하실 수 있습니다.

**내 한글 파일도 [가입 없이 5페이지까지 무료로 변환](https://readasoft.com/hwp-to-markdown.html?ref=gh)해 보실 수 있습니다.** 컴퓨터 여러 폴더에 흩어진 한글 파일을 찾아 정리하실 때는 무료 윈도 프로그램 [리다 앱](https://readasoft.com/app.html?ref=gh)을 사용해 보세요.

변환에는 [리다](https://readasoft.com/?ref=gh)를 사용했습니다. 리다는 한글(HWP) 문서를 AI가 쓸 수 있는 데이터로 변환하고, 원본과 대조해 검증까지 해 드리는 서비스입니다. 병합된 셀이 있는 표는 HTML 표로, 한글 수식은 [LaTeX로 변환](#한글-수식을-latex로-변환)합니다. 변환 엔진의 소스 코드는 공개하지 않으며, 이 저장소에도 포함되어 있지 않습니다.

## HWP 변환 정확도 벤치마크 99건

표 안의 표, 합친 셀, 각주, 수식이 든 행정규칙 별표와 서식 99건을 원본과 대조한 결과와 채점 프로그램을 [benchmark](benchmark/) 폴더에 공개합니다. 누구나 같은 파일로 다시 측정해 보실 수 있습니다.

## 공공데이터포털 한글 문서 1,004건 변환 정확도

공공데이터포털에 올라온 한글 문서 가운데 합친 셀, 표 안의 표, 각주, 수식이 든 1,004건(HWP 87건, HWPX 917건)을 변환해 원본과 대조했습니다. 리다의 안내 표지를 뺀 값으로 셀 2,314,261개 가운데 99.33%, 합친 셀 214,489개 가운데 99.68%가 원본과 같았습니다. 안내 표지를 빼지 않으면 셀은 97.58%입니다. 문서별 점수와 측정 방법은 [benchmark-datagokr](benchmark-datagokr/) 폴더에 있습니다.

## 공공기관이 공개한 마크다운 142건과 한글 원본 비교

글자가 99.9% 남은 마크다운에서도 합친 셀 3,795개의 표시는 하나도 남지 않았습니다. 한 기관이 한글 원본과 함께 공개한 142건을 대조한 결과이며, 리다로 변환한 것이 아닙니다. 측정 방법과 채점 프로그램은 [benchmark-public-markdown](benchmark-public-markdown/) 폴더에 있습니다.

## 샘플 문서

### 법령 서식과 별표 25건

| 문서 | 형식 | 페이지 | 살펴볼 부분 | 열어 보기 |
|---|---|---|---|---|
| 공소장 | HWP 5 | 1 | 빈칸을 채워 작성하는 본문이 표 안에 이어지는 서식 | [원본](samples/law-forms/indictment.hwp), [변환 결과](samples/law-forms/indictment.md), [검증 리포트](reports/law-forms/indictment.report.md) |
| 심판청구 보정서 | HWP 5 | 1 | 표 안에 다시 들어간 표, 아래쪽의 처리 절차 흐름 | [원본](samples/law-forms/appeal-correction.hwp), [변환 결과](samples/law-forms/appeal-correction.md), [검증 리포트](reports/law-forms/appeal-correction.report.md) |
| 조세심판청구에 대한 답변서 제출 | HWP 5 | 1 | 21열로 나뉜 공문 형식, 대괄호 체크란, 첨부서류 목록 | [원본](samples/law-forms/tax-appeal-reply.hwp), [변환 결과](samples/law-forms/tax-appeal-reply.md), [검증 리포트](reports/law-forms/tax-appeal-reply.report.md) |
| 소송대리인위임장 | HWP 5 | 1 | 빈칸과 대괄호 체크란이 있는 본문이 표 안에 이어지는 서식 | [원본](samples/law-forms/litigation-power-of-attorney.hwp), [변환 결과](samples/law-forms/litigation-power-of-attorney.md), [검증 리포트](reports/law-forms/litigation-power-of-attorney.report.md) |
| 용역표준계약서 | HWP 5 | 2 | 세로쓰기 제목 셀, 서명란, 뒷면의 산출내역서 | [원본](samples/law-forms/service-contract.hwp), [변환 결과](samples/law-forms/service-contract.md), [검증 리포트](reports/law-forms/service-contract.report.md) |
| 물품구매표준계약서 | HWP 5 | 1 | 세로쓰기 제목 셀, 금액 기재란, 서명란 | [원본](samples/law-forms/goods-purchase-contract.hwp), [변환 결과](samples/law-forms/goods-purchase-contract.md), [검증 리포트](reports/law-forms/goods-purchase-contract.report.md) |
| 소프트웨어사업 수행 실적 증명서 | HWP 5 | 1 | 27행 12열 표, 병합된 셀, 사업 목록과 유의 사항 | [원본](samples/law-forms/software-project-record.hwp), [변환 결과](samples/law-forms/software-project-record.md), [검증 리포트](reports/law-forms/software-project-record.report.md) |
| 안전ㆍ보건관리 업무계약서 | HWP 5 | 1 | 36행 15열 표와 대괄호 체크란 | [원본](samples/law-forms/safety-service-contract.hwp), [변환 결과](samples/law-forms/safety-service-contract.md), [검증 리포트](reports/law-forms/safety-service-contract.report.md) |
| 일반중개계약서 | HWP 5 | 2 | 표 안에 이어지는 계약 조항, 체크란, 뒷면의 서식 두 개 | [원본](samples/law-forms/brokerage-contract.hwp), [변환 결과](samples/law-forms/brokerage-contract.md), [검증 리포트](reports/law-forms/brokerage-contract.report.md) |
| 국가연구개발사업 협약서 | HWP 5 | 9 | 9페이지에 걸친 표 27개, 연차별 연구개발비 표, 협약 조문 | [원본](samples/law-forms/rnd-agreement.hwp), [변환 결과](samples/law-forms/rnd-agreement.md), [검증 리포트](reports/law-forms/rnd-agreement.report.md) |
| 기안문(별지 제1호서식) | HWP 5 | 1 | 기관명과 결재란이 포함된 공문 형식, 셀 안의 작은 표 | [원본](samples/law-forms/draft-document-1.hwp), [변환 결과](samples/law-forms/draft-document-1.md), [검증 리포트](reports/law-forms/draft-document-1.report.md) |
| 기안문(별지 제2호서식) | HWP 5 | 1 | 11열 결재란, 병합된 셀, 셀 안의 표 | [원본](samples/law-forms/draft-document.hwp), [변환 결과](samples/law-forms/draft-document.md), [검증 리포트](reports/law-forms/draft-document.report.md) |
| 노사협의회 회의록 | HWP 5 | 2 | 앞면과 뒷면, 가로세로로 병합된 셀 | [원본](samples/law-forms/labor-council-minutes.hwp), [변환 결과](samples/law-forms/labor-council-minutes.md), [검증 리포트](reports/law-forms/labor-council-minutes.report.md) |
| 자전거 이용 활성화계획 공고 | HWP 5 | 1 | 제목 행이 두 단으로 된 21열 계획표 | [원본](samples/law-forms/public-notice.hwp), [변환 결과](samples/law-forms/public-notice.md), [검증 리포트](reports/law-forms/public-notice.report.md) |
| 감사보고서 | HWP 5 | 1 | 한 페이지 분량의 본문이 셀 하나에 들어간 서식 | [원본](samples/law-forms/audit-report.hwp), [변환 결과](samples/law-forms/audit-report.md), [검증 리포트](reports/law-forms/audit-report.report.md) |
| 임직원 보수 일람표 | HWP 5 | 2 | 가로로 넓은 표, 뒷면의 코드표 | [원본](samples/law-forms/payroll-statement.hwp), [변환 결과](samples/law-forms/payroll-statement.md), [검증 리포트](reports/law-forms/payroll-statement.report.md) |
| 견적서 | HWP 5 | 1 | 세로로 병합된 셀이 있는 8열 표 | [원본](samples/law-forms/quotation.hwp), [변환 결과](samples/law-forms/quotation.md), [검증 리포트](reports/law-forms/quotation.report.md) |
| 지출결의서 | HWP 5 | 1 | 결재란이 포함된 19행 8열 표, 표 아래의 주석 | [원본](samples/law-forms/expenditure-resolution.hwp), [변환 결과](samples/law-forms/expenditure-resolution.md), [검증 리포트](reports/law-forms/expenditure-resolution.report.md) |
| 재직증명서 | HWP 5 | 1 | 셀 안에 들어간 작은 표 | [원본](samples/law-forms/employment-certificate.hwp), [변환 결과](samples/law-forms/employment-certificate.md), [검증 리포트](reports/law-forms/employment-certificate.report.md) |
| 사회적협동조합 사업결과 보고서 | HWP 5 | 4 | 병합된 셀이 많은 16열 표가 4페이지에 걸쳐 이어지는 서식 | [원본](samples/law-forms/cooperative-annual-report.hwp), [변환 결과](samples/law-forms/cooperative-annual-report.md), [검증 리포트](reports/law-forms/cooperative-annual-report.report.md) |
| 정보공개 운영실태 | HWP 5 | 2 | 최대 27열 통계표, 여러 단으로 된 제목 행 | [원본](samples/law-forms/disclosure-status.hwp), [변환 결과](samples/law-forms/disclosure-status.md), [검증 리포트](reports/law-forms/disclosure-status.report.md) |
| 정보공개처리대장 | HWP 5 | 2 | 제목 행이 여러 단으로 된 13열 대장, 뒤쪽의 작성방법 | [원본](samples/law-forms/disclosure-ledger.hwp), [변환 결과](samples/law-forms/disclosure-ledger.md), [검증 리포트](reports/law-forms/disclosure-ledger.report.md) |
| 개인정보파일 상세내역서 | HWP 5 | 1 | 가로세로로 병합된 제목 셀이 있는 17행 표 | [원본](samples/law-forms/personal-data-file-sheet.hwp), [변환 결과](samples/law-forms/personal-data-file-sheet.md), [검증 리포트](reports/law-forms/personal-data-file-sheet.report.md) |
| 과징금 부과기준(별표) | HWP 5 | 9 | 9페이지에 걸쳐 이어지는 기준표 | [원본](samples/law-forms/penalty-criteria-table.hwp), [변환 결과](samples/law-forms/penalty-criteria-table.md), [검증 리포트](reports/law-forms/penalty-criteria-table.report.md) |
| 술 품질인증서(영문, Liquor Quality Certificate) | HWP 5 | 1 | 병합된 셀 안의 영문 텍스트 | [원본](samples/law-forms/liquor-quality-certificate.hwp), [변환 결과](samples/law-forms/liquor-quality-certificate.md), [검증 리포트](reports/law-forms/liquor-quality-certificate.report.md) |

### 리다소프트가 직접 만든 문서 6건

내용과 수치는 샘플용으로 지어낸 것입니다.

| 문서 | 형식 | 페이지 | 살펴볼 부분 | 열어 보기 |
|---|---|---|---|---|
| 수학 연습 문제 | HWPX | 1 | 한글 수식 5개의 LaTeX 변환, 배점표 | [원본](samples/readasoft/math.hwpx), [변환 결과](samples/readasoft/math.md), [검증 리포트](reports/readasoft/math.report.md) |
| 행렬과 연립방정식 수식 모음 | HWPX | 1 | 행렬, 행렬식, 연립방정식 등 한글 수식 17개의 LaTeX 변환, 표 안의 수식 | [원본](samples/readasoft/math-linear-algebra.hwpx), [변환 결과](samples/readasoft/math-linear-algebra.md), [검증 리포트](reports/readasoft/math-linear-algebra.report.md) |
| 화학식과 화학 반응식 모음 | HWPX | 1 | 화학 반응식, 이온식 등 한글 수식 18개의 LaTeX 변환, 표 안의 화학식 | [원본](samples/readasoft/chemistry.hwpx), [변환 결과](samples/readasoft/chemistry.md), [검증 리포트](reports/readasoft/chemistry.report.md) |
| 연구 계획서 | HWPX | 1 | 본문 속 수식, 제목 행이 굵은 표 | [원본](samples/readasoft/plan.hwpx), [변환 결과](samples/readasoft/plan.md), [검증 리포트](reports/readasoft/plan.report.md) |
| 2단 소식지 | HWP 5 | 1 | 다단 편집 문서의 읽는 순서 | [원본](samples/readasoft/news.hwp), [변환 결과](samples/readasoft/news.md), [검증 리포트](reports/readasoft/news.report.md) |
| 짧은 보고서 | HWP 5 | 1 | 번호가 붙은 문단과 단순한 표 | [원본](samples/readasoft/report.hwp), [변환 결과](samples/readasoft/report.md), [검증 리포트](reports/readasoft/report.report.md) |

변환 결과는 사이트에서 받은 그대로이며 손으로 수정하지 않았습니다. 변환 엔진이 바뀌면 전체 문서를 다시 변환합니다. 마지막으로 변환한 날은 2026-12-28입니다. 1990년대에 사용하던 구형 HWP 3 파일도 변환할 수 있지만, 이 저장소에는 아직 HWP 3 샘플이 없습니다.

## 한글 수식을 LaTeX로 변환

한글 문서의 수식은 한글 수식 편집기의 문법으로 파일 안에 텍스트로 저장되어 있습니다. PDF로 저장하면 이 문법이 사라져, 화면에 보이는 모양만으로 수식을 다시 인식해야 합니다. 리다는 HWP와 HWPX 파일에 입력된 수식을 직접 읽어 LaTeX로 변환하므로 이미지 인식을 거치지 않습니다.

아래는 [수학 연습 문제](samples/readasoft/math.md)에 포함된 정적분, 근의 공식, 행렬입니다.

| 한글 파일에 저장된 수식 | 변환된 LaTeX |
|---|---|
| `int _{0} ^{1} x ^{2} dx = 1 over 3` | `\int_{0}^{1} x^{2} \,dx = \frac{1}{3}` |
| `x = {-b +- sqrt {b ^{2} -4ac}} over {2a}` | `x = \frac{-b \pm \sqrt{b^{2} -4ac}}{2a}` |
| `A = pmatrix {1 & 2 # 3 & 4}` | `A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}` |

행렬식과 역행렬은 [행렬과 연립방정식 수식 모음](samples/readasoft/math-linear-algebra.md)에서, 화학 반응식은 [화학식과 화학 반응식 모음](samples/readasoft/chemistry.md)에서 더 보실 수 있습니다. 세 문서의 수식 40개는 모두 원본과 하나씩 대조했습니다. 검증 리포트는 수식의 의미까지 측정하지는 않으므로, 원본과 결과를 함께 열어 확인해 보시기 바랍니다.

## 변환 결과 읽는 방법

- 표나 수식이 있는 파일은 첫 줄의 `> [형식 안내] …`에 어떤 형식으로 변환했는지 표시합니다.
- `<!-- 1쪽 -->`은 페이지가 시작하는 위치입니다. HTML 주석이라 화면에는 보이지 않습니다.
- 표 밖의 굵은 글씨(제목, 소제목 등)는 `**…**`로 표시합니다.
- 단순한 표는 마크다운 표로 변환합니다. 일부 표는 맨 위에 빈 제목 행이 붙습니다.
- 병합된 셀이나 표 안의 표가 있으면 HTML `<table>`로 변환합니다. 셀 안의 줄바꿈, 굵은 글씨, 글자 색도 HTML(`<br>`, `<strong>`, `<span style>`)로 남깁니다.
- 수식은 `$…$` 형식으로 본문 안에 표시합니다.
- `[쪽 나눔]`과 `[단 나눔]`은 원본에서 쪽과 단을 나눈 위치입니다.
- `[세로쓰기]`는 원본에서 세로로 쓴 셀이라는 표시입니다.

## 검증 리포트

`reports/` 폴더에 문서마다 검증 리포트가 하나씩 있습니다. [리다 무료 점검](https://readasoft.com/audit.html?ref=gh)으로 2026-12-28에 만들었습니다. 검증기는 변환 엔진과 별도로 만든 도구입니다. 원본 파일을 정답지로 놓고 읽지 못한 글자, 누락된 글자, 잘못 변환된 글자, 누락된 셀, 의미가 달라진 부분(셀 위치, 병합, 읽는 순서, 목록), 깨진 행을 문서마다 측정합니다.

**31건 모두 오류가 발견되지 않았습니다.** 수식의 의미나 일부 셀의 위치처럼 아직 측정하지 않는 항목은 리포트마다 따로 표시했습니다. 이 항목의 0은 「오류 없음」이 아니라 「측정하지 않음」이라는 뜻입니다. 항목별 설명은 [검증 리포트 읽는 방법](reports/README.md)에 있습니다. 검증 도구 지문: 2e16f347057031b5.

## 내 한글 파일 변환해 보기

- 변환: [readasoft.com/hwp-to-markdown.html](https://readasoft.com/hwp-to-markdown.html?ref=gh)에서 가입 없이 5페이지, 무료로 가입하면 300페이지까지 변환할 수 있습니다. 업로드한 파일은 변환이 끝나면 바로 삭제합니다.
- 윈도 프로그램: [리다 앱](https://readasoft.com/app.html?ref=gh)은 선택한 폴더에서 HWP, HWPX 파일을 찾아 이름, 위치, 페이지 수를 한 화면에 보여 주고, 이름이 달라도 내용이 같은 파일을 묶어 줍니다. 목록 보기와 정리는 무료입니다. Windows 10, 11(64비트)에서 사용할 수 있습니다.
- 출력 형식: 마크다운, JSON, HTML, XML, LaTeX를 지원합니다. 이 저장소에는 마크다운만 있습니다.
- 문서가 많다면: AI 학습이나 검색(RAG)에 사용할 한글 문서가 있으시면 몇 개만 saemi@readasoft.com 으로 보내 주십시오. 문서마다 변환 결과와 검증 리포트를 무료로 보내 드리겠습니다.

## 원본 출처

법령 서식과 별표는 국가법령정보센터(law.go.kr)에서 내려받은 부령, 총리령, 중앙선거관리위원회규칙의 별지 서식과 별표입니다. 저작권법 제7조에 따라 법령, 고시 등은 보호받는 저작물이 아닙니다.

| 문서 | 법령 | 서식 | 공포 번호, 시행일 | 서식 번호 |
|---|---|---|---|---|
| 공소장 | 군검찰 사건사무규칙 | 별지 제136호서식 | 국방부령 제1225호, 2026-10-02 | 18526435 |
| 심판청구 보정서 | 행정심판법 시행규칙 | 별지 제36호서식 | 총리령 제2121호, 2026-06-16 | 18193903 |
| 조세심판청구에 대한 답변서 제출 | 국세기본법 시행규칙 | 별지 제36호서식 | 재정경제부령 제18호, 2026-03-20 | 18068073 |
| 소송대리인위임장 | 국가를 당사자로 하는 소송에 관한 법률 시행규칙 | 별지 제33호서식 | 법무부령 제1128호, 2026-10-02 | 18492199 |
| 용역표준계약서 | 국가를 당사자로 하는 계약에 관한 법률 시행규칙 | 별지 제9호서식 | 재정경제부령 제59호, 2026-12-10 | 18687663 |
| 물품구매표준계약서 | 국가를 당사자로 하는 계약에 관한 법률 시행규칙 | 별지 제8호서식 | 재정경제부령 제59호, 2026-12-10 | 18687661 |
| 소프트웨어사업 수행 실적 증명서 | 소프트웨어 진흥법 시행규칙 | 별지 제28호서식 | 과학기술정보통신부령 제149호, 2025-04-30 | 17188179 |
| 안전ㆍ보건관리 업무계약서 | 산업안전보건법 시행규칙 | 별지 제5호서식 | 고용노동부령 제490호, 2026-12-08 | 18679657 |
| 일반중개계약서 | 공인중개사법 시행규칙 | 별지 제14호서식 | 국토교통부령 제1611호, 2026-08-28 | 18379907 |
| 국가연구개발사업 협약서 | 국가연구개발혁신법 시행규칙 | 별지 제2호서식 | 과학기술정보통신부령 제173호, 2026-08-20 | 18390241 |
| 기안문(별지 제1호서식) | 행정업무의 운영 및 혁신에 관한 규정 시행규칙 | 별지 제1호서식 | 행정안전부령 제408호, 2023-06-28 | 16123075 |
| 기안문(별지 제2호서식) | 행정업무의 운영 및 혁신에 관한 규정 시행규칙 | 별지 제2호서식 | 행정안전부령 제408호, 2023-06-28 | 16123077 |
| 노사협의회 회의록 | 근로자참여 및 협력증진에 관한 법률 시행규칙 | 별지 제3호서식 | 고용노동부령 제381호, 2023-06-08 | 15498719 |
| 자전거 이용 활성화계획 공고 | 자전거 이용 활성화에 관한 법률 시행규칙 | 별지 제1호서식 | 행정안전부령 제586호, 2025-10-31 | 17713079 |
| 감사보고서 | 사학기관 재무ㆍ회계 규칙에 대한 특례규칙 | 별지 제9호서식 | 교육부령 제303호, 2023-06-01 | 15481559 |
| 임직원 보수 일람표 | 사회복지법인 및 사회복지시설 재무·회계 규칙 | 별지 제4호의2서식 | 보건복지부령 제928호, 2023-01-01 | 15143419 |
| 견적서 | 식물신품종 보호법 시행규칙 | 별지 제16호서식 | 농림축산식품부령 제277호, 2017-07-12 | 6981788 |
| 지출결의서 | 정치자금사무관리 규칙 | 별지 제35호서식 | 중앙선거관리위원회규칙 제662호, 2026-07-10 | 18290553 |
| 재직증명서 | 지방공무원 인사기록ㆍ통계 및 인사사무 처리 규칙 | 별지 제28호서식 | 행정안전부령 제306호, 2022-01-13 | 14145101 |
| 사회적협동조합 사업결과 보고서 | 협동조합 기본법 시행규칙 | 별지 제24호서식 | 총리령 제2123호, 2026-06-24 | 18216713 |
| 정보공개 운영실태 | 공공기관의 정보공개에 관한 법률 시행규칙 | 별지 제12호서식 | 행정안전부령 제576호, 2025-09-19 | 17619611 |
| 정보공개처리대장 | 선거관리위원회 정보공개규칙 | 별지 제3호서식 | 중앙선거관리위원회규칙 제669호, 2026-10-23 | 18578443 |
| 개인정보파일 상세내역서 | 선거관리위원회 개인정보 보호에 관한 규칙 | 별지 제2호서식 | 선거관리위원회규칙 제596호, 2024-03-15 | 16113177 |
| 과징금 부과기준(별표) | 국가를 당사자로 하는 계약에 관한 법률 시행규칙 | 별표 4 | 재정경제부령 제59호, 2026-12-10 | 18687645 |
| 술 품질인증서(영문, Liquor Quality Certificate) | 전통주 등의 산업진흥에 관한 법률 시행규칙 | 별지 제10호서식 | 농림축산식품부령 제768호, 2026-05-21 | 18148765 |

## 이용 조건

`samples/law-forms/`의 원본은 저작권법 제7조에 따라 보호받지 않는 저작물입니다. `samples/readasoft/`의 원본과 모든 변환 결과, 이 설명서는 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ko)(리다소프트)으로 이용하실 수 있습니다.

## 문의

리다소프트, saemi@readasoft.com
