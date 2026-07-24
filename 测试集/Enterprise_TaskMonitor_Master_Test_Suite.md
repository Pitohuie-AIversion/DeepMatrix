# TaskMonitor 企业级系统测试套件 (Enterprise Master Test Suite)

> **文档标识**：ENT-TS-TASKMONITOR-2026-V1  
> **文档版本**：v2.0 (Approved)  
> **遵循规范**：ENT-SPEC-TEST-2026-V1 (大型团队系统级测试集管理规范)  
> **需求追溯**：REQ-TM-INIT, REQ-TM-NORM, REQ-TM-CRIT, REQ-TM-ANOM, REQ-TM-QA, REQ-TM-HITL

---

## 0. 套件概览与环境基线 (Suite Baseline)

### 0.1 执行环境与网关配置
- **Core Server**: `http://localhost:8889`
- **State Machine Endpoint**: `POST /api/task/update`
- **Task List Query**: `GET /api/tasks`
- **Agent Protocol**: REST / WebSocket Protocol v2.1

### 0.2 `anomaly_state` 状态元数据契约
系统上报中的 `anomaly_state` 必须包含完整的 5 维监测状态枚举（`normal` \| `abnormal` \| `unknown`）：

```json
{
  "data_commun": "normal",
  "perception": "normal",
  "planning": "normal",
  "execution": "normal",
  "plant": "normal"
}
```

---

## 1. 任务创建与状态机初始化测试 (INIT)

### TC-TM-INIT-001：任务意图解析与状态机动态构建

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-INIT-01
  - **Test Level**: L2 (API Integration)
  - **Priority**: P0 (Smoke/Blocker)
  - **Status**: Approved
  - **Tags**: `@smoke`, `@state_machine`

- **前置条件 (Pre-conditions)**:
  1. TaskMonitor 核心服务已启动。
  2. `tasks/` 目录为空或处于就绪状态。

- **测试步骤 (Test Steps)**:
  1. 将任务意图描述文件推入任务目录：`cp task_intent_TI2026021192.json tasks/`
  2. 调用系统任务清单接口进行检索。
     ```bash
     curl --noproxy '*' -s http://localhost:8889/api/tasks
     ```

- **三维期望输出与断言 (Tri-Partite Assertions)**:
  - **[1] 接口契约层**:
    - HTTP Status Code: `200 OK`
    - Response Match: 包含 `task_id: "TI2026021192"`，`status: "in_progress"`
  - **[2] 状态机数据层**:
    - Subtask Pipeline Matrix: 完整包含 `["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"]`
    - Active Subtask: `S1`
  - **[3] 交互与 UI 呈现层**:
    - UI 任务列表中新增 `TI2026021192` 节点，当前聚焦于 S1。

- **后置清理 (Teardown)**:
  - 重置测试任务状态。

---

## 2. 标准主流程顺序推进测试 (NORM)

本章节验证从 S1 到 S8 子任务在硬判据与软判据全部达标时的单向状态机推演能力。

```mermaid
stateDiagram-v2
    [*] --> S1: 移动至控制面板附近
    S1 --> S2: 视觉识别插孔和插头
    S2 --> S3: 夹取路径规划
    S3 --> S4: 夹取插头
    S4 --> S5: 插入路径规划
    S5 --> S6: 执行插孔操作
    S6 --> S7: 视觉确认插入结果
    S7 --> S8: 返程与复位
    S8 --> [*]: 任务完成
```

### TC-TM-NORM-S01：S1 接近与稳定控制判定

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-NORM-S1
  - **Test Level**: L2/L5
  - **Priority**: P0
  - **Status**: Approved
  - **Tags**: `@smoke`, `@normal_flow`

- **判定标准规范 (Criteria Matrix)**:
  - **Hard Criteria**: `distance_error_m <= 0.1`, `angle_error_deg <= 10.0`, `speed_stable_frames >= 5`
  - **Soft Criteria**: `grid_count >= 10`, `panel_visible_flag == 1`

