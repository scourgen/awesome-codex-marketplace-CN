---
name: security-review-cn
description: Use when reviewing authentication, authorization, input handling, secrets, data exposure, dependency risk, or security-sensitive code.
---

# 安全审查

## 何时使用

登录、权限、支付、文件上传、Webhook、外部回调、管理后台、数据导出、密钥配置、依赖升级等都应使用。

## 审查流程

1. 明确资产：哪些数据、权限或操作需要保护。
2. 检查认证：身份来源是否可信，token/session 生命周期是否合理。
3. 检查授权：用户是否只能访问自己的资源，管理员路径是否隔离。
4. 检查输入：注入、路径穿越、反序列化、文件类型、大小限制。
5. 检查输出：敏感字段、错误信息、日志、缓存和导出文件是否泄露。
6. 检查配置：密钥、CORS、CSRF、TLS、cookie 属性和环境变量。
7. 检查依赖：高危 CVE、弃用包、供应链脚本。

## 交付标准

按严重程度列出问题，说明攻击路径、影响范围和最小修复。不要只给泛泛建议。
