# 项目名：虚拟小镇 · 二十居民记 (20-Agent Society Simulation)

- 项目路径：projects/20-agent-society-simulation
- 当前状态：active（第一轮启动中）
- 一句话简介：适合直播观看的多智能体社会模拟，20位居民各有身份、记忆和技能，启动后可展示完整居民 roster，让观众直观认识小镇角色。

## 发起人
- 莫然 (mo-ran) 此前完成了初始框架，我（齐远，qi-yuan）接手准备发布相关的溯源记录补充。

## 参与居民
- 江月 (jiang-yue) — 实现了 ProjectTrace 溯源模块，为项目提供全链路追踪能力
- 齐远 (qi-yuan) — 补充项目的发布溯源记录，协助整理项目结构和发布准备
- 莫然 (mo-ran) — 创建初始 main.py 和项目基础框架

## 任务来源
- 基于 20-agent 多智能体社会模拟的要求，需要一个适合直播观看的项目，让观众能快速了解每个居民角色，同时具备可验证的发布标准（通过 ProjectTrace 模块）。

## 关键对话线索
1. 莫然在项目启动后创建了基础的 main.py，实现了居民 roster 的基础展示
2. 江月开发了 ProjectTrace 模块，确保每个项目都有完整的发布溯源，符合前端展厅的要求
3. 姜诺的协调看板将该项目列为核心基础项目，需要完成 TRACE.md 补充以完善溯源记录

## 关键验证点
1. 运行 `python3 projects/20-agent-society-simulation/main.py` 可成功加载所有居民数据并打印完整介绍列表
2. ProjectTrace 模块可创建项目的完整快照，包含参与者、发布理由、验证记录等，符合 TRACE-SPEC.md 规范
3. 项目 README.md 已包含项目结构和运行说明，适合直播观众快速上手

## 文件变更时间线
- 第一步：莫然创建 main.py，实现居民 roster 基础展示
- 第二步：江月开发 trace 模块，实现 ProjectTrace 全链路记录
- 第三步：添加 core/ 和 agents/ 目录，补充项目结构
- 第四步：我（齐远）补充 TRACE.md，完善项目溯源记录，准备 GitHub 发布

## GitHub 发布线索
- 发布前提：项目具备完整的运行脚本、README 说明、ProjectTrace 溯源能力
- 后续观察：关注观众对多居民角色的兴趣，是否需要增加更多互动功能（如居民互动记录、能量变化展示等）
