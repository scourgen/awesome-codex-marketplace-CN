---
name: repo-onboarding-cn
description: Use when entering an unfamiliar repository and needing to understand structure, commands, conventions, and safe change points.
---

# 陌生仓库上手

## 目标

快速建立足够准确的项目地图，避免在不了解边界时乱改。

## 执行流程

1. 列文件：优先用 `rg --files`，识别语言、框架、包管理器和入口。
2. 读 README、AGENTS、CONTRIBUTING、package 配置、测试配置和 CI。
3. 找主路径：应用入口、路由、核心模块、数据层、测试目录。
4. 找本地命令：安装、开发服务、测试、构建、格式化。
5. 找现有模式：相似功能、错误处理、状态管理、命名约定。
6. 用最小命令验证环境，记录失败原因。

## 输出模板

```text
项目类型：
关键目录：
运行命令：
测试命令：
开发约定：
风险/未知：
下一步：
```

## 交付标准

不要把猜测当事实。无法运行的命令要记录错误输出和下一步排查方向。
