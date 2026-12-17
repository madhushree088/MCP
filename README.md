# Simple Calculator MCP Server

A beginner-friendly **Model Context Protocol (MCP)** project built using Python. This project demonstrates how to create an MCP server and expose calculator operations as tools that AI applications like Claude Desktop can call.

## Project Overview

The Simple Calculator MCP Server allows AI applications to perform mathematical operations through MCP tools.

Instead of calculating directly, an AI assistant can invoke the available tools on the MCP server to get results.

## Features

- Addition of two numbers
- Subtraction of two numbers
- Multiplication of two numbers
- MCP server implementation using FastMCP
- MCP client implementation using ClientSession
- Tool discovery and execution through MCP

## Technologies Used

- Python
- Model Context Protocol (MCP)
- FastMCP
- AsyncIO
- Claude Desktop

## Project Structure

```text
MCP/
│
├── server.py
├── client.py
└── README.md
```

## Available MCP Tools

| Tool | Description |
|---|---|
| `add(a, b)` | Adds two numbers |
| `subtract(a, b)` | Subtracts two numbers |
| `multiply(a, b)` | Multiplies two numbers |

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/madhushree088/MCP.git
```

**2. Navigate to the project folder**

```bash
cd MCP
```

**3. Install the MCP SDK**

```bash
pip install "mcp[cli]<2"
```

## Running the MCP Client

Run the client to connect with the MCP server and test the available tools.

```bash
python client.py
```

The client initializes the MCP connection, discovers available tools, and executes calculator operations.

## Running with Claude Desktop

Add the following configuration to your Claude Desktop configuration file. Update the paths according to your system.

```json
{
  "mcpServers": {
    "SimpleCalculator": {
      "command": "C:\\Program Files\\Python312\\python.exe",
      "args": [
        "E:\\GenAI_Traning\\MCP\\server.py"
      ]
    }
  }
}
```

Restart Claude Desktop after saving the configuration.

## Example Output

```text
Available Tools:
add
multiply
subtract

Addition: 300
Multiplication: 50
Subtraction: 60
```

## Learning Outcomes

- Understanding Model Context Protocol (MCP)
- Building an MCP server using FastMCP
- Creating and registering custom tools
- Connecting an MCP client with an MCP server
- Discovering and invoking tools using ClientSession
- Integrating an MCP server with Claude Desktop

## Future Improvements

- Add division and percentage operations.
- Support decimal numbers.
- Add error handling for invalid operations.
- Extend the server with more mathematical tools.

---

**Author:** Madhu Shree M

**GitHub:** https://github.com/madhushree088
