# MCP Working Demo (Guaranteed Baseline)

This is a minimal, verified MCP 1.25.0 demo using:
- Custom Weather MCP server
- Official Playwright MCP server

## Prerequisites
- Python 3.10+
- Node.js (LTS)

## One-time setup
Run:
npx playwright install

## Install deps
cd weather_server && pip install -r requirements.txt
cd ../client && pip install -r requirements.txt

## Run
python mcp_client.py

## Expected Output
Weather: The weather in Bangalore is sunny and 30°C.
Page title: Example Domain

   playwright_server = StdioServerParameters(
        command="npx",
        args=["@modelcontextprotocol/server-playwright"],
        env={"PLAYWRIGHT_BROWSERS_PATH": "0"}
    )

    async with stdio_client(playwright_server) as (pr, pw):
        async with ClientSession(pr, pw) as browser_session:
            await browser_session.initialize()

            await browser_session.call_tool("browser.new")
            await browser_session.call_tool(
                "browser.goto", {"url": "https://aikadoctor.com"}
            )

            title = await browser_session.call_tool("browser.title")
            print("Page title:", title)
