import pytest

from pythnn.server import call_tool, list_tools


@pytest.mark.asyncio
async def test_list_tools() -> None:
    tools = await list_tools()
    assert len(tools) == 1
    assert tools[0].name == "greet"


@pytest.mark.asyncio
async def test_greet_tool() -> None:
    result = await call_tool("greet", {"name": "Alice"})
    assert len(result) == 1
    assert result[0].text == "Hello, Alice!"


@pytest.mark.asyncio
async def test_greet_tool_default_name() -> None:
    result = await call_tool("greet", {})
    assert result[0].text == "Hello, World!"


@pytest.mark.asyncio
async def test_unknown_tool() -> None:
    with pytest.raises(ValueError, match="Unknown tool"):
        await call_tool("unknown", {})