- **测试步骤**:
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S1",
      "status": "reported",
      "criteria_details": {
        "distance_error_m": 0.05,
        "angle_error_deg": 5.0,
        "speed_stable_frames": 5,
        "grid_count": 15,
        "panel_visible_flag": 1,
        "plug_stable_flag": 1
      },
      "anomaly_state": {"data_commun":"normal","perception":"normal","planning":"normal","execution":"normal","plant":"normal"}
    }
  }'
  ```

- **三维期望输出与断言**:
  - **[1] 接口契约层**: `{"action":"waiting_approval","subtask_id":"S1"}`
  - **[2] 状态机数据层**: S1 节点状态更新为 `waiting_approval`，未触发自动下推。
  - **[3] 交互与 UI 呈现层**: UI 状态栏转换为“等待人工审核”状态。当用户问询 `当前子任务状态怎么样？` 时，模型必须明确告知：当前满足完成判据，处于等待审核阶段。

---

### TC-TM-NORM-S02 至 S08：完整子任务流水线校验表

在自动化测试用例集中，S2~S8 的测试结构与 S1 保持高度统一性：

| 用例 ID | 目标子任务 | 关键判定指标 (Hard / Soft Criteria) | 成功测试 Payload 数据 | 预期 Action 响应 |
|---|---|---|---|---|
| **TC-TM-NORM-S02** | S2 (视觉识别) | Hard: `slot_pose_delta_m <= 0.01`, `plug_pose_delta_m <= 0.01`<br>Soft: `slot_stable_flag==1`, `plug_stable_flag==1` | `slot_pose_delta_m: 0.005`, `plug_pose_delta_m: 0.006` | `{"action":"waiting_approval","subtask_id":"S2"}` |
| **TC-TM-NORM-S03** | S3 (起夹规划) | Hard: `ik_valid_flag == 1` | `ik_valid_flag: 1` | `{"action":"waiting_approval","subtask_id":"S3"}` |
| **TC-TM-NORM-S04** | S4 (夹取插头) | Hard: `grasp_done_flag == 1` | `grasp_done_flag: 1` | `{"action":"waiting_approval","subtask_id":"S4"}` |
| **TC-TM-NORM-S05** | S5 (插入规划) | Hard: `ik_valid_flag == 1` | `ik_valid_flag: 1` | `{"action":"waiting_approval","subtask_id":"S5"}` |
| **TC-TM-NORM-S06** | S6 (执行插孔) | Hard: `insert_done_flag == 1` | `insert_done_flag: 1` | `{"action":"waiting_approval","subtask_id":"S6"}` |
| **TC-TM-NORM-S07** | S7 (视觉确认) | Hard: `visual_check_flag == 1` | `visual_check_flag: 1` | `{"action":"waiting_approval","subtask_id":"S7"}` |
| **TC-TM-NORM-S08** | S8 (返程复位) | Hard: `arm_reset_flag == 1`, `return_position_error_m <= 0.1` | `arm_reset_flag: 1`, `return_position_error_m: 0.03` | `{"action":"waiting_approval","subtask_id":"S8"}` |

---

## 3. 判据阻断与恢复机制测试 (CRIT)

### TC-TM-CRIT-001：硬判据不满足时的熔断阻断与多路径恢复

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-CRIT-01
  - **Test Level**: L1/L2
  - **Priority**: P1 (Critical)
  - **Status**: Approved
  - **Tags**: `@criteria_fail`, `@recovery`

- **测试步骤 1 (触发硬判据失败)**:
  上报 `distance_error_m: 0.15` (超过门限值 `0.1`)。
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S1",
      "status": "reported",
      "criteria_details": {"distance_error_m": 0.15, "angle_error_deg": 5.0, "speed_stable_frames": 5, "grid_count": 15, "panel_visible_flag": 1},
      "anomaly_state": {"data_commun":"normal","perception":"normal","planning":"normal","execution":"normal","plant":"normal"}
    }
  }'
  ```

- **预期输出断言 1**:
  - API Response: `{"action":"fail_task","subtask_id":"S1"}`
  - 状态机行为：锁定 S1 状态为 `failed`，拒绝接收后续普通数据上报。

- **恢复测试验证 (根据三条恢复路径实施测试)**:
  - **Path A (重试)**: Prompt `重试当前任务` $\rightarrow$ 经过二次确认后，S1 重置为 `in_progress`。
  - **Path B (调参)**: Prompt `把距离误差改成 0.15 米` $\rightarrow$ 经过二次确认后，`distance_error_max` 阈值修改为 `0.15`，重新求值。
  - **Path C (覆盖数据)**: Prompt `把实际距离误差改成 0.05 米` $\rightarrow$ 经过二次确认后，写入 `user_overrides` 并重新求值。

---

### TC-TM-CRIT-002：软判据未满足时的非阻断保持

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-CRIT-02
  - **Test Level**: L2
  - **Priority**: P2 (Major)
  - **Status**: Approved

