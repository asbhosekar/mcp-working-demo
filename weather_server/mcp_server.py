from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather MCP Server")

@mcp.tool()
def get_weather(city: str) -> str:
    return f"The weather in {city} is sunny and 30°C."

if __name__ == "__main__":
    mcp.run()


