from dataclasses import dataclass, field
from typing import List


@dataclass
class ResearchTrace:
    steps: List[str] = field(default_factory=list)

    def add(self, message: str):
        self.steps.append(message)