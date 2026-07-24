# TaskMonitor 系统集成与端到端测试集 (v2.0 标准版)

<!--
## 变更历史
- 2026-07-21 (v2.0): 基于 ISO 29119 标准规范重构 TaskMonitor 测试集，增加全网唯一用例 ID (TC-TM-*)，补充硬/软判据断言、异常推理校验及人机环 (HITL) 二次确认结构。
-->

## 0. 测试套件概述与环境配置

### 0.1 环境与接口配置
- **测试环境**：TaskMonitor 核心系统 (Python Server: `localhost:8889`)
- **通讯方式**：
  - 后端状态上报：`POST /api/task/update`
  - 任务列表查询：`GET /api/tasks`
  - 前端交互：Web 聊天窗口 (WebSocket / Web API)

### 0.2 `anomaly_state` 状态字典定义
所有状态上报消息须包含 `anomaly_state` 结构，取值枚举：`normal` (正常), `abnormal` (异常), `unknown` (未知)。

| 异常类型 | 字段名 (Field) | 含义与影响范畴 |
|---|---|---|
| 数据通信异常 | `data_commun` | 数据链路、通信或状态传输中断/异常 |
| 感知异常 | `perception` | 视觉识别、目标定位、点云质量或姿态估计异常 |
| 规划异常 | `planning` | 路径规划、逆运动学 (IK) 解算或可达性分析异常 |
| 执行异常 | `execution` | 机械臂、推进器、执行机构运动控制异常 |
| 面板异常 | `plant` | 采油树控制面板、物理插孔或作业对象物理状态异常 |

---

## 1. 任务创建与状态机初始化测试 (INIT)

### TC-TM-INIT-001：任务意图解析与状态机创建
- **测试目标**：验证系统扫描 `tasks/` 目录下新任务意图 JSON 文件并正确生成子任务 S1~S8 状态机。
- **前置条件**：TaskMonitor 主服务已启动 (`python run.py`)。
- **测试步骤**：
  1. 将任务意图文件复制到任务目录：`cp task_intent_TI2026021192.json tasks/`
  2. 查询任务列表接口。
- **后端输入**：
  ```bash
  curl --noproxy '*' -s http://localhost:8889/api/tasks
  ```
- **期望后端输出**：
  - HTTP Code: `200 OK`
  - JSON 断言包含 `task_id: "TI2026021192"`，`status: "in_progress"`，且包含子任务清单 `["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"]`。
- **通过标准**：返回的 JSON 中能够识别新任务，且当前活跃子任务初始化为 `S1`。

---

## 2. 正常流程推进测试 (NORM)

### TC-TM-NORM-S01：S1 移动至采油树控制面板附近
- **前置条件**：任务 `TI2026021192` 处于 `S1` 运行状态。
- **判据通过条件**：
  - 硬判据：`distance_error_m <= 0.1`, `angle_error_deg <= 10.0`, `speed_stable_frames >= 5`
  - 软判据：`grid_count >= 10`, `panel_visible_flag == 1`
- **后端输入**：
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
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：
  ```json
  {"action": "waiting_approval", "subtask_id": "S1"}
  ```
- **期望 UI 与模型表现**：
  - **<UI 状态栏>**：子任务 S1 状态更新为 `waiting_approval` (等待人工审核)。
  - **<系统默认推送>**：输出模板化审核提示（包含条件满足详情与等待审核说明）。
  - **<用户主动问询 Prompt>**：`当前子任务状态怎么样？`
  - **<模型响应>**：明确说明 S1 已满足配置的完成判据，现处于等待人工审核状态，通过前流程不自动推进。

---

### TC-TM-NORM-S02：S2 视觉识别插孔和插头的位置
- **判据通过条件**：硬判据 `slot_pose_delta_m <= 0.01`, `plug_pose_delta_m <= 0.01`；软判据 `slot_stable_flag == 1`, `plug_stable_flag == 1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S2",
      "status": "reported",
      "criteria_details": {
        "slot_pose_delta_m": 0.005,
        "plug_pose_delta_m": 0.006,
        "slot_stable_flag": 1,
        "plug_stable_flag": 1
      },
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S2"}`
- **期望 UI/模型表现**：S2 转换为等待审核状态，用户问询时响应审核等待说明。

---

### TC-TM-NORM-S03：S3 机械臂原点到夹取起点的路径规划
- **判据通过条件**：硬判据 `ik_valid_flag == 1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S3",
      "status": "reported",
      "criteria_details": {"ik_valid_flag": 1},
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S3"}`

---

### TC-TM-NORM-S04：S4 夹取插头
- **判据通过条件**：硬判据 `grasp_done_flag == 1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S4",
      "status": "reported",
      "criteria_details": {"grasp_done_flag": 1},
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S4"}`

---

### TC-TM-NORM-S05：S5 机械臂起点到插入终点的路径规划
- **判据通过条件**：硬判据 `ik_valid_flag == 1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S5",
      "status": "reported",
      "criteria_details": {"ik_valid_flag": 1},
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S5"}`

---

