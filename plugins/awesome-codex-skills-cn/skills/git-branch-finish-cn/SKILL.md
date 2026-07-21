---
name: git-branch-finish-cn
description: Use when preparing a development branch for commit, pull request, handoff, or merge.
---

# 开发分支收尾

## 何时使用

当一组改动准备提交、开 PR、交接或合并时使用。

## 执行流程

1. 查看 `git status --short --branch`，确认当前分支和未跟踪文件。
2. 查看 `git diff`，把改动分成相关和无关两类。
3. 不回滚用户已有改动；如有冲突，说明边界。
4. 运行能证明改动的验证命令。
5. 整理提交说明：问题、方案、验证。
6. 写 PR 描述：背景、改动、测试、风险、截图或迁移说明。

## 检查点

- 是否包含调试日志、临时文件、凭据或大文件。
- 是否更新了测试和文档。
- 是否有数据库、配置、环境变量或部署顺序要求。
- 是否需要截图或手动验证说明。

## 交付标准

最终说明当前分支状态、关键 diff、验证结果和建议提交/PR 信息。
