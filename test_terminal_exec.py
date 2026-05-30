from jarvis.tools.terminal_exec import TerminalExecTool


def test_terminal_exec_blocks_dangerous_command():
    tool = TerminalExecTool()
    result = tool.run({"command": "rm -rf /"})
    assert not result.success
    assert result.requires_confirmation
