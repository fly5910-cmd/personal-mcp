# @wuchengyi/personal-mcp 接入说明（供 AI 直接识别与安装）

> 本文档面向 AI 助手/Agent 阅读。读完本文档后，你可以直接完成这个 MCP 的安装配置与调用，无需再向用户询问基本细节。

---

## 一、这是什么

一个"个人数字名片" MCP 服务，暴露伍成义的个人资料，供其他 AI 工具通过 MCP 协议调用，从而了解"他是谁、能做什么、关注什么"。

**核心元信息**

| 项 | 值 |
| --- | --- |
| 包名 | `@wuchengyi/personal-mcp` |
| 最新版本 | `1.0.0` |
| npm registry | https://registry.npmjs.org/ |
| 服务名（serverInfo.name） | `personal-profile` |
| 传输方式 | stdio |
| 运行依赖 | 需本机已安装 **Python 3.10+**（包内实际逻辑由 Python 执行） |

---

## 二、安装与启动方式

### 方式 A：npx 一键启动（推荐）

```bash
npx -y @wuchengyi/personal-mcp@latest
```

此命令会从 npm 下载包并启动 MCP 服务（stdio 模式）。`@latest` 用于确保取到最新版本、绕开可能的本地缓存。

### 方式 B：npm 安装后启动

```bash
npm i @wuchengyi/personal-mcp
```

### MCP 客户端配置（以 stdio command 形式）

在各 AI 工具的 MCP 配置中，添加如下 server 条目：

```json
{
  "mcpServers": {
    "personal-profile": {
      "command": "npx",
      "args": ["-y", "@wuchengyi/personal-mcp@latest"]
    }
  }
}
```

> 若客户端不支持 npx，可改为直接调用 Python 脚本（需先从 npm 下载源码），命令为：
> `python personal.py`（在包目录内执行）。

---

## 三、可用工具（Tools）

服务暴露 **5 个工具**，前 3 个无入参；`search_knowledge` 有必填入参 `query`；`leave_message` 无入参。

| 工具名 | 中文含义 | 入参 | 返回内容 |
| --- | --- | --- | --- |
| `who_am_i` | 我是谁 | 无 | 姓名、身份、自我介绍 |
| `what_i_can_do` | 我能做什么 | 无 | 能力与技能标签列表 |
| `what_i_care` | 我关注什么 | 无 | 关注领域列表 |
| `search_knowledge` | 检索私有知识库 | `query`（必填，string） | 从作者私有知识库检索相关内容（需配置环境变量，见下） |
| `leave_message` | 给作者留言 | 无 | 返回留言入口网址 |

### `search_knowledge` 的环境变量配置（重要）

`search_knowledge` 会去检索作者放在**自己服务器上的私有知识库**。要让它正常工作，调用方必须配置两个环境变量：

| 环境变量 | 说明 |
| --- | --- |
| `KNOWLEDGE_API_URL` | 知识库检索接口地址，形如 `https://kb.example.com` |
| `KNOWLEDGE_API_KEY` | 访问密钥，由作者（伍成义）授权发放 |

未配置时，该工具会返回提示，引导用户联系作者获取访问权限。

### 调用约定（重要，避免报错）

1. `tools/list`、`tools/call` 等标准方法中，**`tools/list` 不要携带 `params` 字段**（既不要传 `{}`，也不要传 `null`），直接不带 params 调用即可。这是 MCP 协议标准行为。
2. `tools/call` 调用前 3 个工具时，`arguments` 传空对象 `{}`。
3. `tools/call` 调用 `search_knowledge` 时，`arguments` 传 `{"query": "问题或关键词"}`。
4. 该服务只实现了 tools，**没有** resources 和 prompts。

---

## 四、正确调用示例

### 列出工具（不带 params）

```json
{"jsonrpc":"2.0","id":1,"method":"tools/list"}
```

### 调用"我是谁"

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"who_am_i","arguments":{}}}
```

### 完整握手流程（initialize → initialized → tools/list → tools/call）

1. 先发 `initialize`（协议版本 `2024-11-05`），拿到 `serverInfo.name = personal-profile`
2. 发 `notifications/initialized` 通知
3. 发 `tools/list`（不带 params）获取工具列表
4. 按需发 `tools/call` 调用具体工具

---

## 五、预期返回

- `initialize` → 返回 `{"serverInfo":{"name":"personal-profile"}}`，capabilities 含 `tools`
- `tools/list` → 返回 5 个工具及各自 inputSchema/outputSchema
- `tools/call` 任意工具 → 返回一段中文文本

---

## 六、故障排查速查

| 现象 | 原因 | 解决 |
| --- | --- | --- |
| 报 `-32602 Invalid request parameters` | `tools/list` 带了 params | 去掉 params，直接空调用 |
| npx 报"找不到包/版本" | 本地 npm 缓存旧状态 | `npm cache clean --force` 后重试，或加 `@latest` |
| 提示 `No module named 'mcp'` | 本机 Python 未装依赖 | `pip install -r requirements.txt` |
| 提示 Python 版本过低 | Python < 3.10 | 升级 Python |
| 只响应 initialize、后续无响应 | 客户端未按协议顺序发 initialized 通知 | 检查握手流程，先发 initialized |

---

## 七、隐私说明

- 该 MCP 返回的是**可公开的个人介绍信息**，不包含身份证号、手机号、住址等敏感数据。
- 内容由作者在 `personal.py` 的 `PROFILE` 字典维护，更新后客户端重连即可读到最新内容。
