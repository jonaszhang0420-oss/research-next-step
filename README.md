# 科研下一步

导师给了一个题目，今天该先读哪篇？周五要开第一次组会，手里的两张图能讲什么？**「科研下一步」陪刚进课题组的同学把眼前的一件事做起来。**

贴出导师的原话，它会帮你拆解问题、找第一批值得读的文献，告诉你先读哪一处。已经有笔记、数据或草稿，也可以直接拿来，一起安排第一次试做、准备汇报，或写出论文里有证据支撑的一段。

## 选你常用的 AI

- **Codex、Claude、Claude Code、Gemini、Kimi 和支持 Skills 的 ChatGPT 工作区** 可以安装对应的技能包。[查看安装方法](platforms/README.md)
- **ChatGPT、Gemini、DeepSeek、Kimi、豆包、千问、腾讯元宝、Microsoft Copilot、Perplexity，以及 Claude 普通聊天** 都有独立的中文指令文件。复制对应版本就能直接带练，也可以让它帮你生成提示词。[按平台选择版本](platforms/README.md)

## 不安装，现在就能试

**不用自己写一长串提示词。** [复制免安装启动词](references/prompt-builder.md)，发到常用 AI 的新对话里。从“准备组会”或“我不知道下一步”选起，回答几个小问题，就能拿到一段可以直接用的提示词。

拿到第一篇论文却读不懂，可以选“找资料或读文献 → 根据论文找科学博客”。把生成的提示词和论文一起发给能联网的 AI，按推荐顺序读几篇通俗解读，了解这个方向在研究什么、进展如何、还有哪些问题没解决。

比如你选“准备组会 → 决定这次讲什么”，再补一句“周五讲 5 分钟，我只读了三篇论文”，就可以生成这样一段话：

> 我周五要做第一次组会汇报，只有 5 分钟。我会贴上三篇论文的阅读笔记。请帮我挑一个最值得和老师讨论的问题，围绕它排出汇报顺序，再挑一页示范我上台怎么开口。

你也可以回“改成三分钟”继续调整，或者回“按这个做”开始准备。没联网的 AI 可以帮你设计检索式。要核实实时文献或导出 PPT 文件，需使用支持相应功能的 AI 工具。

## 在 Codex 里使用完整 Skill

1. [下载最新安装包](https://github.com/jonaszhang0420-oss/research-next-step/releases/latest/download/research-next-step.zip) 并解压。
2. 把里面的 `research-next-step` 文件夹放进个人 Codex 技能目录。Windows 默认是 `%USERPROFILE%\.codex\skills\`，macOS 和 Linux 默认是 `~/.codex/skills/`。如果设置过 `CODEX_HOME`，使用该目录下的 `skills`。确认 `research-next-step/SKILL.md` 恰好在技能文件夹内。
3. 打开新的 Codex 对话，输入下面任意一句。

| 你想做什么 | 可以直接发的话 |
|---|---|
| 逐步生成提示词 | `$research-next-step 帮我生成科研提示词。` |
| 生成给其他 AI 用的版本 | `$research-next-step 帮我生成通用版提示词。我想比较两篇论文用的方法。` |
| 直接开始科研指导 | `$research-next-step 我刚进组，导师让我研究城市热岛。带我找第一批值得读的资料，告诉我今天先读哪一篇。` |

在明确的课题目录里使用完整 Skill，可以把已经做完的事和下次起点记进 `科研进度.md`，下周接着做。内置的可选 Crossref 题录查询脚本使用 Python 3 标准库，无需 API 密钥。文献核验、组会和论文指导所参考的开源项目及许可见[第三方来源](THIRD-PARTY-NOTICES.md)。
