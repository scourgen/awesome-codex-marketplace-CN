---
name: frontend-testing-cn
description: Use when verifying frontend behavior with browser automation, screenshots, responsive checks, or user interaction flows.
---

# 前端验证

## 何时使用

实现 UI 后、修复交互问题后、调整响应式布局后、或用户报告视觉异常时使用。

## 执行流程

1. 启动本地 dev server，记录 URL 和端口。
2. 用浏览器访问真实页面，不只依赖组件编译。
3. 检查桌面和移动视口，确认文字不溢出、控件不重叠、主内容在首屏可见。
4. 点击关键交互：导航、表单、菜单、modal、提交、错误路径。
5. 截图或读取 DOM 状态，确认视觉和行为都符合目标。
6. 查看控制台错误和网络失败。

## 检查点

- 空状态、加载、错误、禁用状态是否可见。
- 表单错误是否可理解。
- 交互后布局是否跳动。
- 键盘焦点和可访问名称是否合理。

## 交付标准

最终说明访问的 URL、视口、验证过的交互和发现的问题。
