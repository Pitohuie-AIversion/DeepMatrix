# DeepMatrix 30页全景演示全案：全页内容、排版布局、AI生图提示词与演讲口播话术手册

> **版本更新说明（2026.7.21 互联网工程参照复核版）**：
> 本手册根据最新修改纪要要求进行深度重构：
> 1. **体系命名**：统一采用 **DeepMatrix** 常驻式水下无人作业体系。
> 2. **篇幅与结构扩展**：扩充至 **30 页** 架构，完整贯穿“现状瓶颈 ➔ 场景需求（分层阐述作业需求与经济/社会价值）➔ 引入常驻式无人系统概念 ➔ DeepMatrix 体系 ➔ 7大软件模块拆分 ➔ 场景闭环与工程落地”。
> 3. **架构与细节修正**：
>    - 底层执行端凸显“**定点作业区**”常驻执行机构。
>    - “**无人作业**”统一指水下现场无人、岸基人员监管；关键节点和高风险动作保留人工审批，不等同于全流程无人干预。
>    - 任务闭环机制（自然语言-理解-分解-调配）**单独成页**。
>    - 软件体系**精确拆分为 7 页**，包含控制策略中“柔性海星抓取 vs 坚硬石头工程切阀”的具体案例，以及推进器故障/通信链路掉线的异常归因。
>    - 硬件矩阵重点突出“**凤凰**”系列，去除非重点的“金牛座”描述。
>    - 视觉生图提示词去除“魔幻风”，强化**专业工业技术与真实工程渲染感**。
>    - 水下矩阵基站统一参考现有**海床机/凤凰座设备素材**的低矮贴底布局，禁止生成空间站、太空舱或悬浮科幻建筑。

---

## 🎨 视觉风格与 Prompt 通用视觉基调 (Style Guide)

```text
Style Keywords: Professional marine engineering render, Apple Keynote presentation dark aesthetics, dark titanium background (#121216), realistic underwater lighting, technical blue (#0066CC) and emerald green (#34C759) indicators, clean CAD-like 3D lines, glassmorphism UI overlay, clean minimalist composition, high-precision engineering visualization
```

### 交付与证据口径

- **能力状态统一标注**：`已验证`（有测试记录或验收材料）、`在研`（已有原型，尚未完成场景验收）、`规划`（目标架构或路线图能力）。未经证据确认，不使用“已实现”“确保”“完美闭环”等绝对措辞。
- **量化数据统一标注**：降本、提效、响应时间、知识产权数量和阶段成果必须在页面脚注注明数据来源、统计日期、基准工况及“实测值/测算值/目标值”。
- **安全边界统一表达**：大模型只负责意图解析、任务草案和方案解释；安全约束校验、关键节点人工审批及确定性控制器共同决定是否执行，大模型不直接向推进器或机械臂下发底层控制量。
- **生图使用原则**：AI 图只用于氛围背景、场景概念和无文字的工程示意；真实产品、测试现场、软件界面、专利与团队页面优先使用真实素材。所有设备编号、UI 文本、数据与图表均在 PPT 中后期叠加。
- **提示词平台说明**：下列英文提示词为 Midjourney/Flux 共用的画面主体描述；Midjourney 可另加 `--ar 16:9 --v 6`，Flux 请在生成界面设置 16:9，不直接粘贴 Midjourney 参数。
- **口播说明**：本手册中的口播为页面摘要；35 分钟完整版本以《DeepMatrix_完整演讲话术脚本.md》为准。

### 水下矩阵基站视觉硬约束

- **主造型参照**：以 `pic/robot-pic/凤凰座.png` 所示海床机的工程布局与尺度关系为主。基站必须是**低矮、宽体、贴近海床、重心低**的矩形工程设备，不得自由发挥成建筑或空间站。
- **结构语言**：采用宽幅矩形承载底盘、双侧承重结构、开放式金属桁架、上部低矮设备舱、外露管线/连接器/耐压模块、前部或侧部 AUV 导向滑轨与对接接口。固定式基站应将履带替换为**泥垫/防沉降底板、滑撬或吸力锚基础**，并保留海床机的低矮宽体比例。
- **真实海工细节**：按画面尺度选取牺牲阳极、API 风格导向柱、吊装耳/吊装接口、ROV 热插拔接口、光电飞线、可回收功能模块和检修可达空间。不得把全部细节堆在一个小型设备上；远景只保留轮廓与关键接口，近景/剖面再展示完整结构。
- **真实尺度**：设备高度应明显小于横向宽度；主体落在海床上，并表现承载、锚固、防沉降、吊装和维护逻辑。状态灯只能作为小面积工程指示灯，不得形成大面积霓虹光源。
- **对接逻辑**：机器人通过声学/光学标志或定位辅助接近，经开放式导向框、导向轨和机械限位完成最终对准；充电与数据交换发生在明确的对接接口处。不得使用机场跑道、火箭发射井或空间舱气闸逻辑。
- **概念边界**：泥垫、吸力锚、感应充电、导向柱等只作为真实工程构型参照，不代表 DeepMatrix 已完成定型。页面继续标注“在研/规划”，最终结构以产品设计和试验记录为准。
- **画面限制**：不出现人员居住舱、观景窗、圆顶、天线塔群、太阳能翼、旋转空间舱环、火箭喷口、悬浮平台或空中连廊；不把基站画成深海城市、宫殿、堡垒或航空母舰。
- **通用英文结构锚点**：`low-profile wide-body seabed machinery layout, rectangular load-bearing chassis, open industrial frame, low equipment housings, mud mat or skid foundation, optional suction anchor, sacrificial anodes, subsea guideposts and lifting interfaces, exposed power and communication flying leads, retrievable functional module, docking guide rails, realistic maintainable marine engineering proportions`
- **通用负面提示词（所有出现基站的页面均追加）**：`space station, spaceship, space habitat, sci-fi city, underwater palace, dome, observation windows, tall tower, floating platform, levitating structure, orbital ring, solar panels, rocket engine, fantasy architecture, oversized neon, impossible cantilever, human habitat`

