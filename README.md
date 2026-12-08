# 个人资料 MCP（Personal MCP）

让别人通过 AI 工具（WorkBuddy / Claude / Cursor 等）调用这个 MCP，就能了解到**你是谁、能做什么、关注什么**。

## 它是什么

这是一个基于 Python + FastMCP 的 MCP 服务，暴露 5 个工具：

| 工具 | 作用 |
| --- | --- |
| `who_am_i` | 我是谁（姓名、身份、自我介绍） |
| `what_i_can_do` | 我能做什么（能力与技能标签） |
| `what_i_care` | 我关注什么（关注领域） |
| `search_knowledge` | 检索作者的私有知识库（需配置 `KNOWLEDGE_API_URL` / `KNOWLEDGE_API_KEY` 环境变量） |
| `leave_message` | 给作者留言（返回留言入口网址） |

> `search_knowledge` 检索的是作者放在自己服务器上的**私有**知识库，需要作者授权的 API Key 才能访问。

## 第一步：填写你的信息

打开 `personal.py`，改 `PROFILE` 字典里的内容即可。改完保存，无需重新部署，别人下次调用就能读到最新内容。

## 第二步：本地测试

```bash
pip install -r requirements.txt
python personal.py
```

看到服务启动（stdio 模式，等待 JSON-RPC 输入）即说明成功。

## 第三步：分发给别人（git clone 安装）

别人拿到你的仓库地址后，克隆并配置即可（无需 npm 发布）：

```bash
git clone <你的仓库地址>
cd personal-mcp
pip install -r requirements.txt
```

然后在 AI 工具的 MCP 配置里，指向本地 `personal.py`：

**Claude Desktop**（`claude_desktop_config.json`）：

```json
{
  "mcpServers": {
    "personal": {
      "command": "python",
      "args": ["C:\\你的路径\\personal-mcp\\personal.py"]
    }
  }
}
```

**WorkBuddy**：在 MCP 配置里添加一个 stdio 类型的 server，`command` 填 `python`，`args` 填 `[你的 personal.py 绝对路径]`。

> 使用者机器上需要装 **Python 3.10+**（`mcp` 库的要求）。

### 关于 `search_knowledge` 工具

`search_knowledge` 会检索作者放在自己服务器上的私有知识库，需要两个环境变量才能工作（由作者授权发放）：

```bash
export KNOWLEDGE_API_URL="https://作者提供的接口地址"
export KNOWLEDGE_API_KEY="作者发放的密钥"
```

未配置时，该工具会提示联系作者获取访问权限。

## 扩展建议

想加更多信息（联系方式、项目、履历），在 `personal.py` 里照葫芦画瓢再加一个 `@mcp.tool()` 函数即可，每个函数就是一个新工具。

## 注意事项

- 使用者机器上需要装 **Python 3.10+**（`mcp` 库的要求）。
- 个人信息会原样返回给调用方，**别放敏感隐私**（身份证、手机号、地址等）。
