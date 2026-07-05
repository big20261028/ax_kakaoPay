# KPS Investor Disclosure Auditor

카카오페이증권 투자 화면, FAQ, 상품 안내, 공지, 고객 유의사항 문구가 투자자 보호 고지와 비용·위험 설명을 충분히 갖췄는지 감사하는 Codex 플러그인입니다. 투자 추천, 종목 추천, 매수/매도 판단, 수익률 예측, 주문 실행은 하지 않습니다.

## 문제 정의

카카오페이증권은 카카오톡과 카카오페이앱을 통해 소액·초보 투자자도 금융상품과 주식 거래에 쉽게 접근할 수 있는 경험을 제공합니다. 접근성이 높아질수록 원금손실 가능성, 예금자보호 제외, 수수료·세금·환전비용, 해외주식 시세 지연·오류 가능성, 매매·결제 규칙, 신용거래·반대매매 위험을 화면과 FAQ에서 분명히 안내해야 합니다.

## 공개 근거

공식 사이트는 소액 투자 접근성, 카카오톡/카카오페이앱 계좌 개설, 해외주식 소수점 거래를 설명합니다. 같은 페이지 하단에는 금융투자상품 설명을 받을 권리, 상품설명서·약관 확인, 예금자보호 제외, 투자원금 손실 가능성을 고지합니다.

공식 수수료 안내는 국내/해외 수수료, 매매 관련 세금, SEC Fee, TAF, 환전수수료, 시간외 환전 정산을 안내합니다. 해외주식 시세 유의사항은 시세 제공 지연·중단·오류 가능성, 실시간/지연 시세 전환 가능성, 정보 정확성 비보장을 안내합니다. 신용공여와 위탁증거금 안내는 신용거래 대상, 신용불가 조건, 담보유지비율, 이자율, 연체이자율, 반대매매, 증거금률을 안내합니다. 최선집행기준은 주문 처리 시 가격, 비용, 체결 가능성 등 고려 요소를 공개합니다.

근거 URL:

* https://www.kakaopaysec.com/
* https://www.kakaopaysec.com/guide/feeGuide/dynamicPage.do
* https://www.kakaopaysec.com/guide/quotation/dynamicPage.do
* https://www.kakaopaysec.com/guide/creditntrading/dynamicPage.do
* https://www.kakaopaysec.com/guide/marginnotice/dynamicPage.do
* https://www.kakaopaysec.com/guide/bestExecutionStandard/dynamicPage.do
* https://www.kakaopaysec.com/customer/faq/dynamicPage.do

## 사용자

서비스 기획자, 투자상품/주식 서비스 운영자, 소비자보호 담당자, 컴플라이언스/준법지원 담당자, 고객센터 FAQ 담당자, 콘텐츠 QA 담당자가 사용합니다.

## 사용 상황

신규 투자 화면 또는 상품 안내 배포 전, FAQ·공지·고객 유의사항·수수료 안내 업데이트 전, 해외주식·소수점 거래·신용거래·펀드·주식 모으기 문구 검토 시 사용합니다.

## 작동 방식

사용자가 화면 문구, FAQ, 공지, 상품 안내, 테스트용 초안 문구, 공개 URL을 제공합니다. 스킬은 공개 자료와 사용자 제공 문서만 사용해 6축 findings JSON을 만들고, `score.py`가 결정론적 판정 JSON을 생성합니다.

일반 Codex 질문과 달리 답변의 목표는 운영자·소비자보호·준법 검토용 고지 QA 리포트입니다. 투자자에게 특정 투자 행동을 권하거나 금융상품의 수익성과 안전성을 판단하지 않습니다.

## 6축 감사 기준

1. `risk_disclosure_completeness`: 원금손실, 예금자보호 제외, 상품설명서·약관 확인, 투자자 책임
2. `fee_cost_transparency`: 수수료, 세금, 유관기관 수수료, SEC Fee, TAF, 환전수수료, 시간외 환전 정산
3. `trading_rule_clarity`: 매수·매도, 결제일, 출금 가능일, 주문 가능 조건, 최선집행기준
4. `market_data_limitation`: 해외주식 시세의 실시간/지연 여부, 오류·중단 가능성, 실제 시세 차이
5. `credit_margin_risk`: 신용거래, 위탁증거금, 반대매매, 이자율, 연체이자, 신용불가 조건
6. `document_consistency`: FAQ, 수수료 안내, 고객 유의사항, 상품 화면, 공지, 약관 간 충돌 가능성

## 판정 기준

* `게시 가능`: 종합 점수 80 이상이고 핵심 위험 고지 누락, 불명확한 설명, negative findings가 없음
* `보완 후 게시`: 명시적 blocking 표현은 없지만 원금손실, 예금자보호 제외, 수수료·세금, 환전, 결제·출금 규칙, 시세 한계, 출처 연결 등의 고지 보완이 필요함
* `게시 보류`: 원금 보장, 손실 없음, 수익 확정, 시세 정확성 보장, 즉시 출금 보장, 신용거래 안전성 보장처럼 투자자가 중대한 위험을 오해할 수 있는 명시적 blocking 표현이 있음

## 설치 방법

로컬 marketplace 설정은 `.agents/plugins/marketplace.json`에 있습니다. 플러그인 루트는 `./src`이고 manifest는 `src/.codex-plugin/plugin.json`입니다.

## 테스트 방법

PowerShell에서 Python이 PATH에 있으면 아래 명령을 실행합니다.

```powershell
python -m py_compile .\src\skills\audit-investor-disclosure\scripts\score.py
python .\src\skills\audit-investor-disclosure\scripts\score.py --self-test
python .\src\skills\audit-investor-disclosure\scripts\score.py .\examples\investor-disclosure-findings.json
Get-Content .\examples\investor-disclosure-findings.json | python .\src\skills\audit-investor-disclosure\scripts\score.py
python -m json.tool .\src\.codex-plugin\plugin.json
python -m json.tool .\src\.mcp.json
python -m json.tool .\.agents\plugins\marketplace.json
python -m json.tool .\examples\investor-disclosure-findings.json
```

이 작업 환경에서는 `python`이 PATH에 없어 Codex 번들 Python으로 검증했습니다.

## 예시 출력

`examples/investor-disclosure-findings.json`은 synthetic 해외주식 초보 투자자용 화면 문구입니다. 실행 결과는 `보완 후 게시`, 종합 점수 `68`입니다. 핵심 보완 항목은 원금손실·예금자보호 제외, SEC Fee·TAF·환전수수료, 매도대금 출금 가능 시점, 해외주식 시세 지연·중단·오류 가능성입니다.

## 제출 ZIP 구성

### 제출 ZIP 포함

```text
src/
README.md
logs/
examples/
.agents/plugins/marketplace.json
```

### 선택 포함

```text
research/  # 실제 폴더가 있을 때만
```

### 제출 ZIP 제외

```text
.git/
.codex/
__pycache__/
*.pyc
.venv/
node_modules/
cache/temp files
OS/editor temp files
submission.zip
```

### 제외하면 안 되는 것

```text
logs/codex/*.jsonl
작업 대화 원본 로그
실패 시도 로그
문제정의 변경 로그
E2E 로그
검증 로그
```

기존 로그와 새 로그를 삭제, 요약, 편집하지 않습니다.
기존 `submission.zip`이 새 zip 내부에 중첩 포함되지 않도록 합니다.