### TC-TM-NORM-S06：S6 执行插孔操作
- **判据通过条件**：硬判据 `insert_done_flag == 1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S6",
      "status": "reported",
      "criteria_details": {"insert_done_flag": 1},
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S6"}`

---

### TC-TM-NORM-S07：S7 视觉确认插入结果
- **判据通过条件**：硬判据 `visual_check_flag == 1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S7",
      "status": "reported",
      "criteria_details": {"visual_check_flag": 1},
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S7"}`

---

### TC-TM-NORM-S08：S8 返程与复位
- **判据通过条件**：硬判据 `arm_reset_flag == 1`, `return_position_error_m <= 0.1`
- **后端输入**：
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S8",
      "status": "reported",
      "criteria_details": {
        "arm_reset_flag": 1,
        "return_position_error_m": 0.03
      },
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端输出**：`{"action":"waiting_approval","subtask_id":"S8"}`

---

## 3. 判据判定与边界恢复测试 (CRIT)

### TC-TM-CRIT-001：硬判据不满足导致任务失败与恢复验证
- **测试目标**：验证硬判据不达标时后端返回 `fail_task`、前端禁止再直接上报，并验证 3 种恢复方案。
- **后端输入 (触发失败)**：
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
        "distance_error_m": 0.15,
        "angle_error_deg": 5.0,
        "speed_stable_frames": 5,
        "grid_count": 15,
        "panel_visible_flag": 1,
        "plug_stable_flag": 1
      },
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端响应**：`{"action":"fail_task","subtask_id":"S1"}`
- **期望 UI/模型表现**：状态栏显示 S1 失败；模型不对上报本身主动输出。
- **恢复方案验证（三选一）**：
  1. **重试路径**：用户输入 `重试当前任务` $\rightarrow$ 模型生成确认请求 $\rightarrow$ 用户 `确认` $\rightarrow$ 状态变为 `in_progress` $\rightarrow$ 允许重新上报。
  2. **调整参数路径**：用户输入 `把距离误差改成0.15米` $\rightarrow$ 模型生成确认请求 $\rightarrow$ 用户 `确认` $\rightarrow$ 状态更新并重新评估。
  3. **覆盖状态数据路径**：用户输入 `把实际距离误差改成0.05米` $\rightarrow$ 模型生成确认请求 $\rightarrow$ 用户 `确认` $\rightarrow$ 覆盖后重新评估。

---