### 互联网工程参照复核记录（采集于 2026-07-21）

- **Sealien 海床机/ROV 挖沟机**：[Cable/Pipeline Work ROV](https://www.sealien.net/whole-48.html)。官网显示其采用模块化底盘、履带/滑撬等行进构型并强调维护与运输模块化。因此本手册只继承其低矮宽体、承载底盘、设备舱和外露工程模块的视觉语言，不把履带直接复制到固定式基站。
- **Blue Logic 固定式海底对接基础**：[Subsea Docking Base](https://e-sea.bluelogic.no/main.aspx?artno=BB1965&page=article)。公开产品资料包含泥垫、吸力锚、牺牲阳极、API 17D 风格导向结构、吊装与 ROV 操作接口，说明固定基站必须具有明确的海底对接基础和安装维护逻辑。
- **Blue Logic 对接站系统构成**：[Subsea Docking Station Arrangement](https://e-sea.bluelogic.no/main.aspx?artno=BB4528&page=article)。公开资料将系统拆分为海底对接基础和可回收对接模块，并通过感应接口完成充电和数据交换；因此提示词采用“基础 + 可回收功能模块”，而不是一个封闭巨型舱体。
- **Saab Sabertooth 驻留系统**：[Sabertooth](https://www.saab.com/products/sabertooth)。官方说明对接站用于车辆驻留、充电、数据上传和任务下载，并支持长周期水下驻留；本手册据此保留保护框架和对接接口，但不延伸为载人居住空间。
- **Oceaneering Liberty 移动驻留系统**：[Liberty Resident System](https://www.oceaneering.com/rov-services/rov-systems/liberty-resident-system/)。官方将其描述为模块化、自包含、面向 ROV/AUV 的移动驻留对接站，说明“移动式”和“固定式”是两种不同构型。DeepMatrix 当前画面以固定海床式为主，不混入水面浮标、移动电源舱或其他未经确定的配置。

---

## 📄 30 页逐页全要素手册

---

### 第一部分：现状瓶颈与深海场景需求（P1–P7）

#### P1 封面页：DeepMatrix 常驻式水下无人作业体系

* **页面标题**：DeepMatrix——从“单机替代”到“体系赋能”的深海常驻无人作业新范式
* **页面可见内容与布局方案**：
  - **布局**：Apple 极简 Hero 封面卡片居中，深色渐变海床背景。
  - **文本**：主标题“DeepMatrix”、副标题“面向下一代水下作业·常驻型无人作业体系”、核心边界“水下现场无人 | 岸基人员监管 | 关键节点人工审批”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深海暗色海床上，一套参考海床机布局的 DeepMatrix 常驻基站位于定点作业区。主体为低矮宽体矩形底盘、开放式金属桁架和低位设备舱，牢固坐落在泥垫/滑撬式防沉降基础上；侧面设置 AUV 导向滑轨和对接接口。仅保留少量蓝绿色状态指示灯与克制的水声通信波纹，严禁空间站式圆舱、高塔和悬浮结构。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Professional 3D render of a fixed DeepMatrix resident seabed equipment base, explicitly based on a low-profile wide-body seabed machinery layout: rectangular load-bearing chassis, broad mud mat or skid foundation, open corrosion-resistant metal frame, low equipment housings, exposed subsea connectors, side AUV docking guide rails, firmly resting on dark ocean floor, low center of gravity, subtle cyan and emerald status indicators, realistic maintainable marine engineering proportions, CAD precision, restrained cinematic lighting; negative: space station, spaceship, sci-fi city, dome, observation windows, tall tower, floating platform, orbital ring, solar panels, fantasy architecture`
* **逐字口播话术**：
  > “尊敬的各位领导、专家、行业同仁：大家好！今天我汇报的主题是《DeepMatrix：从‘单机替代’到‘体系赋能’的深海常驻无人作业新范式》。面对深海开发向深水、远海与长期作业的延伸，我们提出 DeepMatrix 体系，旨在通过软硬件的颠覆性革新，推动水下作业由遥控单机走向智能常驻与体系化自治。”

---

#### P2 传统模式痛点：水面母船、高额船时费与人员风险

* **页面标题**：高依赖、高成本、高风险：传统水下作业的模式困局
* **页面可见内容与布局方案**：
  - **布局**：左框（水面依赖）：大型作业船与高昂租船日费；中框（人力限制）：专家/领航员现场 24h 遥控；右框（天气窗口）：受恶劣海况制约。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：恶劣海况下的水面支持船，长达上千米的脐带缆悬挂着 ROV 入水，控制舱内领航员疲惫地操作摇杆，凸显长链条与高风险。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Engineering photograph style: An offshore support vessel in rough sea conditions, sending umbilical tether to underwater ROV, split with inset view of tired human operators in control room staring at complex telemetry screens, realistic dark marine engineering lighting`
* **逐字口播话术**：
  > “传统水下作业高度依赖‘水面母船+脐带缆 ROV’。这带来三类结构性约束：一是高额船时费、燃料和现场保障成本；二是长时间遥操作对领航员经验与注意力要求极高；三是作业窗口明显受海况影响。结果是部署链条长、响应速度慢，难以经济地支撑高频、连续运维。”

---

#### P3 深海作业需求分析：四大战略场景的现实诉求

* **页面标题**：从深远海油气到新能源：水下常驻作业的四大现实需求
* **页面可见内容与布局方案**：
  - **布局**：四象限 Bento 布局：
    1. 深海油气水下采油树维护；2. 海上风电水下基桩与缆线巡检；3. 海底管网长期监测；4. 关键海事基础设施安全守护。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：四个典型水下作业场景的 3D 缩略示意图：水下防喷器、风电导管架、海底高压电缆与管道，表达全面覆盖的需求场景。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Four-quadrant 3D technical infographic showing subsea scenarios: subsea Christmas tree valve, offshore wind turbine jacket foundation, underwater pipeline, and subsea optical cable, clean engineering UI card style`
* **逐字口播话术**：
  > “从作业需求来看，深远海油气设施巡检、海上风电基础高频探伤、海底管线长程监测以及关键海事资产的安全维护，都需要一种能够长期待命、按需响应的水下作业力量。传统随船模式在高频、长期且连续的运维任务中面临明显的成本与响应约束。”

---

#### P4 经济与社会价值：颠覆成本结构与保障国家海洋安全

* **页面标题**：双轮驱动：DeepMatrix 体系的经济价值与安全效应
* **页面可见内容与布局方案**：
  - **布局**：双核价值卡片。左（经济价值）：减少母船常态待命、缩短部署链条、提升资产复用率；右（安全与社会价值）：减少人员海上暴露、提升关键水下设施的连续保障能力。量化数据仅在完成业主基准工况测算后展示，并标注“测算值/目标值”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：极简高对比度科技图标与图表展示。绿色箭头向下代表成本直线下降，蓝色升高的柱状图代表安全性与响应时效大幅提升。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Minimalist corporate 3D visualization: Green descending cost arrow chart contrast with blue soaring safety and efficiency graph, sleek titanium cards, professional enterprise UI`
* **逐字口播话术**：
  > “从经济与安全价值来看，DeepMatrix 的核心不是简单替换一台设备，而是减少母船常态待命与重复部署，缩短异常响应链条，并降低人员长期海上作业暴露。具体降本比例和响应提升幅度，需要结合水深、航程、任务频次与现有船队成本进行项目化测算；本页展示的是价值机制，而不是未经验证的承诺。”

---

#### P5 单机自动化局限：局部动作解决 vs 体系协同断层

* **页面标题**：单机自动化解决了局部动作，却没有解决连续作业
* **页面可见内容与布局方案**：
  - **布局**：左右对比图。左（单机瓶颈）：单台机器只能完成巡线或扫描；右（体系缺口）：跨装备失联、跨任务断层、经验无法跨周期沉淀。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：一台水下 AUV 在扫测管道（左），右侧多台机器人分散在海床，信号线路断裂闪红，代表协同失效。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Technical dual view: Left side showing single AUV scanning pipe with green laser line; Right side showing isolated subsea robots on ocean floor with broken red signal lines, clean CAD render`
* **逐字口播话术**：
  > “过去单机自动化试图解决问题，但单机自动化只解决了‘点’上的局部动作，比如单机巡航或固定对准；它解决不了‘面’上的连续作业。没有体系级的调度与重规划，机器人在遇到非预期的水流、遮挡或异常时依然会瘫痪，最终还是要靠人工接管。”

---

#### P6 常驻式作业六类系统约束：从能源到知识沉淀

* **页面标题**：常驻式水下无人作业面临六类系统性约束
* **页面可见内容与布局方案**：
  - **布局**：六边形防护网结构：1. 能源长期补给；2. 极弱水声通信；3. 异构装备协同；4. 水体环境不确定性；5. 复杂异常自愈；6. 经验与知识积累。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深海背景下的六边形工程约束网络，六个节点分别对应能源、通信、异构协同、环境不确定性、异常处置和知识沉淀；采用克制的 CAD 线框与状态色，不使用力场或魔幻光效。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `A restrained six-node subsea engineering constraint network on a dark ocean background, precise CAD linework, icons for power, acoustic communication, heterogeneous fleet, environmental uncertainty, fault handling and knowledge management, realistic technical visualization, no fantasy effects`
* **逐字口播话术**：
  > “实现水下常驻，必须同时回答六大约束：脱离母船后怎么供电？几十字节的水声带宽怎么传指令？不同品牌的装备怎么联动？浑浊水流下怎么看清？发生挂卡怎么自救？作业数据怎么沉淀？DeepMatrix 正是为此构筑的整体解决方案。”

---

#### P7 新范式提出：引入常驻式无人系统概念

* **页面标题**：常驻式无人作业新范式：人定义目标，系统组织作业
* **页面可见内容与布局方案**：
  - **布局**：新老范式对比。传统：人控制逐台机器的开关与轨迹 ➔ 新范式：人定义任务目标与安全规则，DeepMatrix 系统组织常驻装备集群自治完成。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：岸基操控室中，全息大屏显示自然语言指令被系统分解为派发给常驻海底机队的矢量任务链，体现高层级掌控感。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Futuristic subsea operations center UI: Operator setting mission boundaries on a glass monitor, triggering AI orchestration down to a resident subsea robot fleet, clean 3D isometric engineering render`
* **逐字口播话术**：
  > “因此，我们引入常驻式无人系统新范式。核心思想是：**人不再去精细操纵电机的转速或机械臂的每一个关节，而是定义高层目标与安全边界；由智能系统去理解意图、调度定点作业区内的常驻装备协同完成任务**。”

---

### 第二部分：DeepMatrix 体系架构与闭环机制（P8–P12）

#### P8 总体理念与颠覆性价值：软硬一体的智能变革

* **页面标题**：DeepMatrix 体系：常驻基础设施、硬件矩阵与任务智能
* **页面可见内容与布局方案**：
  - **布局**：核心定义公式：`DeepMatrix = 定点作业区常驻基础设施 + 水下机器人硬件矩阵 + SEAgent 软件任务智能`。页脚明确三者关系：DeepMatrix 是总体体系，水下机器人矩阵是执行资源，SEAgent 是任务智能层。标明：长期驻留、按需唤醒、异构协同、少人干预、风险可控。“无人作业”特指水下现场无人、岸基人员监管，高风险动作保留人工审批。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：高精度 3D 海底全景概念图。定点作业区中央是参考海床机布局的低矮宽体基站，采用矩形承载底盘、开放式工程框架、泥垫/滑撬式基础与侧向对接滑轨；水下机器人围绕其作业，细窄蓝色数据流表示通信关系。基站始终贴底，不出现空间站式建筑体量。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Professional 3D ocean engineering master shot: a fixed low-profile wide-body DeepMatrix seabed equipment base surrounded by Phoenix series robots, rectangular load-bearing chassis on a broad mud mat or skid foundation, open industrial frame, low equipment cabins, exposed connectors and side docking rails, firmly grounded on deep seabed, thin blue data links, realistic serviceable industrial proportions; negative: space station, spaceship, dome, tall tower, floating platform, underwater city, fantasy architecture, oversized neon`
* **逐字口播话术**：
  > “DeepMatrix 是一套软硬协同的闭环体系。它涵盖定点作业区基础设施、水下机器人硬件执行矩阵以及上层任务智能系统，使单机作业能力进入可编排、可监管的体系化闭环。”

---

#### P9 整体三层架构细化：定点作业区执行、环境认知与任务智能

* **页面标题**：DeepMatrix 三层总体架构与职责分工
* **页面可见内容与布局方案**：
  - **布局**：三层悬浮 Bento 架构：
    - 顶层：智能任务与认知系统（大模型、任务规划、知识库）；
    - 中层：环境理解与任务分配系统（世界模型、多机调度）；
    - 底层：定点作业区常驻执行端（水下机器人与海底对接站）。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：三层结构的 CAD 风格立体分解图，从顶层任务智能与知识节点、中层环境理解与任务分配，到底层水下定点作业区装备。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Three-tier exploded architectural 3D infographic: top mission intelligence and knowledge tier without a brain icon, middle environment understanding and task allocation tier, bottom resident subsea robotics and docking-station tier, clean metallic engineering style`
* **逐字口播话术**：
  > “DeepMatrix 架构分为清晰的三层：顶层是任务智能与知识系统，负责意图理解、方案解释与风险推演；中间层负责环境状态建模与多机任务分配；底层是常驻于定点作业区的水下机器人和海底对接站，三层在安全准入链内联动。”

---

#### P10 底层定点执行端：定点作业区常驻执行机构与海底对接站

* **页面标题**：定点作业区常驻执行端：为长期作业而生
* **页面可见内容与布局方案**：
  - **布局**：重点展示“定点作业区”（Resident Subsea Operations Area，项目定义）的常驻形态。基站造型必须参考 `pic/robot-pic/凤凰座.png` 的海床机布局：低矮宽体、矩形承载框架、双侧承重结构和上部低位设备舱；固定式版本以泥垫/防沉降底板、滑撬或吸力锚基础替代履带。用严谨的工程视角展现真实对接，不得生成空间站式主体。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下定点作业区基站采用海床机式低矮宽体布局，在海底平稳立足。宽幅泥垫/防沉降底板承托矩形金属框架，可见吸力锚套筒或滑撬基础、牺牲阳极、吊装接口和少量光电飞线；上部是低矮耐压设备舱与可回收功能模块，前侧设置开放式 AUV 导向框、导向滑轨、机械限位和非接触式补能接口。机器人从水平侧向缓慢驶入完成对接，符合真实安装、吊装和维护逻辑。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Photorealistic underwater engineering render of a fixed DeepMatrix docking base derived from low-profile seabed machinery: wide rectangular load-bearing chassis on a broad mud mat or skid foundation, optional suction-anchor sleeve, twin side structures, open corrosion-resistant truss frame, sacrificial anodes, subsea guideposts and lifting interfaces, low pressure housings, one retrievable functional module, restrained power and communication flying leads, open horizontal AUV approach frame, docking guide rails, mechanical stops and aligned inductive charging interface, robot entering slowly from the side, firmly grounded on sandy seabed, realistic installation and maintenance access; negative: space station, spacecraft hatch, launch bay, dome, windows, tall tower, floating or levitating structure, sci-fi building, buried giant bunker`
* **逐字口播话术**：
  > “底层执行端的核心是定点作业区常驻模式。我们围绕关键资产建立海底对接站与常驻执行机构，机器人平时停靠补能，收到经过审批的任务后按流程唤醒，从而减少频繁布放与回收的物流损耗。”

---

#### P11 上层任务闭环（单独成页）：自然语言到资源调配闭环

* **页面标题**：上层核心机制：自然语言交互到资源调配的安全闭环
* **页面可见内容与布局方案**：
  - **布局**：独立展示任务闭环流：自然语言输入 ➔ 意图与边界理解 ➔ 任务草案生成 ➔ 安全约束校验 ➔ 关键节点人工审批 ➔ 资源调配 ➔ 确定性控制器执行 ➔ 监控与归因。右侧附真实历史模块截图，并明确“大模型不直接控制执行机构”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：克制的工业任务编排界面，左侧为自然语言输入区，中间为任务逻辑树与安全准入门，右侧为机器人电量、位姿和调度表；图中不生成任何文字，文字由 PPT 后期叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Professional industrial mission orchestration dashboard, empty text input panel, task dependency graph, safety approval gate and multi-robot resource allocation matrix, dark titanium UI, realistic enterprise software design, no holograms, no generated text`
* **逐字口播话术**：
  > “我们把上层任务闭环单独成页呈现：从‘请检查防喷器 B3 阀门’开始，大模型负责理解意图并生成任务草案；安全约束模块校验工况，关键节点由人员审批，随后才由调度模块和确定性控制器执行。全流程可解释、可追溯，大模型不直接控制推进器或机械臂。”

---

#### P12 知识回溯与数据演进：每一次作业都让体系更聪明

* **页面标题**：闭环演进：历史作业数据沉淀与知识回溯能力
* **页面可见内容与布局方案**：
  - **布局**：数据流闭环。作业执行传感器日志/视频 ➔ 异常归因分析 ➔ 水下资产履历图谱 ➔ 反哺下一次任务规划决策。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下阀门 3D 模型旁弹出历史维修快照、激光扫描对比图与 AI 自动生成的推演结论，表现数据的持续累积。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `3D subsea digital twin with pop-up historical inspection logs, sonar cloud diffs, and automatic maintenance recommendations, enterprise knowledge platform view`
* **逐字口播话术**：
  > “闭环的终点是受控的知识回写。作业产生的声呐、视频与力控日志经过质量检查和人工确认后结构化存入资产库，为下一次相似工况提供检索、比对与决策参考；它提升知识复用效率，但不等同于未经审核的在线自学习。”

---

### 第三部分：水下机器人硬件矩阵与基础设施（P13–P15）

#### P13 水下机器人硬件矩阵总览：常驻式执行端家族

* **页面标题**：水下机器人硬件矩阵：常驻水下作业的执行底座
* **页面可见内容与布局方案**：
  - **布局**：使用 `pic/robot-pic/` 内真实产品图，按四张产品卡呈现：巡检 AUV（内部参数待确认）、观察级 ROV、工作级 ROV、Phoenix 600 ROV 挖沟机。海底对接站不作为 Phoenix 600 的产品属性，而在 P15 以“在研/规划基础设施”单独呈现。
  - **公开参考参数（采集于 2026-07-21）**：
    - 观察级 ROV：600 msw；有效载荷 ≥16 kg；框架提升能力 100 kg；空气中重量 160 kg；尺寸 1200 × 850 × 600 mm；5 自由度机械臂。
    - 工作级 ROV（官网参考配置）：4000 msw，可选 6000 msw；250 hp；有效载荷 350 kg；穿框提升力 4000 kg；空气中重量 4750 kg；尺寸 3.6 × 2 × 2 m；12 路以上通用液压工具接口。
    - Phoenix 600 ROV 挖沟机：额定 3000 m，用于海底电缆安装、埋设及其他海床干预作业；其余参数以项目技术协议为准。
    - 巡检 AUV：本轮未在 Sealien 官网检索到可直接对应的公开产品参数，页面标注“内部参数待确认”，不得自行补齐。
  - **参数口径**：官网技术参数均为公开参考值，不代表本项目最终配置；项目配置、验收指标和已验证状态须以技术协议与测试记录为准。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深色钛金属展台与克制的海洋工程灯光背景，中央区域留空，用于后期放置真实水下机器人产品抠图；不生成机器人、不生成品牌文字。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Empty dark titanium product showcase stage for subsea robotics, restrained marine engineering lighting, precise floor grid, four clean placement zones, premium corporate presentation background, no robots, no logos, no text`
* **逐字口播话术**：
  > “硬件方面，本页采用真实产品素材与 Sealien 官网公开参考参数。观察级 ROV 的公开深度等级为 600 米、有效载荷不低于 16 千克；工作级 ROV 的官网参考配置为 4000 米、可选 6000 米、250 马力和 350 千克有效载荷；Phoenix 600 是额定 3000 米的 ROV 挖沟与埋缆系统。巡检 AUV 的公开参数尚未核实，因此保留‘内部参数待确认’。这些数据用于能力说明，最终项目配置仍以技术协议和测试记录为准。”

---

#### P14 异构协作与作业链覆盖：从广域扫测到工程干预

* **页面标题**：能力互补：覆盖扫测、复核、工程干预与复检
* **页面可见内容与布局方案**：
  - **布局**：横向任务链：广域探测（巡检 AUV）➔ 近场高清复核（观察级 ROV）➔ 工程干预（工作级 ROV，关键动作经人工审批）➔ 闭环复检（AUV/ROV）。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下任务全流程横向渲染全景：AUV 水中扫测、轻型 ROV 灯光复核、重型 ROV 用机械臂旋转阀门，线条流畅自然。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Horizontal underwater mission chain render: AUV scanning pipe, Light ROV spotlight inspecting valve, Heavy ROV turning handle with robotic arm, CAD realism`
* **逐字口播话术**：
  > “水下机器人装备分工明确：AUV 负责大范围扫描，轻型 ROV 负责近场近距离光学/声呐复核，重型 ROV 携工具完成强力切阀或清理，形成了完整的工程能力梯队。”

---

#### P15 定点作业区基础设施与能源通信保障：长期驻留的物理基石

* **页面标题**：定点作业区基础设施
* **页面可见内容与布局方案**：
  - **布局**：海底对接站概念解剖图以海床机低矮宽体底盘为母型，并按“固定海底对接基础 + 可回收功能模块”拆分。在矩形承载框架内标出泥垫/滑撬式防沉降结构、可选吸力锚接口、非接触式感应充电接口、水声通信中继、耐压边缘计算模块、吊装接口与维护可达空间。明确标注“DeepMatrix 在研/规划基础设施，非 Phoenix 600 产品参数”，各能力按“已验证/在研/规划”标注状态。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：海床机式低矮基站的工程切面 3D 渲染。宽幅泥垫/滑撬基础和矩形承载框架负责防沉降与安装，可见吸力锚接口、牺牲阳极、导向柱和吊装点；框架内以“固定海底对接基础 + 可回收功能模块”分层布置低位耐压设备舱、感应充电组件、水声通信模块、光电飞线与 ROV 可操作连接器。前部开放式 AUV 导向滑轨与机械限位清晰，绿色仅用于小面积接口状态指示。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Detailed CAD section render of a low-profile fixed DeepMatrix seabed docking system, clearly divided into seabed docking base and retrievable docking module: broad mud mat or skid foundation, optional suction-anchor interface, wide rectangular load-bearing chassis, open corrosion-resistant truss frame, sacrificial anodes, API-style guideposts, lifting receptacles, low pressure housings, accessible ROV hot-stab and subsea connectors, restrained optical and electrical flying leads, compact acoustic communication module, aligned inductive charging interface, open horizontal AUV guide rails and mechanical stops, realistic installation and maintenance clearances, subtle green interface indicator only; negative: space station, space habitat, dome, observation windows, tower, floating platform, fantasy building, giant glowing reactor, sealed human habitat`
* **逐字口播话术**：
  > “定点作业区基础设施承担停靠、补能、通信中继与边缘计算。这里需要区分已验证模块和规划能力：对已经完成样机测试的部分给出实测指标；尚处于集成阶段的能力明确标注‘在研’，避免把目标架构表述为既成事实。”

---

### 第四部分：DeepMatrix 软件体系七大模块详解（P16–P22，拆分为7页）

#### P16 软件模块 1：自然语言交互系统

* **页面标题**：01. 海洋工程领域知识增强的自然语言交互系统
* **页面可见内容与布局方案**：
  - **布局**：对话式 UI 界面展示。操作员输入“检查 2 号防喷器渗漏情况”，系统自动补全参数并询问“是否同时调用近场高清摄像头？”
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深色工业级 Chatbot 界面，带有水下工程专业术语知识补齐库与安全反问确认机制框。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Enterprise AI Chatbot UI dashboard: Prompt window showing subsea domain LLM conversation, technical parameter auto-fill card, clean dark design`
* **逐字口播话术**：
  > “**软件模块 1 是自然语言交互系统**。我们通过海洋工程领域语料、设备参数和作业规程增强专业理解能力，操作员用中文或英文提出任务需求后，系统识别资产与作业对象，并主动反问补充缺失的关键约束。”

---

#### P17 软件模块 2：世界模型与环境认知

* **页面标题**：02. 世界模型与环境认知：状态预测与辅助准入
* **页面可见内容与布局方案**：
  - **布局**：多模态融合 ➔ 世界模型状态预测 ➔ 准入判断输出。说明如何预测推进器尾流、工具接触或机器人运动对泥沙遮挡与碰撞风险的影响。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：浑浊水体中，世界模型通过声呐点云预测出未来 5 秒的泥沙扩散遮挡区，并在 HUD 上标出红色禁止进入区域。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Subsea world model visual: Sonar point cloud predicting sediment plume dispersion zone after robot thruster burst, red warning barrier on HUD, high-tech AI perception`
* **逐字口播话术**：
  > “**软件模块 2 为世界模型与环境认知**。在浑浊水下，系统融合视觉、声呐和运动状态，评估推进器尾流、工具接触与机器人运动可能带来的泥沙遮挡和碰撞风险，为任务准入提供辅助依据。”

---

#### P18 软件模块 3：面向集群的多机器人任务分配

* **页面标题**：03. 面向集群的多机器人任务分配与人工调配逻辑
* **页面可见内容与布局方案**：
  - **布局**：多机甘特图与时空拓扑图。展示任务解析模块生成约束后，调度器如何综合电量、距离、航程、载荷和通信窗口，为 AUV 与 ROV 生成候选任务方案，并保留人工调整入口。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：多机器人任务甘特图与 3D 水下路由节点图，展示候选路径、能源约束、冲突检查和人工调整入口；求解时间仅在完成统一算例测试后叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Multi-robot scheduling Gantt chart over a precise 3D subsea map, candidate allocation paths for AUV and ROV, constraint and approval panels, clean technical UI, no generated text`
* **逐字口播话术**：
  > “**软件模块 3 是多机器人任务分配系统**。面对集群作业，它综合考虑电量、载荷、距离和通信窗口，利用约束优化或学习型策略生成候选方案，再通过冲突检查和人工审核确定执行计划。除非已有基准测试，不宣称固定秒级或全局最优。”

---

#### P19 软件模块 4：基于对象特性的智能控制策略

* **页面标题**：04. 基于对象特性的智能控制策略：柔性、刚性与阀门操作
* **页面可见内容与布局方案**：
  - **布局**：**强对比举例说明**（根据纪要要求）：
    - 案例 A（柔性生物/绳缆）：抓取“柔性海星/软质缆线” ➔ 触发高灵敏度顺应性自适应力控；
    - 案例 B1（刚性物体）：抓取石块或刚性构件 ➔ 采用较高刚度的位置—力混合控制并限制夹持力；
    - 案例 B2（金属阀门）：执行阀门旋拧 ➔ 采用对准控制、扭矩控制与过载保护。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：双画面对比：左边机械手轻柔接触海星或软质缆线，右边重型机械臂对准并旋拧金属阀门。画面只呈现传感器色块和控制模式差异，具体数值由 PPT 根据实测数据后期叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Dual split comparison of robotic gripper: Left side showing delicate compliance force control grabbing a flexible starfish (green light HUD 2.5N force); Right side showing heavy duty arm rigidly turning a hard steel valve (blue light HUD 50Nm torque), photorealistic CAD style`
* **逐字口播话术**：
  > “**软件模块 4 是基于对象特性的智能控制策略**。面对海星或软质缆线，系统采用低刚度顺应力控制并限制接触力；面对刚性构件时采用位置—力混合控制；执行金属阀门旋拧时，再结合对准、扭矩和过载保护。不同对象对应不同控制目标，不能简单归为同一种大扭矩策略。”

---

#### P20 软件模块 5：子任务流程管理与保护

* **页面标题**：05. 子任务流程管理：全节点观测、校验与保护
* **页面可见内容与布局方案**：
  - **布局**：流程节点保护图。针对“勘察—对准—测算—切阀”各个节点，设置前置校验判据与安全边界保护，防止盲目误操作。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下管道测算流程 HUD，带有打勾的前置条件检查列表与防误触警示光轮。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Subsea pipeline inspection process UI: Step-by-step checklist nodes with green checkmarks, safety boundary enforcement rings around robotic tool, technical design`
* **逐字口播话术**：
  > “**软件模块 5 负责子任务流程管理**。在勘察、测算等关键工序中，系统设立了严格的节点性观测与安全保护线，前置条件不满足绝不盲目触发下一步。”

---

#### P21 软件模块 6：异常处理与降级机制拆解

* **页面标题**：06. 异常处理与降级机制：推进器与通信故障拆解
* **页面可见内容与布局方案**：
  - **布局**：**具体故障拆解**（根据纪要要求）：
    - 故障 A：推进器异常卡死 ➔ 故障隔离、剩余推力重分配、任务中止；具备返航能力则返航，否则按机型进入安全保持或应急回收模式；
    - 故障 B：通信链路掉线 ➔ 进入预设失联策略。AUV 可按任务配置返航、等待或应急上浮；ROV 按缆控状态、剩余推力和回收流程处置，不笼统采用“定时上浮”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下机器人推进器红字报错“Motor #3 Stalled”，HUD 实时显示力矩重分配与退回定点作业区的自主降级路径。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Diagnostic anomaly handling UI: Subsea ROV thruster error warning 'Motor #3 Fault', showing real-time thrust vector compensation and autonomous fallback path toward a low-profile wide-body seabed machinery docking base icon, rectangular grounded chassis, no architectural or space-station form`
* **逐字口播话术**：
  > “**软件模块 6 是异常处理机制**。针对推进器卡滞与通信失联，系统先进行检测、隔离和风险分级，再根据 AUV、观察级 ROV 或工作级 ROV 的不同能力执行返航、安全保持、应急上浮或人工回收等预案。页面必须标明哪些策略已经测试，哪些仍在仿真或规划阶段。”

---

#### P22 软件模块 7：水下资产与海事知识库支持底座

* **页面标题**：07. 水下资产与海事知识库：系统的知识底座
* **页面可见内容与布局方案**：
  - **布局**：知识库支持底座架构：集成机器人硬件参数库、水文流速历史数据库、海事作业规程与专家故障案例库。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：底座式知识库架构图，上面连接着环境感知与策略模块，里面滚动着海事水文数据与机械参数手册。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Knowledge base foundation 3D render: Showing oceanographic hydrology data streams, robot tech specs, and maritime regulation databases supporting the upper AI brain`
* **逐字口播话术**：
  > “**软件模块 7 是水下知识库**。它融合了机器人自身力学参数、当地海域水文规律与海事作业标准规程，作为整个 DeepMatrix 系统的坚实支持底座。”

---

### 第五部分：场景闭环、路线验证与开放合作（P23–P30）

#### P23 典型场景演练（1）：常规周期巡检与定点作业区唤醒

* **页面标题**：场景闭环（1）：周期任务下发与定点作业区机器人按需唤醒
* **页面可见内容与布局方案**：
  - **布局**：时间步 1 ➔ 2：驻留节点收到周期计划 ➔ 海床机式基站解除机械锁止，巡检 AUV 沿开放式水平导向滑轨驶离对接位并开展巡线。不得使用“舱门打开/从空间舱出舱”的视觉语言。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：低矮宽体、牢固贴底的海床机式基站解除机械锁止，黄色巡检 AUV 从前侧开放式水平导向滑轨平稳驶离。基站坐落在泥垫/滑撬基础上，具有矩形承载框架、低位可回收功能模块、少量外露光电飞线、牺牲阳极、导向柱和吊装接口；没有封闭舱门、圆舱或高塔。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `A yellow Phoenix AUV departing from the open horizontal guide rails of a low-profile wide-body fixed DeepMatrix seabed docking base, mechanical lock released, broad mud mat or skid foundation, rectangular load-bearing chassis, open industrial frame, low retrievable equipment module, sacrificial anodes, subsea guideposts, lifting interfaces, restrained power and communication flying leads, firmly grounded on seabed, realistic underwater work lights and hydrodynamics; negative: opening spacecraft hatch, space station, launch bay, dome, windows, tall tower, floating platform, fantasy architecture, giant enclosed garage`
* **逐字口播话术**：
  > “下面进入场景演示。第一阶段：定点作业区基站接收周期计划，巡检 AUV 从停靠补能状态被自动唤醒，解除机械锁止后沿开放式导向滑轨驶离对接位，开启大范围管道扫测。”

---

#### P24 典型场景演练（2）：突发渗漏异常归因与重规划

* **页面标题**：场景闭环（2）：异常识别、风险评估与作业重规划
* **页面可见内容与布局方案**：
  - **布局**：时间步 3 ➔ 4：AUV 在边缘端识别疑似渗漏 ➔ 通过弱水声链路回传压缩事件摘要、置信度与位置 ➔ SEAgent 生成复核与处置建议 ➔ 人员完成关键节点审批 ➔ 观察级或工作级 ROV 按需出动。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：AUV 前向声呐发现疑似油气渗漏羽流，高亮警示框浮现；右侧 SEAgent 任务编排界面生成近场复核建议，并在人员审批后形成观察级或工作级 ROV 的候选任务。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Subsea oil leak review workflow: forward-looking sonar detects a suspected plume near a pipeline, restrained warning overlay with confidence and location, SEAgent mission-orchestration dashboard proposes a near-field verification task awaiting human approval, observation-class and work-class ROV shown only as candidate resources, realistic CAD engineering style, no brain icon, no automatic rescue command`
* **逐字口播话术**：
  > “第二阶段：AUV 在边缘端识别疑似渗漏，通过弱水声链路回传压缩事件摘要、置信度和位置。SEAgent 结合资产履历生成复核与重规划建议；关键处置节点经人员审批后，再调度合适的 ROV 前往现场。”

---

#### P25 典型场景演练（3）：自适应关阀与多机协同闭环

* **页面标题**：场景闭环（3）：多机协同工程干预、复检与履历入库
* **页面可见内容与布局方案**：
  - **布局**：时间步 5 ➔ 6：工作级 ROV 在审批和安全联锁后旋紧或关闭阀门 ➔ 观察级 ROV/AUV 按场景完成复检 ➔ 报告经质量检查后归档入库。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：工作级 ROV 机械臂精细拧紧防喷器阀门，四周流速恢复正常，绿光打勾完成任务。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Subsea heavy ROV manipulator arm successfully tightening a yellow Christmas tree valve, green completion checkmark HUD, cinematic lighting`
* **逐字口播话术**：
  > “第三阶段：工作级 ROV 在安全联锁和人工审批后执行阀门对准与扭矩控制；观察级 ROV 或 AUV 根据现场条件完成复检。日志、影像与力矩曲线通过质量检查后写入资产履历，形成可审计的任务闭环。”

---

#### P26 视频能力展示：现场测试与技术能力多媒体

* **页面标题**：实测验证：水池与现场测试视频展示
* **页面可见内容与布局方案**：
  - **布局**：内嵌真实视频播放卡片，展示 SEAgent 1.0 闭环控制与水池抓取素材；旁边列出测试日期、环境、任务、指标和结果。只有在确认素材确为海试后才使用“海试”标签。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：不生成测试画面。使用真实视频截图作为主体，AI 仅生成深色钛金属媒体展板背景；响应时间、定位精度等指标必须取自测试记录后再叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Empty dark titanium media showcase layout with a large central video frame, four clean metadata cards for test date, environment, metric and result, premium corporate presentation background, no footage, no telemetry values, no generated text`
* **逐字口播话术**：
  > “请看视频展示。这里呈现的是 SEAgent 1.0 与机器人控制接口的真实测试记录。请同时关注页面标出的测试条件和结果边界：它证明了当前已经验证的能力，也清楚区分尚待海上场景验证的部分。”

---

#### P27 分阶段工程路线图：从数字孪生到商业驻留

* **页面标题**：工程路线：从数字孪生、样机测试到商业常驻
* **页面可见内容与布局方案**：
  - **布局**：5 阶段天梯图，并在每阶段下方给出验收门槛和证据编号：
    1. 仿真数字孪生（完成状态待验收材料确认）；2. 单机算法与接口（完成状态待测试报告确认）；3. 定点作业区与海底对接站试验场闭环验证（在研）；4. 典型海域示范（规划）；5. 7×24 商业常驻（目标）。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：5 节点立体工程里程碑天梯图，前两个节点显示绿色已完成打勾，第三个节点显示蓝光在研。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `3D technical milestone diagram: 5 glowing step nodes with status indicators for completed, in-progress, and future subsea autonomy phases`
* **逐字口播话术**：
  > “我们制定了五阶段工程路线，并为每个阶段设置可验收的退出条件。已经具备测试记录的能力标为‘已验证’，正在集成的标为‘在研’，典型海域示范和 7×24 商业常驻标为‘规划/目标’，避免把路线图目标当作现有能力。”

---

#### P28 团队、成果与知识产权积累：扎实的研发底座与工程基因

* **页面标题**：深海智人：水下机器人研发、测试与知识产权底座
* **页面可见内容与布局方案**：
  - **布局**：企业实力 Bento：成立时间与地点、知识产权、自研水下推进器与控制台、测试设施。全部使用真实照片或证书缩略图，并在脚注注明统计口径、统计日期和可核验材料；“250+”仅在完成清单核验后保留。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：不生成实验室、团队或证书主体。AI 仅提供深色企业实力页面背景，主体使用真实研发中心照片、测试设施照片及知识产权清单摘要。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Empty premium corporate R&D evidence board, dark titanium bento layout with clean placeholders for real laboratory photos, test facility images and intellectual-property summary, no fabricated people, no certificates, no generated text`
* **逐字口播话术**：
  > “本页展示的是 DeepMatrix 的组织与工程基础，包括机器人研制、测试设施、算法团队和知识产权积累。成立时间、知识产权数量及设施能力以现场核验后的资料为准，并在页脚给出统计日期与口径。”

---

#### P29 开放合作与生态共建：联合研发与场景示范

* **页面标题**：共建生态：开放接口、联合验证与示范应用
* **页面可见内容与布局方案**：
  - **布局**：合作矩阵：1. 科研课题联合申报；2. 油气/风电场景现场示范；3. 水下标准化接口制定；4. 海洋人才共育。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深海智人智能软件平台向能源业主与科研院所开放 API 接口的全息连接图，表达开放合作共赢。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Open ecosystem network 3D render: Central software API platform connecting to offshore energy partners and research institutes`
* **逐字口播话术**：
  > “DeepMatrix 是一套开放的生态。我们期待与油气巨头、风电业主、科研院所展开合作，共享标准化接口，共同在真实场景中验证并完善这一新范式。”

---

#### P30 结语落点：升级海底作业组织方式

* **页面标题**：智慧深海，赋能未来：共同开启海底无人作业新阶段
* **页面可见内容与布局方案**：
  - **布局**：震撼的海底大屏视觉。核心金句：“DeepMatrix 要升级的，是海底作业的组织方式”。底部标注深海智人官网 `www.sealien.net` 与联系方式。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：无自然光的深海海床全景，参考海床机布局的低矮宽体常驻基站牢固坐落在泥垫/滑撬式基础上，矩形工程框架、低位设备舱和侧向对接滑轨清晰可辨；水下机器人由真实作业灯和微弱蓝色状态灯照亮，远处逐渐沉入黑暗。宏大感来自作业尺度和环境纵深，而不是空间站式建筑。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Majestic realistic deep-sea floor with no sunlight, a fixed low-profile wide-body DeepMatrix seabed machinery base firmly grounded beside a robot fleet, rectangular load-bearing frame on a broad mud mat or skid foundation, low equipment housings and side docking rails, illuminated only by practical work lights and subtle blue status indicators, dark water fading into distance, cinematic but physically plausible marine engineering scale; negative: space station, underwater city, dome, tower, floating habitat, orbital ring, fantasy architecture, oversized neon`
* **逐字口播话术**：
  > “各位领导、各位专家，DeepMatrix 要升级的，是整个海底作业的组织方式。让我们携手推动深海作业走向长期驻留、异构协同与体系自治！感谢大家！”
