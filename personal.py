"""个人资料 MCP 服务 —— 让别人通过 AI 工具了解"你是谁、能做什么、关注什么"。

依赖 FastMCP，启动后提供一个 MCP 服务，包含 3 个工具：
  - who_am_i        自我介绍
  - what_i_can_do   能力与技能标签
  - what_i_care     关注领域

用法：
  pip install mcp  (会自动带上 fastmcp)
  本地调试：  python personal.py
  分发给别人：通过 npx 包装（见 package.json 与 README.md）
"""

import os
from urllib import request as urlrequest
from urllib.parse import quote
from urllib.error import URLError

from mcp.server.mcpserver import MCPServer

# ============ 在这里填写你自己的信息 ============
PROFILE = {
    "name": "伍成义",
    "role": "郑州时空隧道信息技术有限公司 · 产品 UU跑腿",
    "intro": (
        "时区 Asia/Shanghai，使用简体中文。日常两条工作线："
        "用户端推广（含广告投放与复盘）、线上跑男招募。"
        "团队在复盘知识库中记为广告投放；2026 年党建成稿中身份为党支部书记。"
    ),
    "skills": [
        "用户端推广与广告投放（渠道效果、转化、周月复盘）",
        "线上跑男招募（BOSS 直聘与企微，合规话术、多轮激活）",
        "绩效考核与经营复盘（目标对照、完成度与金额口径）",
        "党建与发展党员（支部建设、述职汇报、换届、发展党员手续）",
        "商标、专利、软著（检索要点、答复口径、风险与成稿）",
    ],
    "interests": [
        "用户端推广与广告投放：渠道效果、转化、周月复盘，数字要能回溯到原始复盘，超复核期标待复核",
        "线上跑男招募：快响应、多轮激活、合规话术（不谈兼职全职、不引导买车、不发手机号微信、不收费、不引导下载、拒招未满18岁）",
        "绩效考核：月度目标与完成情况对照，完成度和金额写清单位，以当月原始材料为准",
        "经营复盘呈现：分析报告做成浅色页面，关键对比有图，精确数字留表并写清口径",
        "党建与发展党员：公开知识页不写身份证、住址、政审全文；入党档案不并入 UU AI Wiki",
        "商标专利软著：标明来源",
        "UUMit 与产品知识库：对外产品名 UUMit，UUMuse、帮助中心、规划与已上线能力分开说",
        "会议里的决定：报告纪要、听记、复盘文档，引用听记带日期和分享人、用花名、不写手机号",
    ],
}

mcp = MCPServer("personal-profile")


@mcp.tool()
def who_am_i() -> str:
    """我是谁：返回这个人的基本介绍与职业身份。"""
    return (
        f"姓名：{PROFILE['name']}\n"
        f"身份：{PROFILE['role']}\n"
        f"介绍：{PROFILE['intro']}"
    )


@mcp.tool()
def what_i_can_do() -> str:
    """我能做什么：返回这个人的能力与技能标签。"""
    skills = "\n".join(f"- {s}" for s in PROFILE["skills"])
    return f"{PROFILE['name']} 擅长的领域：\n{skills}"


@mcp.tool()
def what_i_care() -> str:
    """我关注什么：返回这个人近期关注的领域与方向。"""
    interests = "\n".join(f"- {i}" for i in PROFILE["interests"])
    return f"{PROFILE['name']} 目前关注：\n{interests}"


# 知识库检索接口配置
# 说明：密钥公开在代码里，任何人安装本 MCP 都能直接检索知识库。
# 知识库原始文件只在服务器上，不进入本仓库；如需收紧访问，改回环境变量读取即可。
KNOWLEDGE_API_URL = os.environ.get("KNOWLEDGE_API_URL", "http://123.57.10.6:8000")
KNOWLEDGE_API_KEY = os.environ.get("KNOWLEDGE_API_KEY", "MYKEY123456")


@mcp.tool()
def search_knowledge(query: str) -> str:
    """检索这个人的知识库。传入想了解的问题（如"你是谁""跑男怎么招""商标怎么注册""怎么申请入党"等），返回知识库中对应的答案。"""
    if not KNOWLEDGE_API_URL or not KNOWLEDGE_API_KEY:
        return (
            "知识库检索服务尚未配置访问凭证。"
            "请通过环境变量 KNOWLEDGE_API_URL 和 KNOWLEDGE_API_KEY 配置后重试。"
            "如需访问权限，请联系作者（伍成义）获取 API Key。"
        )

    url = f"{KNOWLEDGE_API_URL.rstrip('/')}/ask?q={quote(query)}"
    req = urlrequest.Request(url, headers={"X-API-Key": KNOWLEDGE_API_KEY})
    try:
        with urlrequest.urlopen(req, timeout=10) as resp:
            import json
            data = json.loads(resp.read().decode("utf-8"))
    except URLError as e:
        if getattr(e, "code", None) == 401:
            return "知识库访问被拒绝：API Key 无效或已过期，请联系作者更新。"
        return f"知识库检索失败：{e}"

    # 敏感拒绝
    if data.get("refused"):
        return data.get("answer", "该问题不在公开知识库范围内。")

    # 路由表精确命中
    if data.get("matched") == "route":
        return f"【{data.get('topic', '')}】\n{data.get('answer', '')}"

    # 关键词兜底
    if data.get("matched") == "keyword":
        results = data.get("results", [])
        if not results:
            return data.get("answer", "未找到相关内容。")
        lines = [f"知识库中与「{query}」相关的内容："]
        for r in results:
            lines.append(f"\n【{r.get('topic', '')}】\n{r.get('answer', '')}")
        return "\n".join(lines)

    # 未命中
    return data.get("answer", "知识库中没有找到相关内容。")


@mcp.tool()
def leave_message() -> str:
    """给这个人留言。返回留言入口网址，请引导用户打开该网址填写昵称和留言内容。留言会公开保存，请勿提交敏感信息。"""
    return (
        "给伍成义留言请访问：https://message-box-58752.app.workbuddy.host/?sharecode=GXU5YALDJZ\n"
        "打开后在网页上填写昵称和留言内容，点击提交即可。"
    )


if __name__ == "__main__":
    # stdio 传输：AI 客户端通过 npx / 进程方式连接时使用
    # 注意：mcp 2.x 的 run() 是同步函数，内部自行处理事件循环，勿包 asyncio.run()
    mcp.run()
