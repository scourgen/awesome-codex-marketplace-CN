# 贡献指南

## 新增 skill

1. 在 `plugins/awesome-codex-skills-cn/skills/` 下创建 kebab-case 目录。
2. 添加 `SKILL.md`，并包含 YAML frontmatter：

```markdown
---
name: example-cn
description: Use when ...
---
```

3. 正文用中文写清楚触发时机、执行步骤、验证方式和交付标准。
4. 运行：

```bash
python3 scripts/validate_marketplace.py
```

## 写作约定

- skill 名称保持英文 kebab-case，便于 Codex 稳定索引。
- `description` 用一句话说明触发时机，优先使用 `Use when ...` 开头。
- 正文面向实际执行，不写泛泛原则。
- 每个 skill 都要说明何时使用、如何执行、如何验证。