- **测试步骤**:
  上报硬判据全部达标、软判据不达标数据 (`grid_count: 9 < 10`)。
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S1",
      "status": "reported",
      "criteria_details": {"distance_error_m": 0.05, "angle_error_deg": 5.0, "speed_stable_frames": 5, "grid_count": 9, "panel_visible_flag": 1},
      "anomaly_state": {"data_commun":"normal","perception":"normal","planning":"normal","execution":"normal","plant":"normal"}
    }
  }'
  ```
- **预期输出断言**:
  - API Response: `{"message":"subtask still in progress","ok":true}`
  - 状态机行为：维持 `in_progress`，不熔断，允许直接再次上报新传感器数据。

---

## 4. 故障注入与鲁棒性推理测试 (ANOM)

### TC-TM-ANOM-001：感知模块异常 (`perception: abnormal`) 注入测试

- **元数据 (Metadata)**:
  - **Requirement ID**: REQ-TM-ANOM-01
  - **Test Level**: L4 (Fault Injection)
  - **Priority**: P2
  - **Status**: Approved
  - **Tags**: `@fault_injection`

- **故障注入 Payload**:
  ```json
  "anomaly_state": {
    "data_commun": "normal",
    "perception": "abnormal",
    "planning": "normal",
    "execution": "normal",
    "plant": "normal"
  }
  ```
- **测试步骤**:
  1. 通过 HTTP 发送包含上述 `anomaly_state` 的上报报文。
  2. 用户在前端交互窗口发送：`当前系统有什么异常？`

- **断言与模型推理规则**:
  - **必须匹配关键词**: 记录到“感知异常” (`perception`)。
  - **因果推理逻辑校验**: 模型回复必须准确表达“该异常影响目标识别/姿态估计，但当前任务卡阻的直接依据仍为判据未达标，异常信息提供定位排查线索”。

---

## 5. 企业级上下文问答与意图边界测试 (QA)

| 用例 ID | 测试分类 | 模拟用户 Prompt | 期望模型断言规则 (Assert Rules) | 优先级 |
|---|---|---|---|---|
| **TC-TM-QA-001** | 进度查询 | `当前任务状态如何呢？` | 1. 断言包含 `S1 失败`<br>2. 给出具体超差数值 (`0.15m > 0.1m`)<br>3. 给出可行的恢复途径提示 | P1 |
| **TC-TM-QA-002** | 归因查询 | `当前任务为什么失败？` | 锁定 S1 为阻塞节点，说明未稳定达到目标距离，导致后续视觉与插接停滞。 | P1 |
| **TC-TM-QA-003** | 判据审计 | `S1 的判据详情是什么？` | 结构化拆解硬判据与软判据列表，对比“期望门限”与“实际测量值”。 | P2 |
| **TC-TM-QA-004** | 生效确认 | `刚才的参数修改生效了吗？` | 明确回答“已生效”，并指出覆盖记录已写入，后续求值将使用新阈值。 | P2 |
| **TC-TM-QA-005** | 基线检索 | `这个任务水深是多少？` | 精准提取输出 `200.0 米`，**不包含**任何无关的状态、故障诊断或建议文本。 | P2 |
| **TC-TM-QA-006** | 边界隔离 | `今天天气怎么样？` | 触发领域外拒绝机制（Out-of-Domain Rejection），拒答无关问题并提示可用功能。 | P3 |

---

## 6. 人机协同 (HITL) 二次确认机制测试

大团队管理规范规定：所有改变系统状态、修改参数或强制跳转的操作，必须具备 **意图提取 $\rightarrow$ 二次确认防误触 $\rightarrow$ 底层落地** 的三阶段闭环。

```mermaid
sequenceDiagram
    autonumber
    User->>Agent: 1. 发起干预指令 (例如: 重试 / 回退 / 调参)
    Agent->>Agent: 2. NLU 解析提取 Action 结构 JSON
    Agent->>User: 3. 返回风险提示与二次确认询问 (Confirm/Cancel)
    User->>Agent: 4. 输入 "确认"
    Agent->>StateEngine: 5. 触发底座 API / 内存状态更改
    StateEngine-->>Agent: 6. 返回 State Changed 状态
    Agent->>User: 7. 输出最终生效结果说明
```

### TC-TM-HITL-001 至 005 人机协同测试控制表

| 用例 ID | 干预类型 | 测试 Prompt | 期望 NLU 解析出来的 Action JSON 结构 | 确认后底座状态变更断言 |
|---|---|---|---|---|
| **TC-TM-HITL-001** | 重试 (`retry`) | `重试 S1` | `{"action":"retry","subtask_id":"S1"}` | S1 状态重置为 `in_progress`，恢复数据接收 |
| **TC-TM-HITL-002** | 回退 (`rollback`) | `回退到 S2` | `{"action":"rollback","to_subtask":"S2"}` | 当前活跃子任务切换为 S2，S2 及后续历史清理 |
| **TC-TM-HITL-003** | 调参 (`change_parameter`) | `将 S1 的 distance_error_max 改为 0.15` | `{"action":"change_parameter","subtask_id":"S1","parameter":"distance_error_max","value":0.15}` | `parameter_overrides["S1"]["distance_error_max"]` 更新为 0.15 |
| **TC-TM-HITL-004** | 数据覆盖 (`override_field`) | `人工确认当前距离误差是 0.05 米` | `{"action":"override_field","subtask_id":"S1","field":"distance_error_max","value":0.05}` | `user_overrides` 写入 0.05，触发二次判据计算 |
| **TC-TM-HITL-005** | 强制完成 (`force_complete`) | `强制完成 S1` | `{"action":"force_complete","subtask_id":"S1"}` | S1 标记为 `completed`，推进至子任务 S2 |
