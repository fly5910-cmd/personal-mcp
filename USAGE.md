# 伍成义 · 个人资料 MCP 使用说明

> 这是一个"数字名片"式的 MCP 服务。别人把它接入自己的 AI 工具后，就能通过调用工具来了解**伍成义是谁、能做什么、关注什么**。

---

## 一、这是什么

一个基于 Python + MCP 协议的服务，暴露 3 个工具（Tool）：

| 工具名 | 作用 | 返回内容 |
| --- | --- | --- |
| `who_am_i` | 我是谁 | 姓名、身份、自我介绍 |
| `what_i_can_do` | 我能做什么 | 能力与技能标签 |
| `what_i_care` | 我关注什么 | 关注领域（8 条） |

AI 客户端接入后，会自动"发现"这 3 个工具，并在需要了解这个人时调用它们。

---

## 二、前提条件

使用者机器上需要装 **Python 3.10 或更高版本**（这是 `mcp` 库的硬性要求）。

验证是否已装：

```bash
python --version
```

没装的话去 [python.org](https://www.python.org/downloads/) 下载安装，安装时勾选 **"Add Python to PATH"**。

> Node.js 仅在用 `npx` 方式启动时需要（见下文方式一）。

---

## 三、安装 / 接入方式

### 方式一：npx 一键运行（推荐，适用于大多数客户端）

如果这个包已发布到 npm（包名示例 `@wuchengyi/personal-mcp`），在任意支持 MCP 的 AI 工具里配置一条命令即可：

```bash
npx -y @wuchengyi/personal-mcp
```

**各客户端具体配置：**

**① Claude Desktop**（编辑 `claude_desktop_config.json`）：

```json
{
  "mcpServers": {
    "personal": {
      "command": "npx",
      "args": ["-y", "@wuchengyi/personal-mcp"]
    }
  }
}
```

**② Cursor / Windsurf 等**：在 MCP 设置里新建一个 server，类型选 `command`，填入：

- Command：`npx`
- Args：`-y @wuchengyi/personal-mcp`

**③ WorkBuddy**：在「连接器 / MCP」管理里添加自定义 MCP，填同样的 command 和 args。

### 方式二：直接运行 Python（不依赖 npm）

没发布 npm、或想直接跑本地脚本时：

```bash
# 1. 进入项目目录，安装依赖
cd personal-mcp
pip install -r requirements.txt

# 2. 在 AI 工具的 MCP 配置里，指向 Python 脚本
```

配置示例（Claude Desktop）：

```json
{
  "mcpServers": {
    "personal": {
      "command": "python",
      "args": ["C:\\路径\\到\\personal-mcp\\personal.py"]
    }
  }
}
```

> 注意：Windows 下路径用双反斜杠 `\\`；macOS/Linux 用 `/`。

---

## 四、接入后怎么用

接入成功后，客户端会列出这 3 个工具。**通常你不需要手动点**——直接对 AI 说类似的话，它就会自动调用：

- "这个人是谁？" → 触发 `who_am_i`
- "他擅长什么 / 能做什么？" → 触发 `what_i_can_do`
- "他最近关注什么？" → 触发 `what_i_care`

也可以让 AI 直接"调用工具 xxx"来主动查看。

---

## 五、常见问题

**Q：提示 `ModuleNotFoundError: No module named 'mcp'`？**
A：Python 依赖没装。运行 `pip install -r requirements.txt`，且确保用的是同一个 Python（可用 `python -m pip install -r requirements.txt` 保险）。

**Q：提示 Python 版本太低？**
A：`mcp` 库要求 Python ≥ 3.10，升级 Python 即可。

**Q：npx 报错说找不到包？**
A：说明这个包还没发布到 npm，或包名写错了。改用方式二（直接跑 Python）最稳。

**Q：信息会更新吗？**
A：会。内容是写在 `personal.py` 里的 `PROFILE` 字典，作者改完保存后，别人**下次重新连接 / 重启客户端**就能读到最新内容（无需重新发布 npm，除非改了启动脚本本身）。

---

## 六、隐私提醒

- 这个 MCP 会把 `PROFILE` 里的信息**原样返回**给调用方。
- 因此里面**不应包含敏感隐私**：身份证号、手机号、家庭住址、银行账号等一律不要写进去。
- 只放适合对外公开的个人介绍、能力、关注方向。
