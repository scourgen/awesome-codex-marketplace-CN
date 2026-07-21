---
name: verification-before-completion-cn
description: Use before claiming work is done, fixed, passing, ready to commit, or ready to ship.
---

# 完成前验证

## 核心规则

没有新鲜验证证据，不声称完成。验证必须来自当前轮次运行的命令或明确的手动检查结果。

## 执行流程

1. 确认要证明的声明：测试通过、构建成功、bug 修复、UI 正常、文档完整。
2. 找到能证明该声明的最小但充分的命令或检查。
3. 运行完整命令，读取退出码和关键输出。
4. 如果失败，报告实际失败并继续定位，不说“应该没问题”。
5. 如果通过，在最终回复里写清命令和结果。

## 常见验证

- 代码：`npm test`、`pytest`、`go test ./...`、`cargo test`。
- 类型与构建：`npm run typecheck`、`npm run build`。
- 格式与静态检查：`npm run lint`、`ruff check`。
- UI：浏览器截图、响应式视口、关键交互。
- 文档或配置：专用校验脚本、JSON/YAML 解析、安装命令试跑。

## 交付标准

最终回复必须包含“验证：命令 -> 结果”。如果无法运行，说明原因和剩余风险。
