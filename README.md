# 스마트픽 생활·절세 계산기 8종 허브 + 4개 언어 투자·복리 계산기

생활비·세금 계산기 8종(한국어), 영문 계산기 4종, 그리고 한국어·영어·일본어·번체중국어 투자·복리 계산기를 함께 담은 모바일 퍼스트 정적 사이트입니다.

- 라이브: https://smartpick-calc.pages.dev/
- 영문 허브: https://smartpick-calc.pages.dev/en/
- 배포: Cloudflare Pages (GitHub `nhlim/smartpick-calc` 연동, push 시 자동 재배포)

## 한국어 계산기 8종

| 순서 | 계산기 | URL |
| --- | --- | --- |
| 1 | 겨울 전기요금 누진제·난방가전 계산기 | https://smartpick-electric-calc.pages.dev/ |
| 2 | 2026 연말정산 월세 세액공제 계산기 | https://smartpick-rent-tax-calc.pages.dev/ |
| 3 | 2026 프리랜서 3.3% 원천징수·환급 계산기 | https://smartpick-freelance-tax-calc.pages.dev/ |
| 4 | 2026 실업급여 모의계산기 | https://smartpick-unemployment-calc.pages.dev/ |
| 5 | 2026 퇴직금·퇴직소득세 계산기 | https://smartpick-severance-calc.pages.dev/ |
| 6 | 대출이자·상환 방식 비교 계산기 | `/loan/` (이 저장소) |
| 7 | 2026 연봉 실수령액·4대보험 계산기 | `/salary/` (이 저장소) |
| 8 | 적립식 복리·목표 역산·배당 재투자 | `/compound/` (이 저장소) |

1~5호는 각자의 Cloudflare Pages 프로젝트에서 서빙되고, 6~8호는 이 저장소의 서브 경로입니다. 1~8호 모두 하단에 허브로 돌아오는 링크가 있습니다.

## 영문 계산기 허브 (`/en/`)

| 순서 | 계산기 | URL |
| --- | --- | --- |
| 1 | DCA & Compound Growth Calculator (목표 역산·DRIP 포함) | `/en/compound/` |
| 2 | Compound Interest & Investment Calculator | `/en/compound-interest/` |
| 3 | Freelance Hourly Rate & Take-Home Calculator | `/en/freelance-rate/` |
| 4 | Loan & Mortgage Payment Calculator | `/en/loan-payment/` |

영문 허브는 한국어 허브(`/`)와 상호 링크로 연결되어 있습니다.

## 4개 언어 투자·복리 계산기

같은 계산 엔진(`_style`·`_engine`은 빌드 시 각 페이지에 인라인)으로 만든 탭 3종 계산기입니다. 세금·한도 규칙은 언어권별로 다르게 적용합니다.

| 언어 | URL | 탭 | 세금·한도 |
| --- | --- | --- | --- |
| 한국어 | `/compound/` | 월 적립식 · 목표 역산 · 배당 재투자 | ISA 200만원 비과세·초과 9.9% / 일반 15.4% 연 과세, 연 납입한도 2,000만원 표시 |
| English | `/en/compound/` | Monthly DCA · Goal reverse · Dividends (DRIP) | 과세 계좌 15% 장기자본이득 vs Roth(0%), 2026 브래킷 기준 |
| 日本語 | `/ja/compound/` | 積立投資 · 目標額の逆算 · 配当再投資 | 新NISA 비과세 vs 課税口座 20.315%, つみたて枠120만·보유한도1,800만 표시 |
| 繁體中文 | `/tw/compound/` | 定期定額 · 目標逆算 · 配息再投入 | 자본이득 비과세 전제, 股利28% 분리과세·二代健保 2.11% 안내, 0050·S&P 500 프리셋 |

- 각 페이지 상단에 한/영/일/중 전환 링크와 허브 복귀 링크, `<head>`에 hreflang 4종을 넣었습니다.
- 공유 이미지는 `og-compound-ko|en|ja|tw.png`(1200×630)입니다.

## 구조

