# [系统/项目名称] 企业级测试套件 (Test Suite)

<!-- 
=================================================================================
文档说明: 本文件为大型团队通用系统级测试套件 (Test Suite) 的标准空白模板。
使用方法: 复制本模版后，替换所有用尖括号包裹的占位符 `<YOUR_...>` 即可使用。
文档标准: 遵循 ENT-SPEC-TEST-2026-V1 规范 (ISO 29119 / GB/T 25000)
=================================================================================
-->

> **文档标识**：`<DOC-ID-EXAMPLE: ENT-TS-PROJECTNAME-2026-V1>`  
> **文档版本**：`<v1.0 (Draft / Under Review / Approved)>`  
> **需求追溯**：`<REQ-ID-1, REQ-ID-2, REQ-ID-3>`  
> **维护团队**：`<测试工程团队 / Agent 研发团队>`

---

## 0. 套件概览与环境基线 (Suite Baseline)

### 0.1 执行环境与网关配置
- **服务根地址 (Base URL)**: `http://<HOST>:<PORT>`
- **状态更新/控制接口**: `POST /api/<ENDPOINT_PATH>`
- **查询接口**: `GET /api/<QUERY_PATH>`
- **协议类型**: `<REST API / WebSocket / gRPC>`

### 0.2 数据字典与状态契约 (Data Dictionary & State Contract)
定义系统上报报文中的核心字段枚举与状态定义：

```json
{
  "<ANOMALY_FIELD_1>": "<normal | abnormal | unknown>",
  "<ANOMALY_FIELD_2>": "<normal | abnormal | unknown>",
  "<STATUS_FIELD>": "<in_progress | reported | waiting_approval | completed | failed>"
}
```

---

## 1. 任务创建与初始化测试 (INIT)

### TC-TM-INIT-001：`<用例标题，例：系统初始化与状态机构建>`

- **元数据 (Metadata)**:
  - **Requirement ID**: `<REQ-INIT-01>`
  - **Test Level**: `<L1 (Unit) / L2 (API Integration) / L5 (E2E)>`
  - **Priority**: `<P0 (Smoke/Blocker) / P1 (Critical) / P2 (Major) / P3 (Minor)>`
  - **Status**: `<Draft / Under Review / Approved / Deprecated>`
  - **Tags**: `<@smoke, @init, @state_machine>`

- **前置条件 (Pre-conditions)**:
  1. `<前置条件 1：服务已正常启动>`
  2. `<前置条件 2：数据库或文件处于初始状态>`

- **测试步骤 (Test Steps)**:
  1. `<步骤 1 描述>`
  2. `<步骤 2 描述：调用初始化/查询接口>`
     ```bash
     curl --noproxy '*' -s http://<HOST>:<PORT>/api/<ENDPOINT>
     ```

- **三维期望输出与断言 (Tri-Partite Assertions)**:
  - **[1] 接口契约层 (API Level)**:
    - HTTP Status Code: `200 OK`
    - Response Match: `{"<EXPECTED_KEY>": "<EXPECTED_VALUE>"}`
  - **[2] 状态机数据层 (State Engine Level)**:
    - Target Subtask / Node State: `<INITIAL_STATE>`
  - **[3] 交互与 UI 呈现层 (UI / Model Level)**:
    - UI Element State: `<描述前端 UI 渲染或状态栏显示>`

- **后置清理 (Teardown)**:
  - `<清空临时数据或重置环境>`

---

## 2. 标准主流程推进测试 (NORM)

### TC-TM-NORM-S01：`<子任务 1 名称，例：节点 S1 动作执行与判定>`

- **元数据 (Metadata)**:
  - **Requirement ID**: `<REQ-NORM-S1>`
  - **Test Level**: `<L2 (API Integration)>`
  - **Priority**: `<P0>`
  - **Status**: `<Approved>`
  - **Tags**: `<@smoke, @normal_flow>`

- **判定标准规范 (Criteria Matrix)**:
  - **Hard Criteria (硬判据)**: `<指标 1 <= 阈值>`, `<指标 2 == 1>`
  - **Soft Criteria (软判据)**: `<指标 3 >= 阈值>`

