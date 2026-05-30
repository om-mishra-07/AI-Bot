from __future__ import annotations

import json
import re
from dataclasses import dataclass
from typing import Any

from jarvis.config import ToolName
from jarvis.memory.learning import LearningEngine


@dataclass(slots=True)
class IntentResult:
    tool: str
    parameters: dict[str, Any]
    confidence: float
    reasoning: str


class IntentEngine:
    def __init__(self, ollama_client, learning_engine: LearningEngine, model: str):
        self.ollama_client = ollama_client
        self.learning_engine = learning_engine
        self.model = model

    def _extract_json(self, text: str) -> dict[str, Any] | None:
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                pass

        cleaned = text.replace("```json", "").replace("```", "").strip()
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            return None

    def parse(self, user_input: str) -> IntentResult:
        wf = self.learning_engine.find_matching_workflow(user_input)
        if wf:
            return IntentResult(
                tool="workflow",
                parameters={"workflow": wf},
                confidence=0.99,
                reasoning="Matched learned workflow",
            )

        system_prompt = (
            "Return ONLY JSON: "
            '{"tool":"<name>","parameters":{},"confidence":0.0,"reasoning":"..."}. '
            "Valid tools: "
            + ", ".join([t.value for t in ToolName])
        )
        output = self.ollama_client.chat_stream(
            [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input},
            ],
            model=self.model,
        )

        payload = self._extract_json(output)
        if not payload:
            return IntentResult(
                tool=ToolName.DIRECT_RESPONSE.value,
                parameters={"prompt": user_input},
                confidence=0.2,
                reasoning="Could not parse JSON",
            )

        tool = str(payload.get("tool", ToolName.DIRECT_RESPONSE.value))
        valid = {t.value for t in ToolName}
        if tool not in valid:
            tool = ToolName.DIRECT_RESPONSE.value

        return IntentResult(
            tool=tool,
            parameters=dict(payload.get("parameters", {})),
            confidence=float(payload.get("confidence", 0.5)),
            reasoning=str(payload.get("reasoning", "")),
        )