```
index.html                      한국어 허브 (8종 카드, WebSite + ItemList 8개)
loan/index.html                 대출이자·상환 방식 비교 (원리금균등·원금균등·만기일시)
salary/index.html               연봉 실수령액·4대보험 (2026 요율 + 간이세액표 전체 646행 내장)
compound/index.html             적립식 복리·목표 역산·배당 재투자 (한국어)
en/index.html                   영문 허브 (WebSite + ItemList 4개)
en/compound/index.html          DCA·목표 역산·DRIP (영문)
en/compound-interest/index.html 단순 복리·투자 계산기
en/freelance-rate/index.html    프리랜서 시급 역산 계산기
en/loan-payment/index.html      대출·모기지 상환 계산기 (추가 상환)
ja/compound/index.html          新NISA 複利シミュレーション
tw/compound/index.html          ETF 定期定額複利試算
og.png, og-compound-*.png       1200×630 Open Graph 이미지
robots.txt, sitemap.xml, _headers
```

## 계산 기준 (2026년)

- **연봉 실수령액**: 국민연금 4.75%(기준소득월액 41만~659만, 2026.7~2027.6), 건강보험 3.595%(총 7.19%), 장기요양 건보료의 13.14%, 고용보험 0.9%. 소득세는 **소득세법 시행령 별표2 근로소득 간이세액표(2026.2.27 개정)** 646행을 그대로 내장해 조회하고, 8~20세 자녀 차감(20,830/45,830/33,330원)과 지방소득세 10%를 적용합니다. 월 과세급여 1,000만 원 초과분은 별표2 비고 산식으로 계산합니다.
- **대출이자**: 월 단위 원리금균등·원금균등·만기일시 상환 스케줄을 직접 시뮬레이션합니다. 거치기간은 이자만 납입으로 처리합니다.
- **영문 복리**: 명목 연이율을 복리 주기에 맞춰 실효 월이율로 환산하고, 매월 말 적립으로 계산합니다.
- **투자·복리 4개 언어**: 명목 연이율을 `r_m = (1 + r/n)^(n/12) − 1`로 환산해 월 단위로 시뮬레이션합니다. 목표 역산은 세후 최종값이 목표와 같아지는 월 적립액을 이분법으로 찾아 10/100/1,000원(통화별) 단위로 올림합니다. 실질가치는 세후 금액을 `(1+물가)^연수`로 나눠 계산하고, 배당은 월 1/12씩 발생·연 1회 성장·지급 시 원천징수로 모델링합니다.
- **영문 대출**: 고정금리 원리금균등 + 추가 상환(extra payment)을 월 단위로 시뮬레이션합니다.

## 검증

- 계산 로직은 Python 레퍼런스 구현(`work/.calcwork/reference_calc.py`)과 브라우저 실제 입력 결과를 대조했습니다.
- 투자·복리 4개 언어는 별도 Python 레퍼런스 구현으로 6개 시나리오(복리 주기·물가·적립 증가·세율 변경)와 배당 재투자 2개 시나리오, 목표 역산 3개 케이스를 헤드리스 브라우저 값과 대조해 오차 0.5원 이내로 일치했습니다.
- 간이세액표는 국세청 공개 사례(월 3,500천원·가족 4명 = 49,340원) 및 공개 계산기 표(200만·250만·300만·350만·400만·500만·700만 원 구간)와 일치함을 확인했습니다.
- 배포 후 7개 URL의 HTTP 200과 브라우저 렌더링·계산 동작을 확인했습니다.

## 운영 채널

- 네이버 블로그: https://blog.naver.com/smartpickkr
- 유튜브: https://www.youtube.com/@smartpickkr
- 네이버 클립: https://clip.naver.com/@smartpickkr
- 티스토리(금융·절세): https://smartmoneykr.tistory.com
- 티스토리(AI 업무 자동화): https://bnfwannabe.tistory.com

## 변경 이력

- 2026-11-29 3종 허브 최초 배포
- 2026-11-29 4호(실업급여)·5호(퇴직금) 카드 추가, ItemList 5항목으로 확장, og.png 재생성
- 2026-12-01 6호(대출이자)·7호(연봉 실수령액) 추가로 7종 확장, `/en/` 영문 허브와 계산기 3종 신설, sitemap 7개 URL·og.png 7종으로 갱신
- 2026-12-02 8호 적립식 복리·목표 역산·배당 재투자(`/compound/`) 추가, 영문 `/en/compound/`·일본어 `/ja/compound/`·번체중국어 `/tw/compound/` 신설, 허브 8종·4종과 sitemap 11개 URL로 확장, 언어별 OG 이미지 추가
