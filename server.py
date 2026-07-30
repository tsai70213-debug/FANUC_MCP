import os

from mcp.server.fastmcp import FastMCP

from resources import register_resources
from tools import register_tools

mcp = FastMCP(
    "FANUC 0i-F Plus Parameters",
    instructions=(
        "查詢 FANUC Series 0i-F Plus 指定參數。"
        "19539 為 unresolved，不得推測或補寫定義。"
    ),
    host="127.0.0.1",
    port=int(os.environ.get("PORT", "8000")),
    stateless_http=True,
    json_response=True,
)

register_tools(mcp)
register_resources(mcp)


def main() -> None:
    mcp.run(transport="streamable-http")


if __name__ == "__main__":
    main()