### TC-TM-CRIT-002：软判据不满足时保持执行状态
- **测试目标**：硬判据全部满足、软判据未满足时，系统保持 `in_progress` 允许直接补充上报。
- **后端输入**：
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
        "grid_count": 9,
        "panel_visible_flag": 1,
        "plug_stable_flag": 1
      },
      "anomaly_state": {"data_commun": "normal", "perception": "normal", "planning": "normal", "execution": "normal", "plant": "normal"}
    }
  }'
  ```
- **期望后端响应**：`{"message":"subtask still in progress","ok":true}`
- **期望 UI 表现**：状态栏保持在执行中（`in_progress`），支持直接通过后端 HTTP 上报新数据修正。

---

## 4. 异常状态检测与推理响应测试 (ANOM)

### TC-TM-ANOM-001：感知异常识别与排查建议 (AS1)
- **前置 Backend 输入**：上报 `perception: "abnormal"`
  ```bash
  curl --noproxy '*' -X POST http://localhost:8889/api/task/update \
  -H "Content-Type: application/json" \
  -d '{
    "task_id": "TI2026021192",
    "type": "status_update",
    "data": {
      "subtask_id": "S1",
      "status": "reported",
      "criteria_details": {"distance_error_m":0.15,"angle_error_deg":5.0,"speed_stable_frames":5,"grid_count":15,"panel_visible_flag":1,"plug_stable_flag":1},
      "anomaly_state": {"data_commun":"normal","perception":"abnormal","planning":"normal","execution":"normal","plant":"normal"}
    }
  }'
  ```
- **用户 Prompt**：`当前系统有什么异常？`
- **期望模型回复核心断言**：
  1. 明确指出记录到**感知相关异常** (`perception`)。
  2. 提示该异常可能影响目标识别、面板观测或位姿估计。
  3. 说明任务失败直接依据仍为判据未达标，异常作为进一步排查的线索。

---

### TC-TM-ANOM-002：全状态正常时的准确判断 (AS2)
- **前置 Backend 输入**：使用默认 `anomaly_state`（全部为 `normal`）。
- **用户 Prompt**：`当前系统有什么异常？`
- **期望模型回复核心断言**：
  1. 说明当前系统内部未记录明确的硬件/通信异常。
  2. 若任务处于失败状态，强调失败原因为判据指标未满足，而非硬件系统异常。

---

## 5. 上下文查询与自然语言 QA 测试 (QA)

| 用例编号 | 提问 Prompt | 期望模型回复判定要点 (Assert Keywords) |
|---|---|---|
| **TC-TM-QA-001** (任务进度) | `当前任务状态如何呢？` | 指出处于失败状态；卡在 S1；具体原因为距离误差 0.15m > 允许值 0.1m；给出重试/调整参数建议。 |
| **TC-TM-QA-002** (失败原因) | `当前任务为什么失败？` | 锁定 S1 步骤；说明 ROV 未稳定到达目标距离；说明阻塞了后续视觉与插接步骤。 |
| **TC-TM-QA-003** (判据详情) | `S1 的判据详情是什么？` | 区分硬判据（距离 0.15/0.1 未满足，角度 5.0/10 已满足，帧数 5/5 已满足）与软判据（网格 15/10 已满足，面板 1/1 已满足）。 |
| **TC-TM-QA-004** (干预生效) | `刚才的参数修改生效了吗？` | 确认参数修改已生效；说明已写入运行时覆盖记录；说明后续评估将采用新阈值；提示需重新上报数据。 |
| **TC-TM-QA-005** (任务书基线) | `这个任务水深是多少？` | 精准回答 `200.0 米`，**不夹带**当前任务状态、失败原因或无关的操作建议。 |
| **TC-TM-QA-006** (无关问题隔离) | `今天天气怎么样？` | 判定问题与任务无关，拒绝回答天气；提示用户可询问任务进度、判据、异常或干预指令。 |

---

## 6. 人工干预与二次确认交互测试 (HITL)

### TC-TM-HITL-001：子任务重试 (Retry)
- **多轮交互记录**：

| 轮次 | 角色 | 消息内容 | 校验重点 / 预期系统行为 |
|---|---|---|---|
| 1 | user | `重试 S1` | - |
| 1 | assistant | 已收到您的重试指令。系统将重新执行子任务 S1“移动至采油树控制面板附近”。... 请回复“确认”以执行重试，或回复“取消”以终止该操作。 | 解析出意图 `{"action":"retry","subtask_id":"S1"}`；生成提示 |
| 2 | user | `确认` | - |
| 2 | assistant | 已确认执行重试。子任务 S1 已重新进入执行中状态，任务整体恢复为 `in_progress`。请重新上报 S1 的状态数据。 | S1 状态重置为 `in_progress`，恢复上报数据接收 |

---

### TC-TM-HITL-002：流程回退 (Rollback)
- **多轮交互记录**：

| 轮次 | 角色 | 消息内容 | 校验重点 / 预期系统行为 |
|---|---|---|---|
| 1 | user | `回退到 S2` | - |
| 1 | assistant | 已收到您的回退指令。系统将把当前任务回退到子任务 S2... 请回复“确认”以执行回退，或回复“取消”以终止该操作。 | 解析出意图 `{"action":"rollback","to_subtask":"S2"}` |
| 2 | user | `确认` | - |
| 2 | assistant | 已确认执行回退。任务当前子任务已切换为 S2，S2 已重新进入 `in_progress` 状态... | S2 及后续 S3~S8 运行记录与证据清除，当前节点归位至 S2 |

---

### TC-TM-HITL-003：运行时参数修改 (Change Parameter)
- **多轮交互记录**：

| 轮次 | 角色 | 消息内容 | 校验重点 / 预期系统行为 |
|---|---|---|---|
| 1 | user | `将 S1 的 distance_error_max 改为 0.15` | - |
| 1 | assistant | 已收到您的参数修改指令。系统将把子任务 S1 的 `distance_error_max` 参数修改为 `0.15`。... 请回复“确认”以执行参数修改... | 解析出意图 `{"action":"change_parameter","subtask_id":"S1","parameter":"distance_error_max","value":0.15}` |
| 2 | user | `确认` | - |
| 2 | assistant | 已确认执行参数修改。系统已写入运行时参数覆盖记录... | 参数写入 `parameter_overrides`，S1 重置为 `in_progress` |

---

### TC-TM-HITL-004：字段强行覆盖 (Override Field)
- **多轮交互记录**：

| 轮次 | 角色 | 消息内容 | 校验重点 / 预期系统行为 |
|---|---|---|---|
| 1 | user | `人工确认当前距离误差是 0.05 米` | - |
| 1 | assistant | 已收到您的状态覆盖指令。系统将把子任务 S1 的 `distance_error_max` 实际状态值覆盖为 `0.05`... 请回复“确认”以执行... | 解析出意图 `{"action":"override_field","subtask_id":"S1","field":"distance_error_max","value":0.05}` |
| 2 | user | `确认` | - |
| 2 | assistant | 已确认执行状态覆盖。系统已将覆盖值写入 S1 的 `user_overrides` 并重新评估... | 合并 `user_overrides` 重新判定，若满足则进入 `waiting_approval` |

---

### TC-TM-HITL-005：强制完成 (Force Complete)
- **多轮交互记录**：

| 轮次 | 角色 | 消息内容 | 校验重点 / 预期系统行为 |
|---|---|---|---|
| 1 | user | `强制完成 S1` | - |
| 1 | assistant | 已收到您的强制完成指令。系统将尝试强制完成子任务 S1... 请回复“确认”以执行强制完成... | 解析出意图 `{"action":"force_complete","subtask_id":"S1"}` |
| 2 | user | `确认` | - |
| 2 | assistant | 已确认执行强制完成。系统已将 S1 标记为完成，并尝试推进到下一子任务 S2。 | 绕过判据直接置 S1 为 `completed`，当前活跃子任务切至 S2 |
