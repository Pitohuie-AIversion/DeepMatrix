# 大型团队系统级测试集管理与编写规范 (Enterprise Test Suite Specification)

> **文档标识**：ENT-SPEC-TEST-2026-V1  
> **适用范围**：跨团队/多组协同研发项目、状态机系统、LLM Agent 人机协同系统、自动化测试流水线接入  
> **遵循标准**：ISO/IEC/IEEE 29119-3 (测试文档)、GB/T 25000 (软件产品质量评估标准)

---

## 1. 测试体系治理架构 (Governance Framework)

大团队管理的核心在于**消除歧义、责任可追溯、防死置重、高自动化集成**。本体系规范适用于包含“状态机引擎 + 通信接口 + LLM 智能 Agent + 人人环 (HITL) 交互”的复杂系统。

```mermaid
flowchart TD
    REQ[需求文档 REQ-ID] --> RTM[需求追溯矩阵 RTM]
    RTM --> TC[测试用例 TestCase]
    TC --> REV{跨团队评审 Audit}
    REV -- 通过 --> APP[Approved 已入库]
    REV -- 拒绝 --> DRAFT[Draft 草稿/待修正]
    APP --> CI[CI/CD 自动化引擎]
    APP --> MANUAL[人机协同端到端测试]
    CI --> REP[Allure/JIRA 测试报告]
    MANUAL --> REP
```

### 1.1 需求可追溯性 (Requirement Traceability Matrix - RTM)
每一个测试用例必须能够向上追溯至**需求定义编号 (Requirement ID)** 或 **架构设计节点 (Architecture ID)**，不得存在“无据可查”的游离用例。

### 1.2 用例全生命周期状态机 (Test Lifecycle Status)
测试用例从创建到废弃必须经历状态控制：

```
[Draft] ──(提交评审)──> [Under Review] ──(评审通过)──> [Approved]
                             │                            │
                         (驳回修改)                   (需求变更)
                             ↓                            ↓
                          [Draft]                    [Deprecated]
```

- **Draft**：用例创建中，不可作为发布卡点。
- **Under Review**：已提交由架构师、测试专家、开发负责人共同评审。
- **Approved**：已批准生效，直接纳入 CI/CD 自动化回归库与交付卡点。
- **Deprecated**：由于需求变更或接口重构而废弃，保留履历但不参与执行。

---

## 2. 分层测试拓扑与优先级划分 (Taxonomy & Priority)

### 2.1 五级分层测试拓扑 (Layered Testing Architecture)

| 测试层级 | 层级名称 | 关注重点 | 自动化支持 | 评估指标 |
|---|---|---|---|---|
| **L1** | 引擎与算法逻辑 (Unit/State) | 状态机转移方程、硬/软判据数学求值 | 100% 自动 | 行/分支覆盖率 $\ge 90\%$ |
| **L2** | API 与协议契约 (API/Protocol) | REST/WebSocket 协议契约、HTTP 响应码 | 100% 自动 | 契约符合率 100% |
| **L3** | Agent 意图与 NLU (Agent/NLU) | Prompt 解析、结构化 JSON Action 提取 | 85%+ 自动 | 意图识别准确率 $\ge 98\%$ |
| **L4** | 故障注入与鲁棒性 (Chaos/Fault) | 通信中断、感知/执行 `anomaly_state` 注入 | 80%+ 自动 | 容错与排查建议匹配度 |
| **L5** | 人人环端到端 (HITL E2E) | 二次确认流程、前UI状态栏、上下文对话闭环 | 人机结合 | 端到端任务成功率 |

### 2.2 风险分级矩阵 (Severity & Priority Matrix)

- **P0 - 冒烟/阻塞级 (Blocker)**：系统核心主干流程。若此级别用例失败，构建流水线立即中断。
  * *示例*：任务意图初始化创建、标准流程 S1~S8 的顺序推演。
- **P1 - 核心功能级 (Critical)**：系统核心业务逻辑及关键判定机制。
  * *示例*：硬判据不满足时的阻断、人机干预二次确认的安全拦阻。
- **P2 - 重要扩展级 (Major)**：非主干但关键的系统能力。
  * *示例*：软判据未满足时的持续运行、系统异常 `anomaly_state` 的线索诊断与建议。
- **P3 - 边界/边缘级 (Minor)**：边界条件、格式容错、无关问题防抢答。
  * *示例*：上下文基线查询、无关 Prompt 隔离。

---

## 3. 企业级测试用例标准 Markdown Schema

大型团队中，测试用例必须具备结构化元数据，以便自动化工具解析成 JSON / PyTest 测试脚本。

### 3.1 单接口 / 状态机用例标准 Schema

````markdown
### [TestCase_ID]: [用例标题 (主谓宾短语)]

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-001
  - **Test Level**: L2 (API Integration) / L1 (Engine)
  - **Priority**: P0 / P1 / P2 / P3
  - **Author**: [编写人]
  - **Reviewer**: [评审人]
  - **Status**: Approved
  - **Tags**: `StateEngine`, `CriteriaCheck`, `Smoke`

