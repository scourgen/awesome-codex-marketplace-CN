---
name: performance-investigation-cn
description: Use when investigating slow requests, expensive builds, UI jank, memory growth, high CPU, or scalability problems.
---

# 性能排查

## 核心规则

先测量，再优化。不要根据直觉改热点。

## 执行流程

1. 定义性能目标：延迟、吞吐、内存、CPU、包体积、构建时间或交互响应。
2. 建立可重复基准，记录机器、数据规模、命令、输入和当前数值。
3. 用 profiling 或分段计时找到主要耗时区域。
4. 写出单一假设，例如 N+1 查询、重复渲染、缓存失效、同步 I/O。
5. 做最小改动验证假设，比较优化前后数据。
6. 防止回归：增加性能测试、日志指标或文档化阈值。

## 常见方向

- 后端：查询计划、索引、批处理、缓存、连接池、序列化。
- 前端：bundle、渲染次数、虚拟列表、图片、动画、网络瀑布。
- 构建：增量缓存、依赖图、并行度、无效 watch。

## 交付标准

报告基准数据、瓶颈证据、改动、优化后数据和剩余瓶颈。
