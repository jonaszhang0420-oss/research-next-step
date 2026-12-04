# 按平台使用「科研下一步」

想马上开始，选下表中自己常用的 AI，下载对应的 TXT，用文本编辑器打开，全选复制到新对话，再发一句你的课题或眼下遇到的问题。打算在同一平台长期用，可以直接安装下方对应的 Skill，或把 TXT 保存到项目指令中。所有文件也放在同一个[多平台合集](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step-all.zip)里。

## 普通对话与可保存的指令

| 平台 | 适合怎样开始 | 对应文件 |
|---|---|---|
| [ChatGPT](https://chatgpt.com/) | 在新对话粘贴全文。按课题建了 Project 的同学，可将全文放入项目设置的 Instructions，同一课题继续使用。[项目说明](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | [chatgpt.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/chatgpt.txt) |
| [Claude](https://claude.ai/) | 贴入新对话，再附论文或草稿，让它从你最想弄懂的一段开始。 | [claude.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/claude.txt) |
| [Gemini](https://gemini.google.com/) | 在普通聊天粘贴全文。有 Gems 入口时，也可新建 Gem，将全文粘贴到 Instructions 后保存。[Gems 说明](https://support.google.com/gemini/answer/15146780) | [gemini.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/gemini.txt) |
| [DeepSeek](https://chat.deepseek.com/) | 贴上题目，用当前会话的搜索入口找首批资料。带读时可以直接给论文附件。[官方功能说明](https://api-docs.deepseek.com/zh-cn/guides/build_a_chatbot/) | [deepseek.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/deepseek.txt) |
| [Kimi](https://www.kimi.com/) | 上传两篇材料后，让它用同一个问题做比较，并标清每个结论来自哪个文件。[入门指南](https://www.kimi.com/help/new-user-guide/overview) | [kimi.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/kimi.txt) |
| [豆包](https://www.doubao.com/chat/) | 把一页汇报内容贴进来，请它示范开场，再作为组员追问一个问题。 | [doubao.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/doubao.txt) |
| [千问](https://www.qianwen.com/) | 先定每页讲什么。需要制作文件时，可把逐页提纲带到平台的「PPT 创作」入口。 | [qianwen.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/qianwen.txt) |
| [腾讯元宝](https://yuanbao.tencent.com/c) | 将 PDF、PPT 或表格和问题一起给它，点名要读的页、图或数据列。 | [yuanbao.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/yuanbao.txt) |
| [Microsoft Copilot](https://copilot.microsoft.com/) | 在 Copilot Chat 里准备逐页提纲和口播，再带到 PowerPoint 排练。 | [copilot.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/copilot.txt) |
| [Perplexity](https://www.perplexity.ai/) | 从文献问题开始，要求每个关键判断对应到原始研究，再打开引用核对。[搜索与引用说明](https://www.perplexity.ai/help-center/en/articles/10352155-what-is-perplexity) | [perplexity.txt](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/perplexity.txt) |

比如，直接说“我只有三篇阅读笔记，下周组会讲五分钟，带我选一个值得讨论的问题”，就会开始带练。说“帮我生成一个组会提示词”，则会进入逐步选择流程。更换对话时，可以请它给一句进度摘要，把摘要和要继续看的材料带过去。

## 安装原生 Skill

| 使用环境 | 安装与调用 |
|---|---|
| Codex | 解压 [Codex 包](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step.zip)，将内层 `research-next-step` 文件夹放入个人技能目录。新开对话，输入 `$research-next-step` 并描述任务。[Codex 使用说明](https://github.com/jonaszhang0420-oss/research-next-step#在-codex-里使用完整-skill) |
| Claude 网页版 | 在支持自定义技能的账号中，进入 Customize → Skills → + → Create skill → Upload a skill，上传 [Claude ZIP](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step-claude.zip) 并启用。回到对话说“请用科研下一步帮我准备组会”。[官方说明](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Claude Code | 解压同一份 [Claude ZIP](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step-claude.zip)，确认文件位于 `~/.claude/skills/research-next-step/SKILL.md`。输入 `/research-next-step` 再接上任务。[官方说明](https://code.claude.com/docs/en/skills) |
| ChatGPT 工作区 | 有 Skills 上传权限时，在 Plugins → Skills → Add 中从电脑上传 [ChatGPT 技能包](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step-chatgpt.zip)。如果界面只有项目指令，使用表中的 chatgpt.txt 即可。[官方说明](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Gemini | 网页版已显示 Skills 时，在 Customize → Skills → Create → Upload 中导入 [Gemini 技能包](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step-gemini.zip)。这个包使用文本指令，查资料走当前会话支持的搜索。仍显示 Gems 的账号可用上表中的 gemini.txt。[上传说明](https://support.google.com/gemini/answer/17094296) · [Gems 迁移说明](https://support.google.com/gemini/answer/18560919) |
| Kimi 网页与 Kimi Work | 网页端将[本仓库网址](https://github.com/jonaszhang0420-oss/research-next-step)发给 Kimi，请它安装「科研下一步」。Kimi Work 桌面端可以直接导入 [Kimi 技能包](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step-kimi.zip)。安装后输入 `/` 选择技能，再描述任务。[官方说明](https://www.kimi.com/features/skills) |

Codex 和 Claude 完整包附带四份专题指南及可选的 Crossref 题录脚本。ChatGPT、Gemini 和 Kimi 的独立导入包把科研带练和提示词生成写在 `SKILL.md` 里，可以单独使用。核实最新论文、读取附件、导出可编辑 PPT 的能力以当前账号和对话中的工具为准。