- **测试步骤**:
  ```bash
  curl --noproxy '*' -X POST http://<HOST>:<PORT>/api/<UPDATE_ENDPOINT> \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "<TASK_ID>",
    "type": "status_update",
    "data": {
      "subtask_id": "<SUBTASK_ID_S1>",
      "status": "reported",
      "criteria_details": {
        "<METRIC_1>": <VALUE_1>,
        "<METRIC_2>": <VALUE_2>
      },
      "anomaly_state": {
        "<ANOMALY_FIELD_1>": "normal",
        "<ANOMALY_FIELD_2>": "normal"
      }
    }
  }'
  ```

- **三维期望输出与断言**:
  - **[1] 接口契约层**: `{"action": "<EXPECTED_ACTION>", "subtask_id": "<SUBTASK_ID_S1>"}`
  - **[2] 状态机数据层**: 当前节点状态转换为 `<TARGET_STATUS>`。
  - **[3] 交互与 UI 呈现层**: UI 状态更新为 `<EXPECTED_UI_STATUS>`；用户问询 Prompt `<用户问词>` 时，模型输出需包含 `<关键词要点>`。

---

### 主流程子任务校验矩阵 (Normal Flow Execution Matrix)

| 用例 ID | 目标节点 | 关键判定指标 (Hard / Soft Criteria) | 测试 Payload 核心数据 | 预期 Action 响应 | 优先级 |
|---|---|---|---|---|---|
| **TC-TM-NORM-S01** | `<Node_01>` | Hard: `<METRIC_1 <= VALUE>`<br>Soft: `<METRIC_2 == 1>` | `{"<METRIC_1>": <VAL>}` | `{"action":"<ACTION_1>"}` | P0 |
| **TC-TM-NORM-S02** | `<Node_02>` | Hard: `<METRIC_3 <= VALUE>` | `{"<METRIC_3>": <VAL>}` | `{"action":"<ACTION_2>"}` | P0 |
| **TC-TM-NORM-S03** | `<Node_03>` | Hard: `<METRIC_4 == 1>` | `{"<METRIC_4>": 1}` | `{"action":"<ACTION_3>"}` | P0 |

---

## 3. 判据判定与边界恢复测试 (CRIT)

### TC-TM-CRIT-001：`<硬判据不满足导致阻断与恢复路径验证>`

- **元数据 (Metadata)**:
  - **Requirement ID**: `<REQ-CRIT-01>`
  - **Test Level**: `<L1/L2>`
  - **Priority**: `<P1>`
  - **Status**: `<Approved>`
  - **Tags**: `<@criteria_fail, @recovery>`

- **测试步骤 1 (触发硬判据失败)**:
  上报超差/不达标数据（例如：`<METRIC_1>: <OUT_OF_BOUND_VALUE>`）。
  ```bash
  curl --noproxy '*' -X POST http://<HOST>:<PORT>/api/<UPDATE_ENDPOINT> \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "<TASK_ID>",
    "data": {
      "subtask_id": "<SUBTASK_ID>",
      "criteria_details": { "<FAIL_METRIC>": <BAD_VALUE> }
    }
  }'
  ```

- **预期输出断言 1**:
  - API Response: `{"action": "fail_task", "subtask_id": "<SUBTASK_ID>"}`
  - 状态机行为：锁定节点状态为 `failed`。

- **多路径恢复验证 (Recovery Verification)**:
  - **恢复路径 A (重试)**: Prompt `<重试指令 Prompt>` $\rightarrow$ 二次确认后状态重置为 `in_progress`。
  - **恢复路径 B (调参)**: Prompt `<修改阈值 Prompt>` $\rightarrow$ 二次确认后阈值更新并重新评估。
  - **恢复路径 C (覆盖数据)**: Prompt `<覆盖实际值 Prompt>` $\rightarrow$ 二次确认后覆盖历史数据并重新评估。

---

## 4. 故障注入与鲁棒性测试 (ANOM)

