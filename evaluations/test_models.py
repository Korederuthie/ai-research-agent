import pytest
from pydantic import ValidationError

from models import ResearchReport, ResearchSource


def create_valid_source():
    return ResearchSource(
        title="LangGraph Documentation",
        url="https://example.com",
        source_type="Official Documentation",
        authority_score=5,
    )


def test_valid_research_source():
    source = create_valid_source()

    assert source.title == "LangGraph Documentation"
    assert source.authority_score == 5


def test_valid_research_report():
    report = ResearchReport(
        executive_summary="Test summary.",
        key_findings=[
            "Finding one.",
            "Finding two.",
        ],
        recommendation="Test recommendation.",
        risks=[
            "Test risk."
        ],
        confidence_score=0.85,
        sources=[
            create_valid_source()
        ],
    )

    assert report.confidence_score == 0.85
    assert len(report.key_findings) == 2
    assert len(report.sources) == 1


def test_confidence_cannot_exceed_one():
    with pytest.raises(ValidationError):
        ResearchReport(
            executive_summary="Test summary.",
            key_findings=["Finding."],
            recommendation="Recommendation.",
            risks=["Risk."],
            confidence_score=1.5,
            sources=[create_valid_source()],
        )


def test_confidence_cannot_be_negative():
    with pytest.raises(ValidationError):
        ResearchReport(
            executive_summary="Test summary.",
            key_findings=["Finding."],
            recommendation="Recommendation.",
            risks=["Risk."],
            confidence_score=-0.5,
            sources=[create_valid_source()],
        )


def test_authority_score_cannot_exceed_five():
    with pytest.raises(ValidationError):
        ResearchSource(
            title="Test Source",
            url="https://example.com",
            source_type="Blog",
            authority_score=10,
        )


def test_authority_score_cannot_be_below_one():
    with pytest.raises(ValidationError):
        ResearchSource(
            title="Test Source",
            url="https://example.com",
            source_type="Blog",
            authority_score=0,
        )