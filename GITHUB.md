# 把 MCP 发布到 GitHub（走 git 分发）

你已经在本地 `personal-mcp/` 初始化了 git 仓库并完成首次提交（分支 `main`）。
现在只需把它推送到 GitHub，别人就能 `git clone` 安装，**不需要 npm**。

## 一、创建 GitHub 远程仓库

1. 打开 https://github.com/new
2. Repository name 填 `personal-mcp`
3. 选择 **Private**（私有仓库）或 Public（公开仓库）
   - 你之前定的是"只给有 Key 的人"，建议选 **Private**（私有仓库），更安全
4. **不要**勾选 "Add a README" / ".gitignore" / "license"（本地已经有了，避免冲突）
5. 点 Create repository

## 二、推送本地代码到 GitHub

在本地 `personal-mcp` 目录执行（把 `wuchengyi` 换成你的 GitHub 用户名）：

```bash
git remote add origin https://github.com/wuchengyi/personal-mcp.git
git push -u origin main
```

首次推送会要求你登录 GitHub（用账号密码，或 Personal Access Token）。

## 三、别人怎么安装（发给授权的人）

```bash
git clone https://github.com/wuchengyi/personal-mcp.git
cd personal-mcp
pip install -r requirements.txt
```

然后在 AI 工具的 MCP 配置里，`command` 填 `python`，`args` 填 `[你的 personal.py 绝对路径]`。

如果他用的是 `search_knowledge`，还需你另外发给他两个环境变量：
`KNOWLEDGE_API_URL` 和 `KNOWLEDGE_API_KEY`。

## 四、以后更新代码

```bash
# 改完代码后
git add -A
git commit -m "说明这次改了什么"
git push
```

别人更新：

```bash
git pull
```

---

## 关于是否要保留 npm 那套

- 你现在仓库里还有 `package.json` / `cli.js` / `USAGE.md`（原来为 npm 准备的）。
- 如果决定彻底走 git 分发、不再用 npm，这三个文件其实可以删掉或忽略，让仓库更干净。
- 想删的话告诉我，我帮你清理并重新提交。
