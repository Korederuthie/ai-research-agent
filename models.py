from typing import List

from pydantic import BaseModel, Field


class ResearchSource(BaseModel):
    title: str = Field(
        description="The title or name of the source."
    )

    url: str = Field(
        description="The URL of the source."
    )

    source_type: str = Field(
        description=(
            "The type of source, such as Official Documentation, "
            "Research Paper, Technical Publication, News, or Blog."
        )
    )

    authority_score: int = Field(
        ge=1,
        le=5,
        description=(
            "Source authority from 1 to 5, where 5 is a highly "
            "authoritative primary source."
        )
    )


class ResearchReport(BaseModel):
    executive_summary: str
    key_findings: List[str]
    recommendation: str
    risks: List[str]
    confidence_score: float = Field(ge=0, le=1)
    sources: List[ResearchSource]

    research_trace: List[str] = Field(
        default_factory=list,
        description="High-level steps taken during the research process."
    )
    