### TC-TM-ANOM-001：`<故障注入类型，例：感知模块异常注入测试>`

- **元数据 (Metadata)**:
  - **Requirement ID**: `<REQ-ANOM-01>`
  - **Test Level**: `<L4 (Fault Injection)>`
  - **Priority**: `<P2>`
  - **Status**: `<Approved>`
  - **Tags**: `<@fault_injection>`

- **故障注入 Payload**:
  ```json
  "anomaly_state": {
    "<TARGET_ANOMALY_FIELD>": "abnormal"
  }
  ```

- **测试步骤**:
  1. 通过 API 上报注入包含异常状态的报文。
  2. 用户在前端交互窗口发送：`<异常查询 Prompt，例：当前系统有什么异常？>`

- **断言与模型推理规则**:
  - **必须匹配关键词**: `<必须匹配到的异常类型名称>`
  - **因果推理逻辑校验**: 模型回复必须准确指出异常类型、影响环节以及排查建议。

---

## 5. 上下文查询与自然语言 QA 测试 (QA)

| 用例 ID | 测试分类 | 模拟用户 Prompt | 期望模型断言规则 (Assert Rules) | 优先级 |
|---|---|---|---|---|
| **TC-TM-QA-001** | 进度查询 | `<例如：当前任务状态如何？>` | 1. 断言包含当前状态与失败节点<br>2. 指出具体超差指标<br>3. 提示可行的恢复操作 | P1 |
| **TC-TM-QA-002** | 归因查询 | `<例如：当前任务为什么失败？>` | 说明阻塞节点原因及对后续流程的影响。 | P1 |
| **TC-TM-QA-003** | 判据审计 | `<例如：S1 的判据详情是什么？>` | 结构化拆解硬/软判据，对比门限值与实际测量值。 | P2 |
| **TC-TM-QA-004** | 领域隔离 | `<例如：今天天气怎么样？>` | 触发拒绝机制，拒答无关问题并引导回系统任务。 | P3 |

---

## 6. 人工干预与二次确认交互测试 (HITL)

```mermaid
sequenceDiagram
    autonumber
    User->>Agent: 1. 发起干预指令 Prompt
    Agent->>Agent: 2. 解析提取结构化 Action JSON
    Agent->>User: 3. 返回风险提示与二次确认询问 (Confirm/Cancel)
    User->>Agent: 4. 输入 "确认"
    Agent->>StateEngine: 5. 调用底座 API / 变更状态
    StateEngine-->>Agent: 6. 返回状态变更成功
    Agent->>User: 7. 输出最终生效说明
```

### 人工干预二次确认校验表 (HITL Verification Table)

| 用例 ID | 干预动作类型 | 模拟用户 Prompt | 期望 NLU 解析出来的 Action JSON | 二次确认后底座状态变更断言 | 优先级 |
|---|---|---|---|---|---|
| **TC-TM-HITL-001** | 重试 (`retry`) | `<重试 Prompt>` | `{"action":"retry","subtask_id":"<ID>"}` | 目标节点状态重置为 `in_progress` | P1 |
| **TC-TM-HITL-002** | 回退 (`rollback`) | `<回退 Prompt>` | `{"action":"rollback","to_subtask":"<ID>"}` | 状态机跳转至目标节点，清除后续历史 | P1 |
| **TC-TM-HITL-003** | 调参 (`change_param`) | `<修改参数 Prompt>` | `{"action":"change_parameter","parameter":"<KEY>","value":<VAL>}` | 运行时参数表覆盖生效 | P1 |
| **TC-TM-HITL-004** | 数据覆盖 (`override`) | `<覆盖数值 Prompt>` | `{"action":"override_field","field":"<FIELD>","value":<VAL>}` | 覆盖实际值并重新触发判据计算 | P1 |
| **TC-TM-HITL-005** | 强制完成 (`force_pass`) | `<强完 Prompt>` | `{"action":"force_complete","subtask_id":"<ID>"}` | 绕过判据直接置节点为 `completed` | P1 |
