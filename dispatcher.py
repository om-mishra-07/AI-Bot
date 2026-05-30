from __future__ import annotations

from jarvis.tools.base import BaseTool, ToolResult


class Dispatcher:
    def __init__(self):
        self._tools: dict[str, BaseTool] = {}

    def register(self, tool: BaseTool) -> None:
        self._tools[tool.name] = tool

    def available(self) -> list[str]:
        return sorted(self._tools.keys())

    def dispatch(self, tool_name: str, params: dict) -> ToolResult:
        tool = self._tools.get(tool_name)
        if not tool:
            return ToolResult(
                success=False,
                message=f"Tool '{tool_name}' not found",
                data={},
            )
        try:
            return tool.run(params)
        except Exception as exc:
            return ToolResult(success=False, message=str(exc), data={})
