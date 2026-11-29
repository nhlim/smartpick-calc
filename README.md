# 스마트픽 생활·절세 계산기 5종 허브

생활비·세금 계산기 5종을 한곳에 모은 모바일 퍼스트 정적 페이지입니다.

- 라이브: https://smartpick-calc.pages.dev/
- 배포: Cloudflare Pages (GitHub `nhlim/smartpick-calc` 연동, push 시 자동 재배포)

## 연결된 계산기

| 순서 | 계산기 | URL |
| --- | --- | --- |
| 1 | 겨울 전기요금 누진제·난방가전 계산기 | https://smartpick-electric-calc.pages.dev/ |
| 2 | 2026 연말정산 월세 세액공제 계산기 | https://smartpick-rent-tax-calc.pages.dev/ |
| 3 | 2026 프리랜서 3.3% 원천징수·환급 계산기 | https://smartpick-freelance-tax-calc.pages.dev/ |
| 4 | 2026 실업급여 모의계산기 | https://smartpick-unemployment-calc.pages.dev/ |
| 5 | 2026 퇴직금·퇴직소득세 계산기 | https://smartpick-severance-calc.pages.dev/ |

1~5호 계산기 하단에는 모두 이 허브로 돌아오는 링크가 있습니다.

## 구조

- `index.html` — 단일 파일(HTML/CSS 인라인). 카드 5개·안내·쿠팡 파트너스 배너·운영 채널 링크
- JSON-LD — `WebSite` + `ItemList`(5항목, 각 position·name·description·url)
- `og.png` — 1200×630 Open Graph 이미지 (`make_og.py`로 생성)
- `robots.txt`, `sitemap.xml`, `_headers` — SEO·보안 헤더

## 운영 채널

- 네이버 블로그: https://blog.naver.com/smartpickkr
- 유튜브: https://www.youtube.com/@smartpickkr
- 네이버 클립: https://clip.naver.com/@smartpickkr
- 티스토리(금융·절세): https://smartmoneykr.tistory.com
- 티스토리(AI 업무 자동화): https://bnfwannabe.tistory.com

## 변경 이력

- 2026-11-29 3종 허브 최초 배포
- 2026-11-29 4호(실업급여)·5호(퇴직금) 카드 추가, ItemList 5항목으로 확장, og.png 재생성
