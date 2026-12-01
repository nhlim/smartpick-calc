# 스마트픽 생활·절세 계산기 7종 허브 + 영문 계산기 허브

생활비·세금 계산기 7종(한국어)과 글로벌 검색용 영문 계산기 3종을 함께 담은 모바일 퍼스트 정적 사이트입니다.

- 라이브: https://smartpick-calc.pages.dev/
- 영문 허브: https://smartpick-calc.pages.dev/en/
- 배포: Cloudflare Pages (GitHub `nhlim/smartpick-calc` 연동, push 시 자동 재배포)

## 한국어 계산기 7종

| 순서 | 계산기 | URL |
| --- | --- | --- |
| 1 | 겨울 전기요금 누진제·난방가전 계산기 | https://smartpick-electric-calc.pages.dev/ |
| 2 | 2026 연말정산 월세 세액공제 계산기 | https://smartpick-rent-tax-calc.pages.dev/ |
| 3 | 2026 프리랜서 3.3% 원천징수·환급 계산기 | https://smartpick-freelance-tax-calc.pages.dev/ |
| 4 | 2026 실업급여 모의계산기 | https://smartpick-unemployment-calc.pages.dev/ |
| 5 | 2026 퇴직금·퇴직소득세 계산기 | https://smartpick-severance-calc.pages.dev/ |
| 6 | 대출이자·상환 방식 비교 계산기 | `/loan/` (이 저장소) |
| 7 | 2026 연봉 실수령액·4대보험 계산기 | `/salary/` (이 저장소) |

1~5호는 각자의 Cloudflare Pages 프로젝트에서 서빙되고, 6~7호는 이 저장소의 서브 경로입니다. 1~7호 모두 하단에 허브로 돌아오는 링크가 있습니다.

## 영문 계산기 허브 (`/en/`)

| 순서 | 계산기 | URL |
| --- | --- | --- |
| 1 | Compound Interest & Investment Calculator | `/en/compound-interest/` |
| 2 | Freelance Hourly Rate & Take-Home Calculator | `/en/freelance-rate/` |
| 3 | Loan & Mortgage Payment Calculator | `/en/loan-payment/` |

영문 허브는 한국어 허브(`/`)와 상호 링크로 연결되어 있습니다.

## 구조

```
index.html                      한국어 허브 (7종 카드, WebSite + ItemList 7개)
loan/index.html                 대출이자·상환 방식 비교 (원리금균등·원금균등·만기일시)
salary/index.html               연봉 실수령액·4대보험 (2026 요율 + 간이세액표 전체 646행 내장)
en/index.html                   영문 허브 (WebSite + ItemList 3개)
en/compound-interest/index.html 복리·투자 계산기
en/freelance-rate/index.html    프리랜서 시급 역산 계산기
en/loan-payment/index.html      대출·모기지 상환 계산기 (추가 상환)
og.png                          1200×630 Open Graph 이미지 (make_og.py로 생성)
robots.txt, sitemap.xml, _headers
```

## 계산 기준 (2026년)

- **연봉 실수령액**: 국민연금 4.75%(기준소득월액 41만~659만, 2026.7~2027.6), 건강보험 3.595%(총 7.19%), 장기요양 건보료의 13.14%, 고용보험 0.9%. 소득세는 **소득세법 시행령 별표2 근로소득 간이세액표(2026.2.27 개정)** 646행을 그대로 내장해 조회하고, 8~20세 자녀 차감(20,830/45,830/33,330원)과 지방소득세 10%를 적용합니다. 월 과세급여 1,000만 원 초과분은 별표2 비고 산식으로 계산합니다.
- **대출이자**: 월 단위 원리금균등·원금균등·만기일시 상환 스케줄을 직접 시뮬레이션합니다. 거치기간은 이자만 납입으로 처리합니다.
- **영문 복리**: 명목 연이율을 복리 주기에 맞춰 실효 월이율로 환산하고, 매월 말 적립으로 계산합니다.
- **영문 대출**: 고정금리 원리금균등 + 추가 상환(extra payment)을 월 단위로 시뮬레이션합니다.

## 검증

- 계산 로직은 Python 레퍼런스 구현(`work/.calcwork/reference_calc.py`)과 브라우저 실제 입력 결과를 대조했습니다.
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
