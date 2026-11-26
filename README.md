# 开源 MCP 示例：date-tool-mcp

一个最小可运行的 MCP（Model Context Protocol）服务示例，基于官方 Python SDK 的 `FastMCP` 实现，通过 `stdio` 传输向大模型/客户端暴露「获取当前日期」工具。适合作为学习 MCP 协议、验证客户端接入流程的入门模板。

## 项目结构

```
开源MCP/
├── mcp_server_stdio.py   # MCP 服务端（FastMCP，stdio 传输）
├── chatmcp.yaml          # ChatMCP 平台的 MCP 描述文件
├── requirements.txt      # Python 依赖
└── README.md
```

## 提供的工具

| 工具名 | 参数 | 返回值 | 说明 |
| --- | --- | --- | --- |
| `get_today` | 无 | `str`，格式 `YYYY-MM-DD` | 返回当前年月日 |

服务端核心代码（`mcp_server_stdio.py`）：

```python
from datetime import datetime
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("data-tool-mcp")

@mcp.tool()
def get_today() -> str:
    """返回当前年月日"""
    return datetime.now().strftime("%Y-%m-%d")

if __name__ == "__main__":
    mcp.run()
```

## 环境要求

- Python 3.10+
- 依赖：`mcp>=1.28.1`

```bash
pip install -r requirements.txt
```

## 运行方式

### 1. 直接启动（stdio）

```bash
python mcp_server_stdio.py
```

stdio 传输模式下服务端通过标准输入/输出与客户端通信，启动后终端无交互界面属正常现象，需由客户端拉起或连接。

### 2. 接入客户端

**通用 MCP 配置（JSON）**

```json
{
  "mcpServers": {
    "date-tool-mcp": {
      "command": "python",
      "args": ["<仓库路径>/mcp_server_stdio.py"]
    }
  }
}
```

> 将 `<仓库路径>` 替换为你克隆后该文件所在的目录（如 `D:/code/date-tool-mcp`）。stdio 模式下客户端会在自身工作目录启动进程，建议填绝对路径，避免因工作目录不同找不到文件。

> 注意：`chatmcp.yaml` 中的 `args` 写的是 `server.py`，与本项目实际文件名 `mcp_server_stdio.py` 不一致，接入时请改为实际路径。

**LangChain 客户端（langchain-mcp-adapters）**

```python
import os
from langchain_mcp_adapters.client import MultiServerMCPClient

server_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcp_server_stdio.py")

client = MultiServerMCPClient(
    {
        "date-tool-mcp": {
            "transport": "stdio",
            "command": "python",
            "args": [server_path],
        }
    }
)

tools = await client.get_tools()   # 自动转为 LangChain Tool
```

> 用 `__file__` 拼接路径，克隆到任何目录都能直接运行，无需修改路径。

## 传输方式说明

本项目使用 `stdio` 传输，适合本地进程级调用。若需网络访问，可将 `FastMCP` 改为 SSE / Streamable HTTP 方式运行，并在客户端配置中把 `transport` 改为 `sse` 或 `streamable_http` 并填写 `url`。

## 许可证

MIT
