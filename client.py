import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    server_params = StdioServerParameters(
        command="python",
        args=["server.py"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Get available tools
            tools = await session.list_tools()

            print("Available Tools:")

            for tool in tools.tools:
                print(tool.name)

            # Addition
            add_result = await session.call_tool(
                "add",
                arguments={"a": 100, "b": 200}
            )

            print("\nAddition:", add_result.content[0].text)

            # Multiplication
            multiply_result = await session.call_tool(
                "multiply",
                arguments={"a": 10, "b": 5}
            )

            print("Multiplication:", multiply_result.content[0].text)

            # Subtraction
            subtract_result = await session.call_tool(
                "subtract",
                arguments={"a": 100, "b": 40}
            )

            print("Subtraction:", subtract_result.content[0].text)


asyncio.run(main())