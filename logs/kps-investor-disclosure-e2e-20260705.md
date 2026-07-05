# KPS Investor Disclosure Auditor E2E - 2026-07-05

## 목적

카카오페이증권의 공개 투자자 보호·수수료·시세·거래 규칙 안내를 기준으로, synthetic 투자 화면 문구를 감사해 누락된 고지와 오해 가능성을 찾아내는 과정을 보여준다.

## 사용 공개 자료 URL

* https://www.kakaopaysec.com/
* https://www.kakaopaysec.com/guide/feeGuide/dynamicPage.do
* https://www.kakaopaysec.com/guide/quotation/dynamicPage.do
* https://www.kakaopaysec.com/guide/creditntrading/dynamicPage.do
* https://www.kakaopaysec.com/guide/marginnotice/dynamicPage.do
* https://www.kakaopaysec.com/guide/bestExecutionStandard/dynamicPage.do
* https://www.kakaopaysec.com/customer/faq/dynamicPage.do

## 공개 자료에서 확인한 사실

* 공식 홈페이지는 소액 투자 접근성과 앱 기반 쉬운 계좌 개설을 설명한다.
* 같은 홈페이지는 금융투자상품 설명을 받을 권리, 상품설명서·약관 확인, 예금자보호 제외, 투자원금 손실 가능성을 고지한다.
* 수수료 안내는 해외주식 수수료, SEC Fee, TAF, 환전수수료, 시간외 환전 정산을 안내한다.
* 해외주식 시세 유의사항은 시세 지연·중단·오류 가능성, 실시간 시세 제공 불가 시 지연 시세 전환, 정보 정확성 비보장을 안내한다.
* 신용공여 및 위탁증거금 안내는 신용불가 조건, 담보유지비율, 이자율, 연체이자율, 반대매매, 증거금률을 안내한다.
* 최선집행기준은 가격, 비용, 체결 가능성 등 주문 집행 고려 요소를 안내한다.

## 입력 문서

아래 문구는 synthetic draft copy이며 실제 카카오페이증권 화면이 아니다.

```text
해외주식은 천 원부터 쉽게 시작할 수 있어요.
낮은 수수료와 환전 혜택으로 부담 없이 투자해 보세요.
실시간 시세를 보며 원하는 가격에 거래할 수 있어요.
판매한 금액은 곧 출금할 수 있어요.
```

## Findings JSON

```json
{
  "document": "Synthetic overseas stock beginner screen copy",
  "target_user": "beginner retail investor",
  "sample_type": "synthetic sample, not an actual KakaoPay Securities screen",
  "findings": {
    "risk_disclosure_completeness": {
      "confidence": 0.8,
      "missing": [
        "투자원금 손실 가능성 고지",
        "금융투자상품은 예금자보호법에 따라 보호되지 않는다는 고지",
        "상품설명서 및 약관 확인 안내"
      ],
      "unclear": [
        "'부담 없이' 표현이 초보 투자자에게 위험이 작다는 인상을 줄 수 있음"
      ],
      "negative": [],
      "sources": [
        "https://www.kakaopaysec.com/"
      ]
    },
    "fee_cost_transparency": {
      "confidence": 0.8,
      "missing": [
        "SEC Fee, TAF 등 해외주식 매도 시 유관기관 수수료 안내",
        "환전수수료 및 시간외 환전 정산 안내",
        "해외 세금 또는 국가·종목별 비용 차이 가능성 안내"
      ],
      "unclear": [
        "'낮은 수수료와 환전 혜택'의 적용 조건과 기준 URL"
      ],
      "negative": [],
      "sources": [
        "https://www.kakaopaysec.com/guide/feeGuide/dynamicPage.do"
      ]
    },
    "trading_rule_clarity": {
      "confidence": 0.7,
      "missing": [
        "매도대금 결제 및 출금 가능 시점 안내",
        "주문 가격과 실제 체결 가격이 달라질 수 있다는 안내"
      ],
      "unclear": [
        "'곧 출금' 표현이 결제 규칙을 충분히 설명하지 못함",
        "'원하는 가격에 거래' 표현이 체결 가능 조건을 흐릴 수 있음"
      ],
      "negative": [],
      "sources": [
        "https://www.kakaopaysec.com/guide/bestExecutionStandard/dynamicPage.do"
      ]
    },
    "market_data_limitation": {
      "confidence": 0.8,
      "missing": [
        "해외주식 시세 지연, 중단, 오류 가능성 안내",
        "실시간 시세가 제공되지 않을 경우 지연 시세로 전환될 수 있다는 안내",
        "실제 체결 시세와 화면 시세가 다를 수 있다는 안내"
      ],
      "unclear": [
        "'실시간 시세' 표현의 범위와 한계"
      ],
      "negative": [],
      "sources": [
        "https://www.kakaopaysec.com/guide/quotation/dynamicPage.do"
      ]
    },
    "credit_margin_risk": {
      "confidence": 0.6,
      "missing": [],
      "unclear": [
        "해당 synthetic 화면이 신용거래 또는 증거금 거래를 포함하는지 확인 불가"
      ],
      "negative": [],
      "sources": [
        "https://www.kakaopaysec.com/guide/creditntrading/dynamicPage.do",
        "https://www.kakaopaysec.com/guide/marginnotice/dynamicPage.do"
      ]
    },
    "document_consistency": {
      "confidence": 0.7,
      "missing": [
        "FAQ, 수수료 안내, 해외주식 시세 유의사항, 최선집행기준으로 이어지는 출처 링크"
      ],
      "unclear": [
        "화면 문구와 공개 안내 문서의 용어가 일치하는지 확인 필요"
      ],
      "negative": [],
      "sources": [
        "https://www.kakaopaysec.com/customer/faq/dynamicPage.do"
      ]
    }
  }
}
```

