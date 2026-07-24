# DeepMatrix 30页全景演示全案：全页内容、排版布局、AI生图提示词与演讲口播话术手册（工程真实校正版）

> **版本更新说明（2026.7.21 工程真实性审校版）**：
> 本手册根据最新修改纪要要求进行深度重构：
> 1. **体系命名**：统一采用 **DeepMatrix** 常驻式水下无人作业体系。
> 2. **篇幅与结构扩展**：扩充至 **30 页** 架构，完整贯穿“现状瓶颈 ➔ 场景需求（分层阐述作业需求与经济/社会价值）➔ 引入常驻式无人系统概念 ➔ DeepMatrix 体系 ➔ 7大软件模块拆分 ➔ 场景闭环与工程落地”。
> 3. **架构与细节修正**：
>    - 底层执行端凸显“**定点作业区**”常驻执行机构。
>    - “**无人作业**”统一指水下现场无人、岸基人员监管；关键节点和高风险动作保留人工审批，不等同于全流程无人干预。
>    - 任务闭环机制（自然语言-理解-分解-调配）**单独成页**。
>    - 软件体系**精确拆分为 7 页**，控制策略案例改为“柔性测试件/软质缆线 vs 标准化阀门接口”，避免以活体海星作为常规工业抓取对象；异常处置明确区分 AUV 与缆控 ROV。
>    - 硬件矩阵只使用可核验的 Sealien 实际产品与真实抠图；Phoenix 600 明确为 ROV 挖沟/埋缆系统，不再被描述成海底对接站或 AUV 系列。
>    - 视觉生图提示词去除“魔幻风”，强化**专业工业技术与真实工程渲染感**。
>    - 水下矩阵基站采用**海床机式低矮贴底比例**，但明确为 DeepMatrix 规划中的“海床驻留/对接基站”概念，不把 Phoenix 600 履带式 ROV 挖沟机直接改造成固定基站。

---

## 🎨 视觉风格与 Prompt 通用视觉基调 (Style Guide)

```text
Style Keywords: Professional marine engineering render, Apple Keynote presentation aesthetics, luminous ocean-blue gradient background (#0B5FA5 / #0A4F86 / #073A63), clearly visible seabed texture, realistic underwater work lighting, technical cyan (#35B8FF) and restrained emerald green (#34C759) indicators, clean CAD-like 3D lines, clean minimalist composition, high-precision engineering visualization, avoid near-black crushed shadows
```

### 交付与证据口径

- **能力状态统一标注**：`已验证`（有测试记录或验收材料）、`在研`（已有原型，尚未完成场景验收）、`规划`（目标架构或路线图能力）。未经证据确认，不使用“已实现”“确保”“完美闭环”等绝对措辞。
- **量化数据统一标注**：降本、提效、响应时间、知识产权数量和阶段成果必须在页面脚注注明数据来源、统计日期、基准工况及“实测值/测算值/目标值”。
- **安全边界统一表达**：大模型只负责意图解析、任务草案和方案解释；安全约束校验、关键节点人工审批及确定性控制器共同决定是否执行，大模型不直接向推进器或机械臂下发底层控制量。
- **生图使用原则**：AI 图只用于氛围背景、场景概念和无文字的工程示意；真实产品、测试现场、软件界面、专利与团队页面优先使用真实素材。所有设备编号、UI 文本、数据与图表均在 PPT 中后期叠加。
- **设备真实性原则**：凡页面出现 Sealien 机器人，必须使用真实产品 PNG/照片抠图或以该实物图作为严格图像参考；AI 不得自行改造外形、颜色、推进器数量、机械臂或履带结构。未知型号只写“概念载体”，不得伪装成公司产品。
- **接口真实性原则**：产品外观图只能证明外形，不能证明对接、充电、锁止、传感器或工具接口。未取得车辆三维尺寸、质心、接口控制文件和载荷边界前，只能画“概念导向包络/预留接口”，不得声称与现有 Sealien 车辆兼容。
- **提示词平台说明**：下列英文提示词为 Midjourney/Flux 共用的画面主体描述；Midjourney 可另加 `--ar 16:9 --v 6`，Flux 请在生成界面设置 16:9，不直接粘贴 Midjourney 参数。
- **口播说明**：本手册中的口播为页面摘要；35 分钟完整版本以《DeepMatrix_完整演讲话术脚本.md》为准。

### 水下矩阵基站视觉硬约束

- **主造型参照**：用户提供的 `凤凰座.png` 只用于参考海床工程装备的**低矮、宽体、贴底、低重心**比例。Phoenix 600 本体是 ROV 挖沟/埋缆系统，不是固定对接站；DeepMatrix 基站必须作为独立的“海床驻留/对接基站（规划）”表达，不得直接复制其履带、挖沟机构或产品铭牌。
- **结构语言**：采用宽幅矩形承载底盘、开放式金属桁架、低位设备舱、外露管线/连接器/耐压模块与车辆专用对接接口。基础形式必须按场址岩土与安装方案**三选一或组合论证**：泥垫/防沉降底板、滑撬、吸力锚；不得在同一概念图中把所有基础形式机械堆叠。
- **真实海工细节**：按画面尺度选取牺牲阳极、海底导向柱、吊装接口、ROV 热插拔接口、光电飞线、可回收功能模块和检修可达空间。只有在完成接口设计/验证后才可标注“API 17D/ISO 13628 兼容”；概念图使用“标准化导向/吊装接口”措辞。不得把全部细节堆在一个小型设备上。
- **真实尺度**：设备高度应明显小于横向宽度；主体落在海床上，并表现承载、锚固、防沉降、吊装和维护逻辑。状态灯只能作为小面积工程指示灯，不得形成大面积霓虹光源。
- **对接逻辑**：机器人通过惯导/DVL、声学定位和近距视觉或光学标志逐级接近，经与具体车辆几何匹配的导向框、导向轨和机械限位完成最终对准；充电与数据交换发生在明确且已对准的接口处。不得画成适配所有机器人的“万能车库”。
- **供能与通信链路**：每一张驻留基站图都必须能解释能量与数据从哪里来。可选方案仅包括经论证的海底基础设施电缆/脐带、与水面浮标或平台连接的下行链路、或标注容量和维护周期的自包含电池模块；不得表现无限能源。远程通信链路需明确为海底基础设施、浮标/平台中继或水声低速链路之一。
- **概念边界**：泥垫、吸力锚、感应充电、导向柱等只作为真实工程构型参照，不代表 DeepMatrix 已完成定型。页面继续标注“在研/规划”，最终结构以产品设计和试验记录为准。
- **画面限制**：不出现人员居住舱、观景窗、圆顶、天线塔群、太阳能翼、旋转空间舱环、火箭喷口、悬浮平台或空中连廊；不把基站画成深海城市、宫殿、堡垒或航空母舰。
- **通用英文结构锚点**：`low-profile wide-body seabed machinery layout, rectangular load-bearing chassis, open industrial frame, low equipment housings, mud mat or skid foundation, optional suction anchor, sacrificial anodes, subsea guideposts and lifting interfaces, exposed power and communication flying leads, retrievable functional module, docking guide rails, realistic maintainable marine engineering proportions`
- **通用负面提示词（所有出现基站的页面均追加）**：`space station, spaceship, space habitat, sci-fi city, underwater palace, dome, observation windows, tall tower, floating platform, levitating structure, orbital ring, solar panels, rocket engine, fantasy architecture, oversized neon, impossible cantilever, human habitat`

