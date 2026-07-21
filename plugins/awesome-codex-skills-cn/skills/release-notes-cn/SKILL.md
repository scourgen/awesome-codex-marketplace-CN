---
name: release-notes-cn
description: Use when turning commits, diffs, tickets, or merged work into user-facing or team-facing release notes.
---

# 发布说明

## 何时使用

发布版本、整理迭代成果、准备 changelog、写 PR 合并摘要或给非代码读者解释变更时使用。

## 执行流程

1. 收集来源：diff、提交、PR、issue、测试结果和迁移说明。
2. 按用户影响分类：新增、改进、修复、破坏性变更、迁移、内部维护。
3. 把实现细节翻译成行为变化，说明谁会受到影响。
4. 对风险变更写清升级步骤、回滚方式或注意事项。
5. 保留必要的技术引用，但避免堆砌文件列表。

## 模板

```markdown
## 新增
## 改进
## 修复
## 破坏性变更
## 迁移说明
## 验证
```

## 交付标准

读者应能知道升级后有什么变化、是否需要行动、如何验证关键路径。
