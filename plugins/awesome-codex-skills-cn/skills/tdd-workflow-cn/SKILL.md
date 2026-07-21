---
name: tdd-workflow-cn
description: Use when implementing behavior with clear expected outputs, fixing regressions, or changing shared logic where tests can protect the contract.
---

# 测试驱动开发

## 何时使用

适用于业务规则、解析器、状态机、权限逻辑、数据转换、API 行为、回归修复等可以明确断言的改动。

## 红绿重构

1. 先写最小失败测试，测试名称描述用户可见行为或契约。
2. 运行测试，确认它因为预期原因失败。
3. 写最小实现让测试通过。
4. 运行相关测试，确认新测试和旧测试都通过。
5. 在测试保护下重构，保持行为不变。

## 测试要求

- 测试应该覆盖边界条件、错误输入和核心成功路径。
- 不为了测试暴露无意义的生产接口。
- 不把 mock 写到掩盖真实集成风险的程度。
- 修 bug 时，测试必须能在修复前失败、修复后通过。

## 交付标准

说明新增或修改了哪些测试，原始失败是什么，最终验证命令是什么。无法写自动化测试时，给出原因并提供可复现的手动验证步骤。