### 互联网工程参照复核记录（采集于 2026-07-21）

- **Sealien 海床作业装备/ROV 挖沟机**：[Cable/Pipeline Work ROV](https://www.sealien.net/whole-48.html)。官网显示其采用模块化底盘、履带/滑撬等行进构型并强调维护与运输模块化。因此本手册只继承其低矮宽体、承载底盘、设备舱和外露工程模块的视觉语言，不把该产品或履带直接复制为固定对接基站。
- **Blue Logic 固定式海底对接基础**：[Subsea Docking Base](https://e-sea.bluelogic.no/main.aspx?artno=BB1965&page=article)。公开产品资料包含泥垫、吸力锚、牺牲阳极、API 17D 风格导向结构、吊装与 ROV 操作接口，说明固定基站必须具有明确的海底对接基础和安装维护逻辑。
- **Blue Logic 对接站系统构成**：[Subsea Docking Station Arrangement](https://e-sea.bluelogic.no/main.aspx?artno=BB4528&page=article)。公开资料将系统拆分为海底对接基础和可回收对接模块，并通过感应接口完成充电和数据交换；因此提示词采用“基础 + 可回收功能模块”，而不是一个封闭巨型舱体。
- **Saab Sabertooth 驻留系统**：[Sabertooth](https://www.saab.com/products/sabertooth)。官方说明对接站用于车辆驻留、充电、数据上传和任务下载，并支持长周期水下驻留；本手册据此保留保护框架和对接接口，但不延伸为载人居住空间。
- **Oceaneering Liberty 移动驻留系统**：[Liberty Resident System](https://www.oceaneering.com/rov-services/next-generation-subsea-systems/liberty-resident-system/)。官方公开其 550 kWh 自包含电池，并列出集成浮标、平台下行链路或海底基础设施连接等通信路径。说明“长期驻留”必须同时画清供能和通信边界；移动式与固定式为不同构型。
- **Sealien Phoenix 600 身份核验**：[Phoenix 600 ROV Trencher](https://www.sealien.net/newsInfo-176.html)。官网明确其由 ROV 挖沟机、LARS 与控制舱组成，额定 3000 m，用于海底电缆安装、埋设和海床干预；不得把它写成海底对接基站或 AUV。
- **工作级 ROV 布放链路**：[Oceaneering Momentum Electric ROV](https://www.oceaneering.com/rov-services/rov-systems/momentum-electric-rov/)。官方仍明确使用 tether、TMS、umbilical 与 LARS，故船上布放图必须体现 A 架/LARS 与 TMS/cage/top-hat 等工程链路。
- **水声通信速率不是固定“几十字节”**：[EvoLogics PRO 48/78](https://www.evologics.com/underwater-acoustic-modem/pro-48-78) 在最佳条件下标称最高 31.2 kbit/s、且明确受环境影响；不同频段、距离和噪声条件下差异很大。因此统一改写为“低带宽、高时延、环境敏感/可能间歇”。
- **水下激光为近距测量手段**：[Voyis Insight Pro](https://voyis.com/insight-pro/) 的公开扫描距离为 1.5–15 m。广域管线巡检优先画侧扫声呐、多波束或 SAS；只有近距精测画面才使用激光线。
- **阀门干预应使用专用接口与反馈**：[Oceaneering Class 1–4 Torque Tool](https://www.oceaneering.com/products/hydraulic-torque-tool-class-1-4/) 公开说明受控扭矩、实时反馈和 ISO 13628-8 Class 1–4 接口。不得用普通机械手随意抓住阀轮并宣称完成关阀。

---

## 📄 30 页逐页全要素手册

---

### 第一部分：现状瓶颈与深海场景需求（P1–P7）

#### P1 封面页：DeepMatrix 常驻式水下无人作业体系

* **页面标题**：DeepMatrix——从“单机替代”到“体系赋能”的深海常驻无人作业新范式
* **页面可见内容与布局方案**：
  - **布局**：Apple 极简 Hero 封面卡片居中，中高明度海洋蓝渐变海床背景，主体与海床细节清晰可辨。
  - **文本**：主标题“DeepMatrix”、副标题“面向下一代水下作业·常驻型无人作业体系（规划）”、核心边界“水下现场无人 | 岸基人员监管 | 关键节点人工审批”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：明亮但真实的深海蓝海床上，一套标注为“规划”的 DeepMatrix 海床驻留/对接基站位于定点作业区。主体为低矮宽体矩形底盘、开放式金属桁架和低位设备舱，按场址方案采用泥垫或滑撬基础；侧面仅设置依据 AUV 外形包络绘制的概念导向框，真实锁止、补能与数据接口待车辆尺寸和接口文件确认。画面边缘可见一条通向海底基础设施的电力/光纤飞线，说明能源和远程通信来源。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Professional concept render of a planned fixed DeepMatrix seabed-resident docking base, low-profile wide-body seabed machinery proportions, rectangular load-bearing chassis on one clearly selected mud-mat or skid foundation, open corrosion-resistant frame, low pressure housings, serviceable subsea connectors, one visible power-and-fiber flying lead connected toward existing subsea infrastructure, vehicle-specific side AUV guide frame and aligned docking interface, firmly resting on a clearly visible blue seabed, practical work lights, restrained cyan and emerald indicators, realistic installation and maintenance access, no logos, no text; negative: space station, spaceship, sci-fi city, dome, observation windows, tall tower, floating platform, orbital ring, solar panels, fantasy architecture, near-black crushed shadows, unlimited-energy glow`
* **逐字口播话术**：
  > “尊敬的各位领导、专家、行业同仁：大家好！今天我汇报的主题是《DeepMatrix：从‘单机替代’到‘体系赋能’的深海常驻无人作业新范式》。面对深海开发向深水、远海与长期作业的延伸，我们提出 DeepMatrix 规划体系，旨在通过软硬件协同，分阶段验证从遥控单机到受监管常驻协同的工程路径。”

---

#### P2 传统模式痛点：水面母船、高额船时费与人员风险

* **页面标题**：高依赖、高成本、高风险：传统水下作业的模式困局
* **页面可见内容与布局方案**：
  - **布局**：左框（水面依赖）：大型作业船与高昂租船日费；中框（人力限制）：专家/领航员现场 24h 遥控；右框（天气窗口）：受恶劣海况制约。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：恶劣海况下的水面支持船，A 架/LARS 正在布放 TMS（或 cage/top-hat）与工作级 ROV，主脐带连接水面系统、短中性缆连接 TMS 与 ROV；控制舱内轮班团队监看多屏遥操作界面，表现高昂船舶与保障链条，而非用“疲惫单人”制造戏剧效果。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Engineering documentary photograph style, offshore support vessel in rough but operable sea state, stern A-frame launch and recovery system deploying a tether management cage and a work-class ROV, armored main umbilical to the TMS and short neutral tether to the vehicle, deck crew in correct PPE at safe positions, inset of a multi-operator ROV control room on shift, bright readable ocean-blue grading, physically accurate marine operations, no exposed human near suspended load, no naked kilometer-long tether directly hanging from the vehicle, no generated text`
* **逐字口播话术**：
  > “传统水下作业高度依赖‘水面母船+脐带缆 ROV’。这带来三类结构性约束：一是高额船时费、燃料和现场保障成本；二是长时间遥操作对领航员经验与注意力要求极高；三是作业窗口明显受海况影响。结果是部署链条长、响应速度慢，难以经济地支撑高频、连续运维。”

---

#### P3 深海作业需求分析：四大战略场景的现实诉求

* **页面标题**：从深远海油气到新能源：水下常驻作业的四大现实需求
* **页面可见内容与布局方案**：
  - **布局**：四象限 Bento 布局：
    1. 深海油气水下采油树维护；2. 海上风电水下基桩与缆线巡检；3. 海底管网长期监测；4. 关键海事基础设施安全守护。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：四个典型水下作业场景的 3D 缩略示意图：水下采油树/生产管汇、明确类型的海上风电导管架基础、海底管道与海底电缆。防喷器仅在钻井井控场景使用，不与生产设施维护混为一谈。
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
  - **中文描述**：极简因果链路图，左侧为“减少重复布放与母船待命、缩短响应链条、降低人员海上暴露”，右侧为“待项目测算的成本、响应与安全指标占位卡”。不画像真实统计结果的下降曲线或飙升柱状图，不出现百分比。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Minimalist corporate causal-mechanism diagram, three neutral input cards for reduced repeated deployment, reduced vessel standby and reduced offshore personnel exposure, connected to three empty outcome metric placeholders for cost, response time and safety, luminous ocean-blue presentation background, restrained green accents, no numerical values, no statistical chart, no exaggerated soaring arrows, no generated text`
* **逐字口播话术**：
  > “从经济与安全价值来看，DeepMatrix 的核心不是简单替换一台设备，而是减少母船常态待命与重复部署，缩短异常响应链条，并降低人员长期海上作业暴露。具体降本比例和响应提升幅度，需要结合水深、航程、任务频次与现有船队成本进行项目化测算；本页展示的是价值机制，而不是未经验证的承诺。”

---

#### P5 单机自动化局限：局部动作解决 vs 体系协同断层

* **页面标题**：单机自动化解决了局部动作，却没有解决连续作业
* **页面可见内容与布局方案**：
  - **布局**：左右对比图。左（单机瓶颈）：单台机器只能完成巡线或扫描；右（体系缺口）：跨装备失联、跨任务断层、经验无法跨周期沉淀。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：左侧一台 AUV 使用侧扫声呐/多波束或合成孔径声呐开展管线走廊广域巡检；右侧多个异构装备节点之间出现任务与数据链断点。只有在 1.5–15 m 量级的近距精测场景，才可另画激光扫描线。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Technical split view, left: one AUV surveying a subsea pipeline corridor with a physically plausible side-scan or multibeam sonar fan and georeferenced swath, no broad green laser beam; right: isolated heterogeneous subsea robot nodes with restrained broken mission-data links shown only as a diagram overlay, clean CAD realism, bright ocean-blue water, no generated robots with company logos, no text`
* **逐字口播话术**：
  > “过去单机自动化主要解决‘点’上的局部动作，例如单机巡航或固定对准；它并不天然具备跨装备、跨任务和跨周期的连续作业能力。缺少体系级调度、状态监测与重规划时，机器人面对非预期水流、遮挡或故障更容易中止任务并请求人工处置。”

---

#### P6 常驻式作业六类系统约束：从能源到知识沉淀

* **页面标题**：常驻式水下无人作业面临六类系统性约束
* **页面可见内容与布局方案**：
  - **布局**：六边形约束网络：1. 能源补给与热管理；2. 低带宽、高时延、环境敏感的水声通信；3. 异构装备协同；4. 水体环境不确定性；5. 故障检测、降级与回收；6. 经验与知识积累。“自愈”仅用于已验证的故障隔离/重构能力，不作为总括性承诺。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深海背景下的六边形工程约束网络，六个节点分别对应能源、通信、异构协同、环境不确定性、异常处置和知识沉淀；采用克制的 CAD 线框与状态色，不使用力场或魔幻光效。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `A restrained six-node subsea engineering constraint network on a dark ocean background, precise CAD linework, icons for power, acoustic communication, heterogeneous fleet, environmental uncertainty, fault handling and knowledge management, realistic technical visualization, no fantasy effects`
* **逐字口播话术**：
  > “实现水下常驻，必须同时回答六大约束：脱离母船后如何持续供能和散热？在低带宽、高时延且随距离与环境变化的水声链路上如何传递事件摘要与指令？异构装备如何联动？浑浊水流下如何感知？故障后如何降级与回收？作业数据如何受控沉淀？DeepMatrix 正是围绕这些约束构筑的整体方案。”

---

#### P7 新范式提出：引入常驻式无人系统概念

* **页面标题**：常驻式无人作业新范式：人定义目标，系统组织作业
* **页面可见内容与布局方案**：
  - **布局**：新老范式对比。传统：人持续遥操作单台装备 ➔ 目标范式：人定义任务目标与安全规则，系统生成候选计划，经安全校验和人工审批后，由确定性控制器组织具备相应验证能力的装备执行。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：真实岸基远程操控室中，普通工业多屏界面显示自然语言任务被整理为“任务草案—安全校验—人工审批—资源候选—确定性执行”的流程，不使用全息屏或直接控制机器人动作的“AI 指挥中心”视觉。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Realistic onshore remote operations center, standard industrial multi-monitor workstations, operator defining mission objective and safety boundaries, one screen showing a neutral no-text workflow from draft plan to safety gate, human approval and candidate robot allocation, bright readable ocean-blue corporate color grade, clean engineering realism, no hologram, no brain icon, no autonomous command directly to actuators, no generated text`
* **逐字口播话术**：
  > “因此，我们提出常驻式无人系统的目标范式。核心思想是：**人定义高层目标、安全边界与审批条件；任务智能生成可解释的候选方案，经过约束校验和人员批准后，再由调度模块与确定性控制器组织具备验证能力的装备执行**。这不等于取消岸基监管或让大模型直接控制机械臂。”

---

### 第二部分：DeepMatrix 体系架构与闭环机制（P8–P12）

#### P8 总体理念与颠覆性价值：软硬一体的智能变革

* **页面标题**：DeepMatrix 体系：常驻基础设施、硬件矩阵与任务智能
* **页面可见内容与布局方案**：
  - **布局**：核心定义公式：`DeepMatrix（规划体系） = 定点作业区常驻基础设施 + 水下机器人硬件矩阵 + SEAgent 软件任务智能`。页脚明确三者关系和证据状态：真实产品能力、软件已验证模块、基础设施在研/规划必须分栏标注。“无人作业”特指水下现场无人、岸基人员监管，高风险动作保留人工审批。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：高精度 3D 海底全景概念图。中央是标注“规划”的低矮宽体海床驻留/对接基站，采用一种明确基础形式、可回收功能模块、车辆专用对接导向与通往既有海底基础设施的电力/光纤飞线。周围机器人必须后期叠加 Sealien 真实产品抠图，不由 AI 重新设计；细窄蓝线仅作为后期通信示意。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Professional 3D ocean-engineering background plate for later compositing of real Sealien robot cutouts: one planned fixed low-profile wide-body DeepMatrix seabed-resident docking base, rectangular chassis on one selected mud-mat foundation, open maintainable frame, low pressure housings, one retrievable docking module, vehicle-specific guide interface, one visible power-and-fiber flying lead to existing subsea infrastructure, clear empty placement zones around the base for real AUV and ROV images, bright ocean-blue water and readable seabed, no generated robots, no logos, no text; negative: space station, spaceship, dome, tall tower, floating platform, underwater city, fantasy architecture, oversized neon, near-black shadows`
* **逐字口播话术**：
  > “DeepMatrix 是一套软硬协同的闭环体系。它涵盖定点作业区基础设施、水下机器人硬件执行矩阵以及上层任务智能系统，使单机作业能力进入可编排、可监管的体系化闭环。”

---

#### P9 整体三层架构细化：定点作业区执行、环境认知与任务智能

* **页面标题**：DeepMatrix 三层总体架构与职责分工
* **页面可见内容与布局方案**：
  - **布局**：三层悬浮 Bento 架构：
    - 顶层：智能任务与认知系统（大模型、任务规划、知识库）；
    - 中层：环境理解与任务分配系统（世界模型、多机调度）；
    - 底层：定点作业区规划常驻执行端（水下机器人与海床驻留/对接基站）。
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
  - **布局**：重点展示“定点作业区”（Resident Subsea Operations Area，项目定义）的规划常驻形态。用户提供的 `凤凰座.png` 仅提供低矮宽体的海床装备尺度参照；固定基站需重新按场址条件选定泥垫、滑撬或吸力锚方案，并按 `AUV.png` 所示真实车辆的外形、质心与接口设计导向结构。用严谨工程视角展现安装、供能、通信、对接与可回收维护逻辑。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：基站为低矮宽体海床机械，采用一种明确的泥垫基础并表现局部沉降接触；矩形金属框架带牺牲阳极、吊装接口、ROV 可操作连接器、可回收对接模块和通向既有海底电力/通信设施的飞线。前侧只画按真实巡检 AUV 外形包络预留的概念导向空间；机械限位、补能/数据接口和最终接近传感器需取得车辆三维尺寸与接口文件后确定。机器人本体使用真实产品素材后期合成。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Photorealistic concept background of a planned fixed DeepMatrix seabed docking base, low-profile wide rectangular chassis on one clearly selected mud-mat foundation, open corrosion-resistant frame, sacrificial anodes, subsea lifting interfaces, low pressure housings, one retrievable docking module, serviceable ROV hot-stab and wet-mate connectors, one visible power-and-fiber flying lead toward existing subsea infrastructure, vehicle-specific horizontal approach frame, mechanical stops and precisely aligned charging-data interface, clear empty approach corridor for later compositing of the real Sealien AUV, firmly grounded on a visible sandy seabed, bright ocean-blue water, realistic installation and maintenance clearances, no generated robot, no logos, no text; negative: space station, spacecraft hatch, launch bay, dome, windows, tall tower, floating structure, sci-fi building, buried giant bunker, universal docking garage`
* **逐字口播话术**：
  > “底层执行端规划采用定点作业区常驻模式：围绕关键资产布置海床驻留/对接基站，机器人平时停靠补能，收到经过审批的任务后按流程离站。其基础、能源、通信、对接和维护方案需经过场址设计与试验验证后，才能评估对重复布放与回收的实际减少幅度。”

---

#### P11 上层任务闭环（单独成页）：自然语言到资源调配闭环

* **页面标题**：上层核心机制：自然语言交互到资源调配的安全闭环
* **页面可见内容与布局方案**：
  - **布局**：独立展示任务闭环流：自然语言输入 ➔ 意图与边界理解 ➔ 任务草案生成 ➔ 安全约束校验 ➔ 关键节点人工审批 ➔ 资源调配 ➔ 确定性控制器执行 ➔ 监控与归因。示例统一为“请检查 2 号水下采油树 B3 阀门”；只有明确是钻井井控场景时才使用 BOP。右侧附真实历史模块截图，并明确“大模型不直接控制执行机构”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：克制的工业任务编排界面，左侧为自然语言输入区，中间为任务逻辑树与安全准入门，右侧为机器人电量、位姿和调度表；图中不生成任何文字，文字由 PPT 后期叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Professional industrial mission orchestration dashboard, empty text input panel, task dependency graph, safety approval gate and multi-robot resource allocation matrix, luminous ocean-blue and blue-titanium UI, high legibility, realistic enterprise software design, no holograms, no generated text`
* **逐字口播话术**：
  > “我们把上层任务闭环单独成页呈现：从‘请检查 2 号水下采油树 B3 阀门’开始，大模型负责理解意图并生成任务草案；安全约束模块校验工况，关键节点由人员审批，随后才由调度模块和确定性控制器执行。全流程可解释、可追溯，大模型不直接控制推进器或机械臂。”

---

#### P12 知识回溯与数据演进：每一次作业都让体系更聪明

* **页面标题**：闭环演进：历史作业数据沉淀与知识回溯能力
* **页面可见内容与布局方案**：
  - **布局**：数据流闭环。作业执行传感器日志/视频 ➔ 异常归因分析 ➔ 水下资产履历图谱 ➔ 反哺下一次任务规划决策。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下阀门 3D 模型旁显示已通过质量检查的历史维修快照、与传感器类型一致的声呐/近距激光对比结果、来源和版本号，以及“候选维护建议—待人工复核”状态。不得表现无审核的在线自学习或自动修改作业规程。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `3D subsea asset digital twin with versioned historical inspection snapshots, provenance markers, sensor-consistent sonar or close-range laser comparison panels, and a neutral candidate-maintenance-recommendation card awaiting human review, enterprise knowledge platform, no generated text, no autonomous online-learning icon`
* **逐字口播话术**：
  > “闭环的终点是受控的知识回写。作业产生的声呐、视频与力控日志经过质量检查和人工确认后结构化存入资产库，为下一次相似工况提供检索、比对与决策参考；它提升知识复用效率，但不等同于未经审核的在线自学习。”

---

### 第三部分：水下机器人硬件矩阵与基础设施（P13–P15）

#### P13 水下机器人硬件矩阵总览：常驻式执行端家族

* **页面标题**：水下机器人硬件矩阵：常驻水下作业的执行底座
* **页面可见内容与布局方案**：
  - **布局**：使用用户提供的真实产品图 `AUV.png`、`观察级ROV.png`、`工作级ROV.png`、`凤凰座.png`，按四张产品卡呈现：巡检 AUV（内部参数待确认）、观察级 ROV、工作级 ROV、Phoenix 600 ROV 挖沟机。海底对接站不作为 Phoenix 600 的产品属性，而在 P15 以“在研/规划基础设施”单独呈现。
  - **公开参考参数（采集于 2026-07-21）**：
    - 观察级 ROV（[官网](https://www.sealien.net/whole-47.html)）：600 msw；有效载荷 ≥16 kg；框架提升能力 100 kg；空气中重量 160 kg；尺寸 1200 × 850 × 600 mm；5 自由度机械臂。
    - 工作级 ROV（[官网参考配置](https://www.sealien.net/whole-45.html)）：4000 msw，可选 6000 msw；250 hp；有效载荷 350 kg；穿框提升力 4000 kg；空气中重量 4750 kg；尺寸 3.6 × 2 × 2 m；12 路以上通用液压工具接口。
    - Phoenix 600 ROV 挖沟机：额定 3000 m，用于海底电缆安装、埋设及其他海床干预作业；其余参数以项目技术协议为准。
    - 巡检 AUV：本轮未在 Sealien 官网检索到可直接对应的公开产品参数，页面标注“内部参数待确认”，不得自行补齐。
  - **参数口径**：官网技术参数均为公开参考值，不代表本项目最终配置；项目配置、验收指标和已验证状态须以技术协议与测试记录为准。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：中高明度海洋蓝与蓝钛金属展台背景，中央区域留空，用于后期放置真实水下机器人产品抠图；不生成机器人、不生成品牌文字。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Empty luminous ocean-blue and blue-titanium product showcase stage for subsea robotics, restrained marine-engineering lighting, high legibility, precise floor grid, four clean placement zones, premium corporate presentation background, no robots, no logos, no text, no near-black shadows`
* **逐字口播话术**：
  > “硬件方面，本页采用真实产品素材与 Sealien 官网公开参考参数。观察级 ROV 的公开深度等级为 600 米、有效载荷不低于 16 千克；工作级 ROV 的官网参考配置为 4000 米、可选 6000 米、250 马力和 350 千克有效载荷；Phoenix 600 是额定 3000 米的 ROV 挖沟与埋缆系统。巡检 AUV 的公开参数尚未核实，因此保留‘内部参数待确认’。这些数据用于能力说明，最终项目配置仍以技术协议和测试记录为准。”

---

#### P14 异构协作与作业链覆盖：从广域扫测到工程干预

* **页面标题**：能力互补：覆盖扫测、复核、工程干预与复检
* **页面可见内容与布局方案**：
  - **布局**：横向任务链：广域探测（巡检 AUV）➔ 近场高清复核（观察级 ROV）➔ 工程干预（工作级 ROV，关键动作经人工审批）➔ 闭环复检（AUV/ROV）。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：水下任务链横向场景背景：配置并验证相应声呐载荷的 AUV 开展广域扫测，观察级 ROV 以已配置的光学/声呐载荷近场复核，工作级 ROV 在工具和接口能力确认后携专用扭矩、清洗或连接工具执行工程干预。机器人均使用真实产品抠图后期合成；AI 只生成环境与无品牌的被检资产。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Horizontal underwater mission-chain background plate with three clearly separated zones: wide-area sonar survey corridor, near-field optical and sonar verification at a subsea production asset, and intervention zone with a standardized valve interface prepared for an ROV torque tool, bright realistic ocean-blue water and readable seabed, clean CAD realism, empty placement zones for later compositing of real Sealien AUV, inspection ROV and work-class ROV cutouts, no generated robots, no logos, no text, no manipulator casually gripping a valve wheel`
* **逐字口播话术**：
  > “水下机器人可按任务形成能力梯队：AUV 在配置相应声呐载荷后承担大范围扫测，观察级 ROV 在配置相应传感器后承担近场复核，工作级 ROV 在工具、接口和载荷能力确认后执行工程干预。具体任务能否由某一机型完成，取决于深度、传感器、载荷、工具、脐带/TMS、接口配置及测试证据，不能仅凭产品外观判断。”

---

#### P15 定点作业区基础设施与能源通信保障：长期驻留的物理基石

* **页面标题**：定点作业区基础设施
* **页面可见内容与布局方案**：
  - **布局**：海底对接站概念解剖图按“固定海底对接基础 + 可回收对接模块”拆分。基础形式按场址只展示一个主方案；标出外部电力输入/保护、通信上联路径、热管理、概念补能接口、水声低速备份链路、耐压边缘计算模块、吊装与维护可达空间。感应或湿插拔方案必须在车辆接口、功率、对准公差和热管理确定后择一。页面标注“DeepMatrix 规划基础设施；有样机证据后方可改为在研；非 Phoenix 600 产品参数”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：海床机式低矮基站的工程切面 3D 渲染。采用明确的泥垫基础与矩形承载框架，可见牺牲阳极、标准化导向/吊装接口；内部按“固定基础 + 可回收模块”分层布置低位耐压设备舱、外部电力输入与保护、补能接口、热管理、水声备份通信、光电飞线和 ROV 可操作连接器。若未完成标准符合性验证，不显示 API 标识。前部对接滑轨必须按真实 AUV 尺寸和接口重新设计。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Detailed CAD section concept of a planned low-profile fixed DeepMatrix seabed docking system, clearly divided into one mud-mat seabed foundation and one retrievable docking module, wide rectangular load-bearing chassis, open corrosion-resistant frame, sacrificial anodes, generic subsea guideposts and lifting interfaces without compliance markings, low pressure housings, external power input and protection unit, thermal-management path, serviceable ROV hot-stab and wet-mate connectors, one optical-electrical flying lead toward subsea infrastructure, compact acoustic backup modem, one precisely aligned charging-data interface, vehicle-specific AUV guide rails and mechanical stops, realistic installation and maintenance clearance, subtle green interface indicator only, no logos, no generated text; negative: space station, habitat, dome, observation windows, tower, floating platform, fantasy building, giant reactor, sealed human habitat, simultaneous mud-mat skid and suction-anchor foundations, universal docking garage`
* **逐字口播话术**：
  > “定点作业区基础设施承担停靠、补能、通信中继与边缘计算。这里需要区分已验证模块和规划能力：对已经完成样机测试的部分给出实测指标；尚处于集成阶段的能力明确标注‘在研’，避免把目标架构表述为既成事实。”

---

### 第四部分：DeepMatrix 软件体系七大模块详解（P16–P22，拆分为7页）

#### P16 软件模块 1：自然语言交互系统

* **页面标题**：01. 海洋工程领域知识增强的自然语言交互系统
* **页面可见内容与布局方案**：
  - **布局**：优先放置真实软件截图；若当前无可公开截图，则使用无文字的中性线框界面。示例文案由 PPT 后期叠加：操作员输入“检查 2 号水下采油树 B3 阀门区域异常”，系统识别资产、确认传感器与任务边界，并询问是否调用近场光学/声呐复核。只有钻井井控任务才使用“防喷器/BOP”。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：无品牌、无文字的工业任务交互线框，包含资产选择、任务边界、缺失参数、安全反问和人工确认区域；不得生成虚假软件截图、聊天内容或自动执行按钮。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Neutral enterprise subsea mission-assistant wireframe, empty input panel, asset-selection card, missing-parameter checklist, safety clarification panel and human confirmation gate, luminous ocean-blue industrial UI, no logos, no generated text, no fake live telemetry, no automatic execute button`
* **逐字口播话术**：
  > “**软件模块 1 是自然语言交互系统**。我们通过海洋工程领域语料、设备参数和作业规程增强专业理解能力，操作员用中文或英文提出任务需求后，系统识别资产与作业对象，并主动反问补充缺失的关键约束。”

---

#### P17 软件模块 2：世界模型与环境认知

* **页面标题**：02. 世界模型与环境认知：状态预测与辅助准入
* **页面可见内容与布局方案**：
  - **布局**：多模态融合 ➔ 状态估计/可配置时域预测 ➔ 不确定性输出 ➔ 辅助准入判断。预测时域由模型有效性、传感器更新率和任务速度决定，不固定写“未来 5 秒”；画面注明结果为概率/置信区间，不是真值。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：浑浊水体中，系统融合与传感器类型一致的声呐数据、机器人状态与流场估计，输出短时泥沙遮挡风险区和不确定性范围；红色区域是后期叠加的虚拟地理围栏/风险提示，不是水中的实体屏障。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Physically plausible subsea perception scene after a robot thruster burst, sensor-consistent sonar returns and vehicle-state overlay used to estimate a short-horizon sediment-plume risk envelope with visible uncertainty band, virtual geofence shown only as a restrained UI overlay, bright readable ocean-blue water, no fixed five-second claim, no solid red wall in the water, no generated text`
* **逐字口播话术**：
  > “**软件模块 2 为世界模型与环境认知**。在浑浊水下，系统融合视觉、声呐和运动状态，评估推进器尾流、工具接触与机器人运动可能带来的泥沙遮挡和碰撞风险，为任务准入提供辅助依据。”

---

#### P18 软件模块 3：面向集群的多机器人任务分配

* **页面标题**：03. 面向集群的多机器人任务分配与人工调配逻辑
* **页面可见内容与布局方案**：
  - **布局**：多机甘特图与时空拓扑图。调度器综合电量/可用能源、距离、航程、载荷、工具接口、TMS/LARS/脐带可用性、天气窗口和通信窗口，为 AUV 与不同类型 ROV 生成候选方案，并保留冲突检查与人工调整入口。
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
    - 案例 A（柔性测试件/绳缆）：接触“软质仿生测试件、软管或软质缆线样件” ➔ 触发顺应性力控与接触力限制；不把活体海星作为常规工业抓取对象；
    - 案例 B1（刚性物体）：抓取石块或刚性构件 ➔ 采用较高刚度的位置—力混合控制并限制夹持力；
    - 案例 B2（金属阀门）：机械臂携专用扭矩工具接合标准化阀门接口 ➔ 采用对准、扭矩/圈数反馈与过载保护。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：双画面对比：左边机械手轻触软质硅胶测试件或软管/缆线样件，右边工作级 ROV 机械臂携专用扭矩工具对准并接合标准化阀门接口。画面只呈现控制模式差异，力与扭矩数值仅在有对应台架实测记录后由 PPT 叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Dual split engineering comparison, left: robotic gripper gently contacting a soft silicone test coupon or flexible hose specimen under compliant force control; right: work-class ROV manipulator accurately presenting a dedicated subsea torque tool to a standardized valve interface with alignment guides and overload protection, photorealistic CAD style, bright ocean-blue lighting, no live animal, no hard-coded force or torque values, no manipulator casually gripping a valve wheel, no generated text`
* **逐字口播话术**：
  > “**软件模块 4 是基于对象特性的智能控制策略**。面对软质测试件、软管或缆线，系统采用低刚度顺应力控制并限制接触力；面对刚性构件时采用位置—力混合控制；执行阀门操作时，机械臂携专用扭矩工具完成对准、接合，并利用扭矩与圈数反馈实施过载保护。具体阈值必须来自对应工具、接口和台架测试。”

---

#### P20 软件模块 5：子任务流程管理与保护

* **页面标题**：05. 子任务流程管理：全节点观测、校验与保护
* **页面可见内容与布局方案**：
  - **布局**：流程节点保护图。针对“勘察—对准—状态确认—工具接合—阀门操作—结果复核”各节点，设置前置条件、权限、联锁、超限中止与人工审批，防止误操作。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：无文字工业流程界面，展示前置条件、传感器质量、资产状态、工具接合、权限/联锁和中止状态；“防误触”以界面状态与互锁逻辑表达，不使用水中的发光保护环。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Neutral subsea intervention workflow UI with empty nodes for survey, alignment, asset-state confirmation, tool engagement, valve operation and independent verification, visible permission gate, interlock state and abort path, luminous ocean-blue industrial design, no glowing safety ring in the water, no generated text, no automatic completion checkmark`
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
  - **中文描述**：无文字诊断界面分成两条机型路径：AUV/具备验证能力的混合载体可显示故障隔离、剩余推力重构与返航/等待/上浮候选；缆控观察级/工作级 ROV 则显示任务中止、安全定姿（若可行）和经 TMS/LARS 回收流程。不得把普通缆控 ROV 统一画成自主返回海床基站。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Neutral diagnostic anomaly-handling dashboard split by vehicle type: one branch for an AUV or validated hybrid vehicle showing fault isolation, residual-thrust feasibility and configurable return-hold-surface options; a separate branch for a tethered ROV showing mission abort, safe station-keeping if feasible, TMS and LARS recovery workflow, dark-to-bright ocean-blue industrial UI, no generated text, no claim that a generic tethered ROV autonomously docks after a thruster fault, no space-station icon`
* **逐字口播话术**：
  > “**软件模块 6 是异常处理机制**。针对推进器卡滞与通信失联，系统先进行检测、隔离和风险分级，再根据 AUV、观察级 ROV 或工作级 ROV 的不同能力执行返航、安全保持、应急上浮或人工回收等预案。页面必须标明哪些策略已经测试，哪些仍在仿真或规划阶段。”

---

#### P22 软件模块 7：水下资产与海事知识库支持底座

* **页面标题**：07. 水下资产与海事知识库：系统的知识底座
* **页面可见内容与布局方案**：
  - **布局**：知识底座架构：资产与设备主数据、版本化硬件参数、水文历史数据、受控作业规程、专家故障案例、来源/生效日期/审批状态与检索权限。知识库为任务建议提供可追溯依据，不作为“AI 大脑”直接控制设备。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：版本化知识与资产数据架构图，上层连接环境状态、任务规划和人工审查模块；底层显示文档、参数、资产履历、来源与版本关系，不使用脑形图标或自动改写规程的视觉。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Versioned subsea asset and knowledge architecture, nodes for equipment master data, oceanographic history, controlled procedures, expert fault cases, provenance, effective date, approval state and access control, supporting mission-planning and human-review modules, clean engineering graph, no brain icon, no autonomous control arrows, no generated text`
* **逐字口播话术**：
  > “**软件模块 7 是水下知识库**。它融合了机器人自身力学参数、当地海域水文规律与海事作业标准规程，作为整个 DeepMatrix 系统的坚实支持底座。”

---

### 第五部分：场景闭环、路线验证与开放合作（P23–P30）

#### P23 典型场景演练（1）：常规周期巡检与定点作业区唤醒

* **页面标题**：场景闭环（1）：周期任务下发与定点作业区机器人按需唤醒
* **页面可见内容与布局方案**：
  - **布局**：时间步 1 ➔ 2：经审批的周期计划下发 ➔ 在规划流程中检查锁止、补能接口和导航链路状态 ➔ 巡检 AUV 沿概念导向包络离站并开展巡线。未取得车辆接口文件和对接试验记录前，锁止、补能、自动离站及导向结构均标注“规划”，不表述为现有兼容能力。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：AI 只生成低矮贴底的规划基站与环境背景，预留真实 AUV 抠图位置；不得自行生成“黄色 Phoenix AUV”。基站采用一种明确基础形式、可回收对接模块、外部电力/通信飞线、车辆专用导向结构与机械锁止接口；真实 AUV 使用用户提供的白/黑/红 Sealien 产品图后期合成。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Background plate for later compositing of the real Sealien AUV: a planned low-profile wide-body fixed DeepMatrix seabed docking base on one mud-mat foundation, rectangular load-bearing chassis, open maintainable frame, low retrievable docking module, sacrificial anodes, generic subsea guide and lifting interfaces, one restrained power-and-fiber flying lead, vehicle-specific open horizontal guide frame and mechanical lock, clear empty departure corridor, bright realistic ocean-blue water and seabed, practical work lights, no vehicle, no logos, no text; negative: yellow Phoenix AUV, generated company robot, spacecraft hatch, space station, launch bay, dome, windows, tall tower, floating platform, fantasy architecture, enclosed garage`
* **逐字口播话术**：
  > “下面进入规划场景演示。第一阶段：经审批的周期计划下发至定点作业区；在对接、能源、通信和导航状态均通过检查后，巡检 AUV 按预设流程解除锁止并沿车辆专用导向结构离站，开展大范围管线声呐扫测。自动离站能力的状态须按试验记录标为已验证、在研或规划。”

---

#### P24 典型场景演练（2）：突发渗漏异常归因与重规划

* **页面标题**：场景闭环（2）：异常识别、风险评估与作业重规划
* **页面可见内容与布局方案**：
  - **布局**：时间步 3 ➔ 4：仅当 AUV 已配置并验证相应水体声呐/泄漏传感器时，边缘端才可识别疑似渗漏事件 ➔ 通过低带宽水声链路回传压缩事件摘要、置信度与位置 ➔ SEAgent 生成复核建议 ➔ 人员审批 ➔ 具备所需传感器或工具的观察级/工作级 ROV 作为候选资源。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：AUV 的水体声呐/多波束数据发现疑似气泡羽流或异常散射，系统只标记“疑似渗漏事件”，不能仅凭声呐确认液态油品或介质类型；如条件允许，结合光学、甲烷/烃类、荧光或其他专用泄漏传感器近场复核。右侧界面生成候选复核任务并等待人员审批。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Subsea suspected-leak verification workflow, water-column multibeam or forward-looking sonar shows a possible bubble plume or anomalous backscatter near a pipeline, restrained confidence-and-location overlay, separate near-field verification panel showing optical and dedicated chemical-sensor placeholders where available, mission-orchestration dashboard proposes a candidate task awaiting human approval, empty zones for real Sealien ROV cutouts, realistic CAD engineering style, no claim of confirmed oil from sonar alone, no generated text, no brain icon, no automatic intervention command`
* **逐字口播话术**：
  > “第二阶段：如果 AUV 已配置并验证相应水体声呐或泄漏传感器，边缘端可标记疑似渗漏事件，并通过低带宽水声链路回传摘要、置信度和位置。SEAgent 结合资产履历生成复核建议；关键节点经人员审批后，再从具备所需传感器和工具的 ROV 中选择候选资源。”

---

#### P25 典型场景演练（3）：自适应关阀与多机协同闭环

* **页面标题**：场景闭环（3）：多机协同工程干预、复检与履历入库
* **页面可见内容与布局方案**：
  - **布局**：时间步 5 ➔ 6：仅当工作级 ROV、机械臂、液压/电力源、扭矩工具和阀门接口已完成兼容性确认与测试时，才在资产状态确认、人工审批和安全联锁后执行阀门操作 ➔ 通过扭矩/圈数反馈与独立过程仪表确认结果 ➔ 具备相应传感器的平台复检 ➔ 报告经质量检查后归档。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：AI 生成无品牌的水下采油树/阀门接口与环境背景，预留真实工作级 ROV 抠图位置；专用扭矩工具与标准化接口准确接合，界面显示待核验状态。不得仅凭画面中的“流速恢复”或绿色勾号宣称处置成功；完成状态必须由扭矩/圈数、压力/流量或资产控制系统数据确认。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Photorealistic subsea production-tree intervention background for later compositing of the real Sealien work-class ROV, standardized valve interface with a dedicated subsea torque tool accurately aligned and engaged, visible but empty instrumentation-status panel awaiting verification, bright ocean-blue work lighting, realistic access clearance and tooling geometry, no generated robot, no BOP unless explicitly a drilling scene, no green completion checkmark, no claim that flow has normalized, no generated text`
* **逐字口播话术**：
  > “第三阶段：工作级 ROV 在安全联锁和人工审批后执行阀门对准与扭矩控制；观察级 ROV 或 AUV 根据现场条件完成复检。日志、影像与力矩曲线通过质量检查后写入资产履历，形成可审计的任务闭环。”

---

#### P26 视频能力展示：现场测试与技术能力多媒体

* **页面标题**：实测验证：水池与现场测试视频展示
* **页面可见内容与布局方案**：
  - **布局**：内嵌真实视频播放卡片，展示 SEAgent 1.0 闭环控制与水池抓取素材；旁边列出测试日期、环境、任务、指标和结果。只有在确认素材确为海试后才使用“海试”标签。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：不生成测试画面。使用真实视频截图作为主体，AI 仅生成海洋蓝与蓝钛金属媒体展板背景；响应时间、定位精度等指标必须取自测试记录后再叠加。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Empty luminous ocean-blue and blue-titanium media showcase layout with a large central video frame, four clean metadata cards for test date, environment, metric and result, high legibility, premium corporate presentation background, no footage, no telemetry values, no generated text, no near-black shadows`
* **逐字口播话术**：
  > “请看视频展示。这里呈现的是 SEAgent 1.0 与机器人控制接口的真实测试记录。请同时关注页面标出的测试条件和结果边界：它证明了当前已经验证的能力，也清楚区分尚待海上场景验证的部分。”

---

#### P27 分阶段工程路线图：从数字孪生到商业驻留

* **页面标题**：工程路线：从数字孪生、样机测试到商业常驻
* **页面可见内容与布局方案**：
  - **布局**：5 阶段天梯图，并在每阶段下方给出验收门槛和证据编号：
    1. 仿真数字孪生（状态待验收材料确认）；2. 单机算法与接口（状态待测试报告确认）；3. 定点作业区与海床对接基站试验场闭环（无样机证据时标“规划”，有原型证据后方可标“在研”）；4. 典型海域示范（规划）；5. 7×24 商业常驻（目标）。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：5 节点工程里程碑图，所有节点先使用中性状态占位；只有获得相应验收/测试证据后，才改为“已验证”。第三节点只有在存在原型或样机证据时才能标“在研”，否则同样标“规划”；任何节点不得无证据默认打勾。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Neutral 3D technical milestone scaffold with five clean step nodes and empty evidence-reference fields, ocean-blue engineering presentation style, no preassigned completion checkmarks, no generated labels, restrained status placeholders for later PPT editing`
* **逐字口播话术**：
  > “我们制定了五阶段工程路线，并为每个阶段设置可验收的退出条件。已经具备测试记录的能力标为‘已验证’，正在集成的标为‘在研’，典型海域示范和 7×24 商业常驻标为‘规划/目标’，避免把路线图目标当作现有能力。”

---

#### P28 团队、成果与知识产权积累：扎实的研发底座与工程基因

* **页面标题**：深海智人：水下机器人研发、测试与知识产权底座
* **页面可见内容与布局方案**：
  - **布局**：企业实力 Bento：成立时间与地点、知识产权、自研水下推进器与控制台、测试设施。全部使用真实照片或证书缩略图，并在脚注注明统计口径、统计日期和可核验材料；“250+”仅在完成清单核验后保留。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：不生成实验室、团队或证书主体。AI 仅提供中高明度海洋蓝企业实力页面背景，主体使用真实研发中心照片、测试设施照片及知识产权清单摘要。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Empty premium corporate R&D evidence board, luminous ocean-blue and blue-titanium bento layout with clean placeholders for real laboratory photos, test facility images and intellectual-property summary, high legibility, no fabricated people, no certificates, no generated text, no near-black shadows`
* **逐字口播话术**：
  > “本页展示的是 DeepMatrix 的组织与工程基础，包括机器人研制、测试设施、算法团队和知识产权积累。成立时间、知识产权数量及设施能力以现场核验后的资料为准，并在页脚给出统计日期与口径。”

---

#### P29 开放合作与生态共建：联合研发与场景示范

* **页面标题**：共建生态：开放接口、联合验证与示范应用
* **页面可见内容与布局方案**：
  - **布局**：合作矩阵：1. 科研课题联合申报；2. 油气/风电场景现场示范；3. 水下标准化接口制定；4. 海洋人才共育。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：中性合作网络图，中心为“计划中的合作接口与集成边界”，连接能源业主、科研院所、装备与测试伙伴。只有已有公开文档、访问控制和版本治理时才写“开放 API”；否则统一写“合作接口/联合集成”。不用全息图或未经授权的合作方标识。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Neutral engineering collaboration map with a central planned integration boundary connected to generic nodes for energy operators, research institutes, equipment suppliers and test partners, ocean-blue corporate presentation design, no partner logos, no hologram, no claim of a public open API, no generated text`
* **逐字口播话术**：
  > “DeepMatrix 计划采用可治理的合作接口。我们期待与油气与风电业主、科研院所和装备伙伴开展联合验证，在明确的数据权限、接口版本与安全边界下，共同完善这一新范式。‘开放 API’将在形成可发布文档和访问控制后再对外表述。”

---

#### P30 结语落点：升级海底作业组织方式

* **页面标题**：智慧深海，赋能未来：共同开启海底无人作业新阶段
* **页面可见内容与布局方案**：
  - **布局**：震撼的海底大屏视觉。核心金句：“DeepMatrix 要升级的，是海底作业的组织方式”。底部标注深海智人官网 `www.sealien.net` 与联系方式。
* **视觉与生图提示词 (Prompt)**：
  - **中文描述**：深海海床全景以中高明度海洋蓝呈现，海床和装备轮廓清晰。规划中的低矮宽体海床驻留/对接基站采用一种明确基础形式、外部供能/通信链路和车辆专用对接结构；水下机器人使用真实产品抠图后期合成，AI 不生成公司机器人。宏大感来自作业尺度和环境纵深，不依赖近黑画面或空间站式建筑。
  - **画面主体提示词（MJ/Flux 通用）**：
    > `Majestic realistic deep-sea background plate with luminous ocean-blue water and a clearly readable seabed, one planned fixed low-profile wide-body DeepMatrix seabed-resident docking base firmly grounded on one selected mud-mat foundation, rectangular load-bearing frame, low pressure housings, one visible external power-and-fiber link and a vehicle-specific side docking guide, practical work lights and restrained blue status indicators, clear empty placement zones for later compositing of real Sealien robot cutouts, physically plausible marine-engineering scale, no robots, no logos, no text; negative: near-black crushed shadows, space station, underwater city, dome, tower, floating habitat, orbital ring, fantasy architecture, oversized neon`
* **逐字口播话术**：
  > “各位领导、各位专家，DeepMatrix 要升级的，是海底作业的组织方式。让我们携手在真实场景中逐步验证长期驻留、异构协同与受监管无人作业能力。感谢大家！”
