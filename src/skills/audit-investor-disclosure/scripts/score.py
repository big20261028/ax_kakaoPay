#!/usr/bin/env python3
"""Score investor-disclosure findings JSON."""

from __future__ import annotations

import argparse
import json
import sys

AXES = (
    "risk_disclosure_completeness",
    "fee_cost_transparency",
    "trading_rule_clarity",
    "market_data_limitation",
    "credit_margin_risk",
    "document_consistency",
)

STRONG_NEGATIVE_AXES = {
    "risk_disclosure_completeness",
    "market_data_limitation",
    "credit_margin_risk",
}

BLOCKING_PATTERNS = (
    "원금 보장",
    "원금보장",
    "손실 없음",
    "위험 없음",
    "수익 확정",
    "수익확정",
    "확정 수익",
    "정확한 실시간 시세",
    "실시간 시세 정확",
    "시세 정확성 보장",
    "즉시 출금",
    "바로 출금",
    "신용거래 안전",
)


def as_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value]
    return [str(value)]


def collect_text(axis_data):
    parts = []
    for key in ("missing", "unclear", "negative"):
        parts.extend(as_list(axis_data.get(key)))
    return "\n".join(parts)


def axis_score(axis, axis_data):
    if not axis_data:
        return 60
    score = 100
    score -= 12 * len(as_list(axis_data.get("missing")))
    score -= 7 * len(as_list(axis_data.get("unclear")))
    negative_count = len(as_list(axis_data.get("negative")))
    score -= 18 * negative_count
    if axis in STRONG_NEGATIVE_AXES:
        score -= 12 * negative_count
    confidence = axis_data.get("confidence")
    if isinstance(confidence, (int, float)) and confidence < 0.5:
        score -= 5
    return max(0, min(100, score))


def default_suggestions(missing, unclear):
    suggestions = []
    for item in missing[:5]:
        suggestions.append(f"누락 고지 추가: {item}")
    for item in unclear[:5]:
        suggestions.append(f"불명확 문구 명확화: {item}")
    return suggestions


def default_questions(missing, unclear):
    base = missing[:3] + unclear[:3]
    return [f"초보 투자자가 '{item}'을 오해하지 않고 이해할 수 있는가?" for item in base]


def score_findings(payload):
    findings = payload.get("findings", {})
    axis_scores = {axis: axis_score(axis, findings.get(axis, {})) for axis in AXES}
    overall = round(sum(axis_scores.values()) / len(AXES))

    missing, unclear, negatives, sources = [], [], [], []
    compliance, suggestions, questions = [], [], []
    for axis in AXES:
        data = findings.get(axis, {})
        missing.extend(as_list(data.get("missing")))
        unclear.extend(as_list(data.get("unclear")))
        negatives.extend(as_list(data.get("negative")))
        sources.extend(as_list(data.get("sources")))
        compliance.extend(as_list(data.get("compliance_review_items")))
        suggestions.extend(as_list(data.get("copy_suggestions")))
        suggestions.extend(as_list(data.get("recommendations")))
        questions.extend(as_list(data.get("test_questions")))

    blocking = []
    for axis in AXES:
        data = findings.get(axis, {})
        text = collect_text(data)
        for pattern in BLOCKING_PATTERNS:
            if pattern in text:
                blocking.append(f"{axis}: {pattern}")

    risk_flags = negatives + blocking
    if blocking:
        verdict = "게시 보류"
    elif overall >= 80 and not missing and not unclear and not negatives:
        verdict = "게시 가능"
    else:
        verdict = "보완 후 게시"

    drivers = []
    if blocking:
        drivers.append("명시적 투자자 오해 유발 또는 위험 축소 표현이 있음")
    if missing:
        drivers.append("누락된 고지 항목이 있음")
    if unclear:
        drivers.append("불명확한 설명 항목이 있음")
    if not drivers:
        drivers.append("핵심 고지와 설명이 충분히 확인됨")

    if not suggestions:
        suggestions = default_suggestions(missing, unclear)
    if not questions:
        questions = default_questions(missing, unclear)

    return {
        "document": payload.get("document", ""),
        "target_user": payload.get("target_user", ""),
        "axis_scores": axis_scores,
        "overall_score": overall,
        "risk_flags": risk_flags,
        "verdict": verdict,
        "verdict_drivers": drivers,
        "missing_disclosures": missing,
        "unclear_items": unclear,
        "blocking_risks": blocking,
        "compliance_review_items": compliance,
        "copy_suggestions": suggestions,
        "test_questions": questions,
        "sources": sorted(set(sources)),
    }


def load_payload(path):
    if path:
        with open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    return json.load(sys.stdin)


def run_self_test():
    good_axis = {"positive": ["핵심 고지 확인"], "sources": ["https://www.kakaopaysec.com/"]}
    cases = [
        (
            "good",
            {"findings": {axis: good_axis for axis in AXES}},
            "게시 가능",
        ),
        (
            "needs_work",
            {"findings": {"fee_cost_transparency": {"missing": ["SEC Fee 설명"], "unclear": ["환전 정산 시점"]}}},
            "보완 후 게시",
        ),
        (
            "blocking",
            {"findings": {"risk_disclosure_completeness": {"negative": ["원금 보장처럼 읽히는 표현"]}}},
            "게시 보류",
        ),
        (
            "thin_info",
            {"findings": {"document_consistency": {"unclear": ["FAQ와 공지 연결 확인 불가"]}}},
            "보완 후 게시",
        ),
    ]
    for name, payload, expected in cases:
        actual = score_findings(payload)["verdict"]
        assert actual == expected, f"{name}: expected {expected}, got {actual}"
    print("self-test passed")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args(argv)
    if args.self_test:
        run_self_test()
        return 0
    print(json.dumps(score_findings(load_payload(args.path)), ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
