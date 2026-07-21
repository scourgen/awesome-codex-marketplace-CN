---
name: dependency-upgrade-cn
description: Use when upgrading packages, frameworks, runtimes, SDKs, or lockfiles.
---

# 依赖升级

## 何时使用

升级 npm、pip、Go、Rust、Java、系统包、SDK、框架或运行时时使用。

## 执行流程

1. 明确升级目标：安全补丁、功能需求、兼容平台还是维护成本。
2. 阅读官方 changelog 或迁移指南，尤其是 breaking changes。
3. 先记录当前测试和构建状态。
4. 只升级必要依赖，避免顺手大范围刷新 lockfile。
5. 修复编译、类型、测试和运行时兼容问题。
6. 检查安全公告、许可证和 transitive dependency 变化。
7. 运行完整验证，并说明是否需要部署配置调整。

## 风险检查

- lockfile 是否产生大量无关变更。
- peer dependency 是否匹配。
- 运行时版本是否满足生产环境。
- API 行为是否在 minor/major 版本中改变。

## 交付标准

交付升级前后版本、变更原因、验证命令和剩余兼容风险。