- **前置条件 (Pre-conditions)**:
  1. 系统运行环境正常 (`localhost:8889`)。
  2. 任务 `TI2026021192` 已成功创建，当前子任务停留在 `S1`。

- **测试步骤 (Test Steps)**:
  1. [步骤1名称]：向状态更新接口发送上报报文。
     ```bash
     curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
     -H "Content-Type: application/json" \
     -d '{
       "task_id": "TI2026021192",
       "type": "status_update",
       "data": { ... }
     }'
     ```

- **三维期望输出与断言 (Tri-Partite Assertions)**:
  - **[1] 接口契约层 (API Level)**:
    - HTTP Status Code: `200 OK`
    - Response Schema / Body Match:
      ```json
      {"action": "waiting_approval", "subtask_id": "S1"}
      ```
  - **[2] 状态机数据层 (State Engine Level)**:
    - Current Subtask State: `waiting_approval`
    - Parameter Override Active: `false`
  - **[3] 交互与 UI 呈现层 (UI / Model Level)**:
    - UI Status Bar Indicator: `waiting_approval` (橙色待审核状态)
    - Prompt Response (若触发对话): 必须明确告知“判据已满足，等待人工审核”。

- **后置清理 (Teardown)**:
  - 清理/重置任务状态，保证用例独立性 (Independent & Isolated)。
````

---

### 3.2 人机协同 (HITL) 多轮交互用例标准 Schema

大团队中，多轮人机交互必须明确断言**意图提取结构 (Action JSON)**、**提示语安全性**与**物理/状态机落盘结果**。

````markdown
### [TestCase_ID]: [HITL 指令名称 (如 Retry / Rollback)]

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-HITL-003
  - **Test Level**: L5 (HITL E2E)
  - **Priority**: P1
  - **Status**: Approved

- **干预意图提取预期 (Parsed Intent Schema)**:
  ```json
  {
    "action": "change_parameter",
    "subtask_id": "S1",
    "parameter": "distance_error_max",
    "value": 0.15
  }
  ```

- **多轮交互状态校验序列 (Multi-Turn Verification Sequence)**:

| 轮次 (Turn) | 发送方 (Sender) | 报文 / Prompt 内容 | 协议/意图匹配 (Protocol/Intent) | 系统底座断言 (Backend State Assertion) |
|---|---|---|---|---|
| **Turn 1** | User | `将 S1 的 distance_error_max 改为 0.15` | 意图识别准确率为 100%，生成二次确认 Payload | 系统挂起操作，状态维持不变，置位 `pending_confirmation=true` |
| **Turn 1** | Assistant | `已收到您的参数修改指令...请回复“确认”...` | 必须包含参数名称、新旧数值、风险提示与二段操作指引 | - |
| **Turn 2** | User | `确认` | 匹配正则 `^(确认\|同意\|Yes\|Confirm)$` | 执行参数更新，修改 `parameter_overrides`，S1 状态置为 `in_progress` |
| **Turn 2** | Assistant | `已确认执行参数修改...` | 确认回复必须告知新的有效阈值及后续上报指引 | 系统解挂，恢复 HTTP 状态接收 |

- **后置数据验证 (Post-Data Audit)**:
  - 查询数据库/内存状态：`parameter_overrides["S1"]["distance_error_max"] == 0.15`。
````

---

## 4. 大团队自动化与 CI/CD 接入规范

### 4.1 用例执行标签 (Tagging System)
每一个标准用例必须携带至少一个标签：
- `@smoke`: 冒烟测试套件（每次 Git Commit 自动触发，耗时 $< 2$ 分钟）
- `@regression`: 回归测试套件（每日 Nightly Build 自动触发）
- `@hitl`: 需要 LLM Agent 模拟与交互测试套件
- `@fault_injection`: 包含故障注入的鲁棒性测试

### 4.2 缺陷 (Bug) 报告追溯机制
当测试集在自动化测试平台中发现 Assertion Error 时，生成的 Jira / Bug 报告必须遵循如下模板：

```markdown
[BUG-TM-XXXX] [TC_ID 编号] [用例名称] 断言失败

- 失败用例 ID: TC-TM-CRIT-001
- 执行环境: Staging-Env-02 (Python 3.10)
- 失败层级: [3] 交互与 UI 呈现层
- 期望输出: Response contains "distance_error_m 超过阈值"
- 实际输出: Response contains "未知错误"
- 重现 Payload / curl: [附加完整的 curl 命令]
- 追溯需求 ID: REQ-TM-002
```

---

## 5. 总结与落地指南

大团队管理规范的核心是**脱离口语化描述、实现结构化断言、建立需求追溯与生命周期管理**。任何新增测试用例必须经过跨团队（Dev + QA + Agent Engineer）评审，通过后方可合并至主干库。
