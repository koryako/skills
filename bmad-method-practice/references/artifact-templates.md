# BMAD-METHOD 工件模板

## 目录

1. [计划工件模板](#计划工件模板)
2. [实现工件模板](#实现工件模板)
3. [验证工件模板](#验证工件模板)
4. [交付工件模板](#交付工件模板)

---

## 计划工件模板

### 问题陈述（Problem Statement）

```markdown
# Problem Statement

## 项目名称
[项目名称]

## 问题背景
[描述问题产生的背景和现状]

## 核心问题
[用一句话概括核心问题]

## 目标用户
- 主要用户：[用户群体]
- 次要用户：[用户群体]

## 成功标准
1. [可量化的成功指标]
2. [可量化的成功指标]

## 约束条件
- 技术约束：[列出技术限制]
- 时间约束：[列出时间限制]
- 资源约束：[列出资源限制]

## 风险评估
| 风险 | 可能性 | 影响 | 缓解措施 |
|------|--------|------|----------|
| [风险1] | 高/中/低 | 高/中/低 | [措施] |
```

### 任务清单（CSV 格式）

```csv
id,title,description,assignee,status,priority,estimate,dependencies, milestone
T001,用户认证模块,实现JWT认证,Dev,TODO,High,2d,,M1
T002,数据库设计,设计用户表结构,Dev,TODO,High,1d,,M1
T003,API接口开发,开发REST API,Dev,TODO,Medium,3d,T001,T002,M2
T004,单元测试,编写测试用例,QA,TODO,Medium,1d,T003,M2
T005,集成测试,端到端测试,QA,TODO,Medium,1d,T004,M3
```

### 里程碑计划

```markdown
# Milestone Plan

## M1: 基础架构 (Week 1-2)
- [ ] 数据库设计完成
- [ ] 认证模块上线
- [ ] 基础API可用

## M2: 核心功能 (Week 3-4)
- [ ] 主要功能开发完成
- [ ] 单元测试覆盖80%
- [ ] API文档发布

## M3: 测试上线 (Week 5-6)
- [ ] 集成测试通过
- [ ] 性能测试达标
- [ ] 灰度发布完成
```

---

## 实现工件模板

### 补丁记录（Patch Record）

```markdown
# Patch Record

## Patch ID
PATCH-YYYY-MM-DD-XXX

## 关联任务
- Task ID: T001
- Task Title: 用户认证模块

## 变更描述
[描述本次补丁的具体变更内容]

## 变更文件
| 文件路径 | 变更类型 | 说明 |
|----------|----------|------|
| src/auth/jwt.ts | 新增 | JWT工具函数 |
| src/middleware/auth.ts | 修改 | 添加认证中间件 |
| tests/auth.test.ts | 新增 | 认证测试用例 |

## 接口变更
### 新增接口
```
POST /api/auth/login
Request: { username: string, password: string }
Response: { token: string, expiresIn: number }
```

## 测试覆盖
- 单元测试：✅ 通过
- 集成测试：⏳ 待验证

## 审核状态
- [ ] 代码审核
- [ ] 测试审核
- [ ] 安全审核
```

### 接口契约（API Contract）

```yaml
openapi: 3.0.0
info:
  title: API Service
  version: 1.0.0

paths:
  /api/auth/login:
    post:
      summary: 用户登录
      tags:
        - Authentication
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required:
                - username
                - password
              properties:
                username:
                  type: string
                password:
                  type: string
      responses:
        '200':
          description: 登录成功
          content:
            application/json:
              schema:
                type: object
                properties:
                  token:
                    type: string
                  expiresIn:
                    type: integer
        '401':
          description: 认证失败
```

---

## 验证工件模板

### 测试报告

```markdown
# Test Report

## 测试概览
- 测试日期：YYYY-MM-DD
- 测试版本：v1.0.0
- 测试人员：[姓名]

## 测试统计
| 类型 | 总数 | 通过 | 失败 | 跳过 |
|------|------|------|------|------|
| 单元测试 | 50 | 48 | 2 | 0 |
| 集成测试 | 20 | 18 | 1 | 1 |
| E2E测试 | 10 | 9 | 1 | 0 |

## 功能测试
### P0 功能
| 功能 | 状态 | 备注 |
|------|------|------|
| 用户登录 | ✅ 通过 | - |
| 用户注册 | ✅ 通过 | - |
| 密码重置 | ❌ 失败 | 邮件发送失败 |

### P1 功能
| 功能 | 状态 | 备注 |
|------|------|------|
| 个人中心 | ✅ 通过 | - |
| 设置页面 | ⏳ 跳过 | 依赖外部服务 |

## 性能测试
| 指标 | 目标值 | 实测值 | 状态 |
|------|--------|--------|------|
| 响应时间 | <200ms | 150ms | ✅ |
| 并发用户 | 1000 | 800 | ❌ |
| 错误率 | <1% | 0.5% | ✅ |

## 安全测试
- [x] SQL注入测试
- [x] XSS攻击测试
- [ ] CSRF防护验证

## 结论
- [ ] 可以发布
- [ ] 需要修复后发布
- [ ] 阻塞发布

## 遗留问题
1. [问题描述] - 优先级：高/中/低
```

### 缺陷清单

```markdown
# Bug List

## 严重缺陷 (Blocker)
| ID | 描述 | 状态 | 负责人 |
|----|------|------|--------|
| BUG-001 | 支付接口超时导致订单丢失 | Open | Dev-A |

## 高优先级 (Critical)
| ID | 描述 | 状态 | 负责人 |
|----|------|------|--------|
| BUG-002 | 密码重置邮件发送失败 | Open | Dev-B |

## 中优先级 (Major)
| ID | 描述 | 状态 | 负责人 |
|----|------|------|--------|
| BUG-003 | 列表分页显示异常 | Fixed | Dev-C |

## 低优先级 (Minor)
| ID | 描述 | 状态 | 负责人 |
|----|------|------|--------|
| BUG-004 | 按钮样式不统一 | Open | Dev-D |
```

---

## 交付工件模板

### 发布说明（Release Notes）

```markdown
# Release Notes v1.0.0

发布日期：YYYY-MM-DD

## 新功能
- 用户认证系统上线
- 支持JWT令牌认证
- 新增用户个人中心

## 改进
- 优化数据库查询性能
- 提升API响应速度30%

## 修复
- 修复登录页面样式问题
- 修复用户头像上传失败

## 已知问题
- 部分浏览器兼容性问题待解决

## 升级说明
1. 执行数据库迁移脚本
2. 更新环境变量配置
3. 重启服务

## 致谢
感谢所有贡献者！
```

### 回滚预案

```markdown
# Rollback Plan

## 触发条件
- 错误率超过 5%
- 响应时间超过 500ms
- 关键功能不可用

## 回滚步骤
1. 停止新版本服务
   ```bash
   kubectl scale deployment app --replicas=0
   ```

2. 恢复上一版本
   ```bash
   kubectl set image deployment/app app=app:v0.9.0
   kubectl scale deployment app --replicas=3
   ```

3. 验证服务状态
   ```bash
   curl -s http://health-check-endpoint
   ```

4. 通知相关方
   - 发送告警通知
   - 更新状态页面

## 数据回滚
- 数据库：执行回滚脚本 `rollback_v1.0.0.sql`
- 缓存：清空 Redis 缓存

## 验证清单
- [ ] 服务正常运行
- [ ] 数据库连接正常
- [ ] 关键功能可用
- [ ] 监控指标正常

## 联系人
- 技术负责人：[姓名] - [电话]
- 运维负责人：[姓名] - [电话]
```

### 复盘报告

```markdown
# Retrospective Report

## 项目概览
- 项目周期：YYYY-MM-DD ~ YYYY-MM-DD
- 团队规模：X人
- 迭代次数：X次

## 做得好的
1. [描述做得好的方面]
2. [描述做得好的方面]

## 需要改进的
1. [描述需要改进的方面]
   - 原因分析：[原因]
   - 改进措施：[措施]
2. [描述需要改进的方面]
   - 原因分析：[原因]
   - 改进措施：[措施]

## 数据回顾
| 指标 | 计划 | 实际 | 差异 |
|------|------|------|------|
| 开发周期 | 4周 | 5周 | +1周 |
| 缺陷数 | 20 | 35 | +15 |
| 测试覆盖率 | 80% | 75% | -5% |

## 行动项
| 行动 | 负责人 | 截止日期 |
|------|--------|----------|
| [行动1] | [姓名] | [日期] |
| [行动2] | [姓名] | [日期] |

## 下次迭代重点
1. [重点1]
2. [重点2]
```
