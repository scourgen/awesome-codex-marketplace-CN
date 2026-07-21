# Awesome Codex Marketplace 中文版

这是一个可以添加到 Codex App 的本地 marketplace。当前 marketplace 提供两个中文 skill 插件：

- `awesome-codex-skills-cn`：本仓库维护的实用工程工作流合集，覆盖调试、实现、测试、评审、验证、前端、API、数据库、安全、交接等常见场景。
- `mattpocock-skills-zh-cn`：Matt Pocock 工程工作流中文合集，包含深模块设计、需求拆票、代码审查、访谈式澄清、TDD、教学、写作等 39 个 skills。

## 快速安装

在本仓库根目录运行：

```bash
codex plugin marketplace add "$(pwd)"
codex plugin add awesome-codex-skills-cn@awesome-codex-marketplace-cn
codex plugin add mattpocock-skills-zh-cn@awesome-codex-marketplace-cn
```

安装后新建一个 Codex 任务，让 App 重新加载插件提供的 skills。只想安装其中一个插件也可以，只运行对应的 `codex plugin add ...` 命令。

## 在 Codex App 中添加

也可以在 Codex App 的插件或 marketplace 管理界面里添加本仓库路径：

```text
/Users/scourgen/Playground/awesome-codex-marketplace-CN
```

添加 marketplace 后安装 `awesome-codex-skills-cn` 和 `mattpocock-skills-zh-cn`。如果你从 GitHub 克隆了这个仓库，请填写你本机的仓库根目录，或者直接使用命令行的 `codex plugin marketplace add <repo-root>`。

## Marketplace 插件

| Plugin | 内容 |
| --- | --- |
| `awesome-codex-skills-cn` | 本仓库维护的轻量中文工程 skills，偏日常实现、调试、验证和交付。 |
| `mattpocock-skills-zh-cn` | 完整收录 Matt Pocock skills 中文版，偏深度设计、访谈、规格化、拆票、教学和工程协作。 |

## `awesome-codex-skills-cn` skills

| Skill | 用途 |
| --- | --- |
| `systematic-debugging-cn` | 遇到 bug、测试失败、构建失败或异常行为时，先定位根因再修复。 |
| `implementation-plan-cn` | 把需求拆成可执行实现计划，并按计划完成代码、验证和交付。 |
| `tdd-workflow-cn` | 用测试驱动开发处理行为明确、风险较高的改动。 |
| `code-review-cn` | 以代码审查视角找缺陷、回归风险和缺失测试。 |
| `verification-before-completion-cn` | 在声称完成前运行新鲜验证命令并核对输出。 |
| `frontend-polish-cn` | 打磨前端界面的一致性、响应式、可用性和视觉细节。 |
| `api-design-cn` | 设计清晰、可演进、可验证的 HTTP API。 |
| `database-migration-cn` | 规划并验证数据库 schema/data migration。 |
| `security-review-cn` | 对鉴权、输入、数据暴露、依赖和配置做安全审查。 |
| `performance-investigation-cn` | 用测量和假设验证定位性能瓶颈。 |
| `git-branch-finish-cn` | 收尾开发分支，整理 diff、验证、提交说明和 PR 信息。 |
| `repo-onboarding-cn` | 快速理解陌生代码库的结构、运行方式和关键边界。 |
| `docs-handoff-cn` | 产出适合接手者继续工作的中文交接文档。 |
| `release-notes-cn` | 从变更中整理面向用户或团队的发布说明。 |
| `frontend-testing-cn` | 用浏览器、截图、响应式视口和关键交互验证前端行为。 |
| `dependency-upgrade-cn` | 升级依赖、框架、运行时或 lockfile 时控制兼容性风险。 |

## `mattpocock-skills-zh-cn` skills

该插件当前包含：

```text
ask-matt
claude-handoff
code-review
codebase-design
design-an-interface
diagnosing-bugs
domain-modeling
edit-article
git-guardrails-claude-code
grill-me
grill-with-docs
grilling
handoff
implement
improve-codebase-architecture
loop-me
migrate-to-shoehorn
obsidian-vault
prototype
qa
request-refactor-plan
research
resolving-merge-conflicts
scaffold-exercises
setup-matt-pocock-skills
setup-pre-commit
setup-ts-deep-modules
tdd
teach
to-spec
to-tickets
triage
ubiquitous-language
wayfinder
wizard
writing-beats
writing-fragments
writing-great-skills
writing-shape
```

## 验证 marketplace

```bash
python3 scripts/validate_marketplace.py
python3 /Users/scourgen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugins/awesome-codex-skills-cn
python3 /Users/scourgen/.codex/skills/.system/plugin-creator/scripts/validate_plugin.py plugins/mattpocock-skills-zh-cn
```

`validate_marketplace.py` 会检查 marketplace 条目、插件 manifest、skill frontmatter 和目录引用是否一致。第二条命令使用 Codex 的插件 manifest 校验器。

## 目录结构

```text
.agents/plugins/marketplace.json
plugins/awesome-codex-skills-cn/.codex-plugin/plugin.json
plugins/awesome-codex-skills-cn/skills/*/SKILL.md
plugins/mattpocock-skills-zh-cn/.codex-plugin/plugin.json
plugins/mattpocock-skills-zh-cn/skills/*/SKILL.md
scripts/validate_marketplace.py
```

## 更新流程

修改 skill 或插件 manifest 后，建议按顺序执行：

```bash
python3 scripts/validate_marketplace.py
python3 /Users/scourgen/.codex/skills/.system/plugin-creator/scripts/update_plugin_cachebuster.py plugins/awesome-codex-skills-cn
python3 /Users/scourgen/.codex/skills/.system/plugin-creator/scripts/update_plugin_cachebuster.py plugins/mattpocock-skills-zh-cn
codex plugin add awesome-codex-skills-cn@awesome-codex-marketplace-cn
codex plugin add mattpocock-skills-zh-cn@awesome-codex-marketplace-cn
```

重新安装后新建 Codex 任务验证新 skill 是否生效。