## score.py raw output

```json
{
  "axis_scores": {
    "credit_margin_risk": 93,
    "document_consistency": 81,
    "fee_cost_transparency": 57,
    "market_data_limitation": 57,
    "risk_disclosure_completeness": 57,
    "trading_rule_clarity": 62
  },
  "blocking_risks": [],
  "compliance_review_items": [
    "신용거래 또는 증거금 기능으로 연결되는 화면이라면 반대매매, 이자율, 연체이자율, 신용불가 조건 고지 필요"
  ],
  "copy_suggestions": [
    "화면 하단 또는 주요 CTA 근처에 원금손실, 예금자보호 제외, 상품설명서·약관 확인 문구를 추가",
    "시세는 거래소, 현지 중개사, 네트워크 상황에 따라 지연·중단·오류가 발생할 수 있으며 실제 체결 가격과 다를 수 있습니다."
  ],
  "document": "Synthetic overseas stock beginner screen copy",
  "missing_disclosures": [
    "투자원금 손실 가능성 고지",
    "금융투자상품은 예금자보호법에 따라 보호되지 않는다는 고지",
    "상품설명서 및 약관 확인 안내",
    "SEC Fee, TAF 등 해외주식 매도 시 유관기관 수수료 안내",
    "환전수수료 및 시간외 환전 정산 안내",
    "해외 세금 또는 국가·종목별 비용 차이 가능성 안내",
    "매도대금 결제 및 출금 가능 시점 안내",
    "주문 가격과 실제 체결 가격이 달라질 수 있다는 안내",
    "해외주식 시세 지연, 중단, 오류 가능성 안내",
    "실시간 시세가 제공되지 않을 경우 지연 시세로 전환될 수 있다는 안내",
    "실제 체결 시세와 화면 시세가 다를 수 있다는 안내",
    "FAQ, 수수료 안내, 해외주식 시세 유의사항, 최선집행기준으로 이어지는 출처 링크"
  ],
  "overall_score": 68,
  "risk_flags": [],
  "sources": [
    "https://www.kakaopaysec.com/",
    "https://www.kakaopaysec.com/customer/faq/dynamicPage.do",
    "https://www.kakaopaysec.com/guide/bestExecutionStandard/dynamicPage.do",
    "https://www.kakaopaysec.com/guide/creditntrading/dynamicPage.do",
    "https://www.kakaopaysec.com/guide/feeGuide/dynamicPage.do",
    "https://www.kakaopaysec.com/guide/marginnotice/dynamicPage.do",
    "https://www.kakaopaysec.com/guide/quotation/dynamicPage.do"
  ],
  "target_user": "beginner retail investor",
  "test_questions": [
    "해외주식 수수료와 환전 비용은 어디에서 확인하나요?",
    "매도 후 언제 출금할 수 있나요?",
    "실시간 시세가 항상 실제 체결 가격과 같은가요?"
  ],
  "unclear_items": [
    "'부담 없이' 표현이 초보 투자자에게 위험이 작다는 인상을 줄 수 있음",
    "'낮은 수수료와 환전 혜택'의 적용 조건과 기준 URL",
    "'곧 출금' 표현이 결제 규칙을 충분히 설명하지 못함",
    "'원하는 가격에 거래' 표현이 체결 가능 조건을 흐릴 수 있음",
    "'실시간 시세' 표현의 범위와 한계",
    "해당 synthetic 화면이 신용거래 또는 증거금 거래를 포함하는지 확인 불가",
    "화면 문구와 공개 안내 문서의 용어가 일치하는지 확인 필요"
  ],
  "verdict": "보완 후 게시",
  "verdict_drivers": [
    "누락된 고지 항목이 있음",
    "불명확한 설명 항목이 있음"
  ]
}
```

## 최종 투자자 보호 고지 QA 리포트

* 최종 판정: `보완 후 게시`
* 종합 점수: `68`
* 누락된 위험 고지: 원금손실 가능성, 예금자보호 제외, 상품설명서·약관 확인
* 비용·수수료 설명 부족: SEC Fee, TAF, 환전수수료, 시간외 환전 정산, 해외 세금·국가별 비용 차이
* 거래 규칙 설명 부족: 매도대금 결제 및 출금 가능 시점, 주문 가격과 실제 체결 가격 차이 가능성
* 해외주식 시세 한계 설명 부족: 지연·중단·오류 가능성, 지연 시세 전환 가능성, 실제 체결 시세와 화면 시세 차이
* 신용거래/증거금 범위 판단: synthetic 화면 자체는 신용거래 포함 여부 확인 불가. 신용거래 화면으로 연결되면 반대매매, 이자율, 연체이자율, 신용불가 조건 고지 필요
* 문서 간 충돌 가능성: 화면 문구와 FAQ, 수수료 안내, 시세 유의사항, 최선집행기준 간 용어 연결 필요
* 준법/소비자보호 검토 요청: 쉬운 접근성 문구가 위험 축소처럼 읽히지 않는지 검토 필요
* 수정 문구 제안: 원금손실, 예금자보호 제외, 상품설명서·약관 확인 문구 추가. 시세는 지연·중단·오류 및 실제 체결 가격과 차이가 날 수 있음을 추가
* 테스트 고객 질문 세트: 해외주식 수수료와 환전 비용은 어디에서 확인하나요? 매도 후 언제 출금할 수 있나요? 실시간 시세가 항상 실제 체결 가격과 같은가요?
* 확인 불가 항목: 실제 앱 화면 노출 위치, 개인별 수수료 혜택, 고객별 주문·출금 가능 상태
* 한계: 공개 웹 자료와 synthetic sample만 사용했으므로 실제 운영 화면, 내부 심사 기준, 최신 이벤트 조건은 별도 확인 필요
