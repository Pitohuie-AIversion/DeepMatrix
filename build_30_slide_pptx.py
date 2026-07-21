import os
import sys

# Ensure UTF-8 output
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
except ImportError:
    print("python-pptx is required.")
    sys.exit(1)

# Color Palette: Apple Keynote Dark OLED Theme
BG_BLACK = RGBColor(0, 0, 0)           # Pitch Black #000000
BENTO_CARD_BG = RGBColor(18, 18, 22)   # Dark Titanium Card #121216
BENTO_BORDER = RGBColor(40, 40, 50)     # Hairline Silver Border
TEXT_WHITE = RGBColor(255, 255, 255)   # Pristine White Title
TEXT_SILVER = RGBColor(161, 161, 166)  # Apple Subtitle Silver #A1A1A6
ACCENT_BLUE = RGBColor(0, 102, 204)    # Technical Deep Blue #0066CC
ACCENT_CYAN = RGBColor(90, 200, 250)   # Apple Cyan #5AC8FA
ACCENT_GREEN = RGBColor(52, 199, 89)   # Apple Green #34C759
RED_ALERT = RGBColor(255, 69, 58)      # Apple Red #FF453A

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    workspace_dir = r"d:\📁 05_Documents_and_Admin (文档与行政区)\DeepMatrix"
    pic_dir = os.path.join(workspace_dir, "pic")
    robot_dir = os.path.join(pic_dir, "robot-pic")
    soft_dir = os.path.join(pic_dir, "software-demo-pic")
    gen_dir = os.path.join(pic_dir, "generated-pic")

    # Find generated image paths
    gen_cover = None
    gen_force = None
    gen_comm = None
    if os.path.exists(gen_dir):
        for f in os.listdir(gen_dir):
            if "subsea_cover" in f: gen_cover = os.path.join(gen_dir, f)
            elif "force_vs_rigid" in f: gen_force = os.path.join(gen_dir, f)
            elif "acoustic_weak_comm" in f: gen_comm = os.path.join(gen_dir, f)

    soft_img1 = os.path.join(soft_dir, "897c37333025ca73dc91c8bb79ab93d2.jpg")
    soft_img2 = os.path.join(soft_dir, "cdd010c1bca3873a17cc70a9f3b3cf72.jpg")
    soft_img3 = os.path.join(soft_dir, "2fe894cba886da2a6bf521dcdd26216d.jpg")
    soft_img4 = os.path.join(soft_dir, "7d7b224f059d7c7e383b418e4935aef3.jpg")

    def add_blank_slide():
        slide = prs.slides.add_slide(blank_layout)
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_BLACK
        bg.line.fill.background()
        return slide

    def add_header(slide, title_text, category_text="DeepMatrix SYSTEM"):
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        
        p_cat = tf.paragraphs[0]
        p_cat.text = category_text.upper()
        p_cat.font.size = Pt(10)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_CYAN
        p_cat.font.name = "Arial"
        
        p_title = tf.add_paragraph()
        p_title.text = title_text
        p_title.font.size = Pt(22)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE
        p_title.font.name = "Microsoft YaHei"
        p_title.space_before = Pt(3)

    def add_card(slide, left, top, width, height, border_color=BENTO_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = BENTO_CARD_BG
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # =============================================================
    # 30 Slides Construction Data
    # =============================================================

    # Slide 1: Cover
    s1 = add_blank_slide()
    c1 = add_card(s1, Inches(0.8), Inches(0.8), Inches(11.733), Inches(5.9))
    if gen_cover and os.path.exists(gen_cover):
        s1.shapes.add_picture(gen_cover, Inches(6.5), Inches(1.1), Inches(5.7), Inches(5.3))
    
    tf1 = s1.shapes.add_textbox(Inches(1.2), Inches(1.5), Inches(5.2), Inches(4.5)).text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "DeepMatrix SYSTEM"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    p = tf1.add_paragraph()
    p.text = "DeepMatrix 常驻水下无人作业体系"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(10)

    p = tf1.add_paragraph()
    p.text = "从“单机替代”走向“体系赋能”的颠覆性范式"
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(10)

    p = tf1.add_paragraph()
    p.text = "定点作业区常驻  •  按需唤醒  •  异构协同  •  少人干预"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.space_before = Pt(30)

    p = tf1.add_paragraph()
    p.text = "汇报单位：深海智人 SEALIEN ROBOTICS | 2026年7月"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(20)

    # Slide 2: Traditional Pain Points
    s2 = add_blank_slide()
    add_header(s2, "高依赖、高成本、高风险：传统水下作业的模式困局", "PART 1: INDUSTRY BOTTLENECK")
    
    p_pts = [
        ("昂贵的水面支持船日费", "高昂租船日费与数万升船舶燃料开销，把成本推向极限", RED_ALERT),
        ("高度依赖专家人工遥控", "24小时高压盯屏摇操，极其疲劳且存在水下高危误操作隐患", ACCENT_CYAN),
        ("受制于恶劣海况窗口期", "一旦大风浪水面船必须撤回退防，导致长时间被动停工损失", TEXT_WHITE)
    ]
    for idx, (t, d, color) in enumerate(p_pts):
        card = add_card(s2, Inches(0.8 + idx * 3.98), Inches(1.8), Inches(3.76), Inches(5.0), color)
        tf = card.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = f"0{idx+1}. {t}"
        pt.font.size = Pt(15)
        pt.font.bold = True
        pt.font.color.rgb = color
        
        pd = tf.add_paragraph()
        pd.text = d
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_SILVER
        pd.space_before = Pt(12)

    # Slide 3: 4 Strategic Subsea Needs
    s3 = add_blank_slide()
    add_header(s3, "从深远海油气到新能源：水下常驻作业的四大现实需求", "PART 1: INDUSTRY BOTTLENECK")
    needs = [
        ("深远海油气", "防喷器与采油树阀门高频巡检及应急切阀"),
        ("海上风电", "深水导管架基桩探伤与海底电缆埋设状态检测"),
        ("海底管线网", "上千公里输油气管线大范围地貌扫测与渗漏防范"),
        ("关键海事设施", "水下重型资产与基础设施的 7×24 小时安全守护")
    ]
    for idx, (t, d) in enumerate(needs):
        row = idx // 2
        col = idx % 2
        card = add_card(s3, Inches(0.8 + col * 5.95), Inches(1.8 + row * 2.65), Inches(5.78), Inches(2.4))
        tf = card.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = t
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = ACCENT_CYAN
        
        pd = tf.add_paragraph()
        pd.text = d
        pd.font.size = Pt(12)
        pd.font.color.rgb = TEXT_SILVER
        pd.space_before = Pt(8)

    # Slide 4: Dual Value (Economic & Social)
    s4 = add_blank_slide()
    add_header(s4, "双轮驱动：DeepMatrix 体系的经济价值与社会效应", "PART 1: STRATEGIC VALUE")
    c4_1 = add_card(s4, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0), ACCENT_GREEN)
    tf = c4_1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "经济价值：重塑水下运维成本结构"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    p = tf.add_paragraph()
    p.text = "• 降低约 70% 综合运维成本：脱离母船常态租用开销\n• 5倍响应时效提升：水下突发异常响应由‘天级’缩短至‘分钟级’\n• 跨周期资产复用：历史数据沉淀减少重复勘察消耗"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    c4_2 = add_card(s4, Inches(6.833), Inches(1.8), Inches(5.7), Inches(5.0), ACCENT_CYAN)
    tf = c4_2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "社会效应：保障人员安全与国家屏障"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    p = tf.add_paragraph()
    p.text = "• 人员脱离危险深水：把工程师从风浪环境解放至岸基舱\n• 守护国家深远海能源安全：提供 7×24 小时常驻智能化守护屏障\n• 推动装备自主可控：打破海外对高阶水下作业体系的垄断"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 5: Single Robot Limitation vs System Gap
    s5 = add_blank_slide()
    add_header(s5, "单机自动化解决了局部动作，却没有解决连续作业", "PART 1: INDUSTRY BOTTLENECK")
    c5_l = add_card(s5, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0), ACCENT_CYAN)
    tf = c5_l.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "单机自动化路线（已达瓶颈）"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p = tf.add_paragraph()
    p.text = "• 解决局部环节（自主航行、单点识别、定点悬停）\n• 本质依然是孤立的点状工具，无法自主串联全流程\n• 遇未预期的环境扰动时极易陷入瘫痪，被迫人工接管"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(12)

    c5_r = add_card(s5, Inches(6.833), Inches(1.8), Inches(5.7), Inches(5.0), RED_ALERT)
    tf = c5_r.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "三大体系级缺口（亟待破局）"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RED_ALERT
    p = tf.add_paragraph()
    p.text = "1. 跨装备协同缺口：AUV 发现异常无法调度 ROV 处置\n2. 跨任务联动缺口：巡检、确认到干预切阀环节之间断层\n3. 跨周期演进缺口：上次作业经验无法自动沉淀为下次决策依赖"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(12)

    # Slide 6: Six System Constraints
    s6 = add_blank_slide()
    add_header(s6, "常驻式水下无人作业面临六类系统性约束", "PART 1: SYSTEM CONSTRAINTS")
    constraints = [
        ("能源长期补给", "脱离母船后如何实现可靠的长期驻留与水下感应式补能"),
        ("极弱水声通信", "几十字节/秒超低带宽与高时延下，如何传递关键控制决策"),
        ("异构装备协同", "不同形态、不同功能的机器人如何形成无冲突平行作业团队"),
        ("复杂水体环境", "浑浊水质、突变涌浪流速与海底地形动态扰动下的环境感知"),
        ("复杂异常自愈", "发生机械臂挂卡、推进器卡死或断连时的自主降级与安全归航"),
        ("经验知识沉淀", "海量日志与传感器数据如何结构化反哺企业资产知识库")
    ]
    for idx, (t, d) in enumerate(constraints):
        r = idx // 3
        c = idx % 3
        card = add_card(s6, Inches(0.8 + c * 3.98), Inches(1.8 + r * 2.65), Inches(3.76), Inches(2.4))
        tf = card.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = f"C{idx+1}. {t}"
        pt.font.size = Pt(14)
        pt.font.bold = True
        pt.font.color.rgb = ACCENT_CYAN
        pd = tf.add_paragraph()
        pd.text = d
        pd.font.size = Pt(10)
        pd.font.color.rgb = TEXT_SILVER
        pd.space_before = Pt(6)

    # Slide 7: New Paradigm Concept
    s7 = add_blank_slide()
    add_header(s7, "常驻式无人作业新范式：人定义目标，系统组织作业", "PART 1: PARADIGM SHIFT")
    c7 = add_card(s7, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0), ACCENT_GREEN)
    tf = c7.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "从“人操控逐台机器”走向“系统组织装备集群”"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    p = tf.add_paragraph()
    p.text = "• 人类的角色升级：目标定义者、安全边界设定者与核心关键节点审核者\n• 系统的角色担当：语言意图理解、全局资源调度、异构协同与异常重规划\n• 作业的常驻执行：机器人常驻于‘定点作业区’，接单即唤醒，完工就地返回对接位补能"
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(20)

    # Slide 8: DeepMatrix Architecture Overview
    s8 = add_blank_slide()
    add_header(s8, "DeepMatrix 体系：颠覆传统范式的软硬一体架构", "PART 2: ARCHITECTURE")
    c8 = add_card(s8, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c8.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "DeepMatrix 定义公式"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    p = tf.add_paragraph()
    p.text = "DeepMatrix = 定点作业区常驻基础设施 + 水下机器人硬件矩阵 + SEAgent 软件任务智能"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(10)

    p = tf.add_paragraph()
    p.text = "四大颠覆性特征："
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.space_before = Pt(20)

    p = tf.add_paragraph()
    p.text = "1. 定点作业区常驻（Resident Subsea Operations Area，项目定义）：围绕关键资产建立驻留作业区\n2. 按需唤醒（On-demand Wake）：平时低功耗休眠，接收指令后按流程唤醒\n3. 异构协同（Heterogeneous Fleet）：AUV 扫测 + 轻重 ROV 协作闭环\n4. 风险可控（Risk Managed）：水下现场无人、岸基监管、关键节点人工审批"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(8)

    # Slide 9: 3-Tier Architecture Detail
    s9 = add_blank_slide()
    add_header(s9, "DeepMatrix 三层总体架构与职责分工", "PART 2: ARCHITECTURE")
    tiers = [
        ("顶层：智能任务与认知系统", "面向自然语言交互发布，负责意图校验、全局任务图分解、风险推演与资产知识库沉淀", ACCENT_GREEN),
        ("中间层：环境理解与任务分配", "结合世界模型进行水下多模态建模、时空约束求解及多机器人协同调度", ACCENT_CYAN),
        ("底层：定点作业区常驻执行端", "由水下机器人硬件矩阵与海底对接站停靠、充电、通信基础设施构成的实体", TEXT_WHITE)
    ]
    for idx, (t, d, col) in enumerate(tiers):
        card = add_card(s9, Inches(0.8), Inches(1.8 + idx * 1.65), Inches(11.733), Inches(1.4))
        tf = card.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = t
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = col
        pd = tf.add_paragraph()
        pd.text = d
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_SILVER
        pd.space_before = Pt(4)

    # Slide 10: Resident Subsea Operations Area Execution (定点作业区执行机构)
    s10 = add_blank_slide()
    add_header(s10, "定点作业区常驻执行端：为长期作业而生", "PART 2: ARCHITECTURE")
    c10 = add_card(s10, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    if os.path.exists(os.path.join(robot_dir, "凤凰座.png")):
        s10.shapes.add_picture(os.path.join(robot_dir, "凤凰座.png"), Inches(1.2), Inches(2.2), Inches(4.5), Inches(4.0))
    tf = s10.shapes.add_textbox(Inches(6.0), Inches(2.0), Inches(6.2), Inches(4.5)).text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "‘定点作业区’（Resident Subsea Operations Area，项目定义）"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    pts = [
        "定点作业区硬核安放：牢固立足海床，耐泥沙冲刷沉降",
        "感应式补能：采用非接触式电能传输，降低水下插拔机械磨损",
        "水声中继与边缘节点：承载局部高频数据处理与指令转发",
        "去魔幻化专业设计：完全契合深海工程标准化接驳接口"
    ]
    for pt in pts:
        pi = tf.add_paragraph()
        pi.text = "• " + pt
        pi.font.size = Pt(12)
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(12)

    # Slide 11: Task Loop (Standalone Slide)
    s11 = add_blank_slide()
    add_header(s11, "上层核心机制：自然语言交互到资源调配的任务闭环", "PART 2: TASK CLOSED-LOOP")
    c11 = add_card(s11, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0), ACCENT_GREEN)
    if os.path.exists(soft_img1):
        s11.shapes.add_picture(soft_img1, Inches(6.8), Inches(2.0), Inches(5.5), Inches(4.5))
    tf = s11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.6), Inches(4.5)).text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "自然语言驱动的全流程闭环"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    steps = [
        "1. 意图解析：基于水下领域专用大模型拆解任务意图",
        "2. 边界反问：缺失约束时主动交互反问补齐",
        "3. 准入评估：结合世界模型与准入规则判定安全",
        "4. 约束求解：MILP 算法分配多机时间窗口与电量",
        "5. 全程监控：实时回传语义摘要并闭环归档"
    ]
    for st in steps:
        pi = tf.add_paragraph()
        pi.text = st
        pi.font.size = Pt(12)
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(10)

    # Slide 12: Knowledge Evolution & Traceback
    s12 = add_blank_slide()
    add_header(s12, "闭环演进：历史作业数据沉淀与知识回溯能力", "PART 2: KNOWLEDGE EVOLUTION")
    c12 = add_card(s12, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    if os.path.exists(soft_img2):
        s12.shapes.add_picture(soft_img2, Inches(6.8), Inches(2.0), Inches(5.5), Inches(4.5))
    tf = s12.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.6), Inches(4.5)).text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "数据反哺与自我进化"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    points = [
        "一次作业，永久沉淀：告别数据存进硬盘‘吃灰’现象",
        "多模态知识入库：声呐点云、视频切片、关节力力矩结构化",
        "历史处置检索：遭遇相似水流或紧固挂卡时，按版本检索历史处置方案",
        "水下资产履历构建：精准追踪每个水下阀门疲劳演变曲线"
    ]
    for pt in points:
        pi = tf.add_paragraph()
        pi.text = "• " + pt
        pi.font.size = Pt(12)
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(12)

    # Slide 13: Phoenix Fleet Overview
    s13 = add_blank_slide()
    add_header(s13, "水下机器人硬件矩阵：常驻水下作业的硬件底座", "PART 3: SUBSEA ROBOTICS")
    robots = [
        ("巡检 AUV", "AUV.png", "大范围水下地貌与管线扫测巡线"),
        ("观察级 ROV", "观察级ROV.png", "近场高清视觉确认与悬停复核"),
        ("凤凰工作级 ROV", "工作级ROV.png", "双臂高负载切阀与工程抢修"),
        ("海床作业装备构型参照", "凤凰座.png", "仅参考低矮宽体布局，非海底对接站实物")
    ]
    for idx, (title, img_name, desc) in enumerate(robots):
        x_pos = Inches(0.8 + idx * 2.98)
        card = add_card(s13, x_pos, Inches(1.8), Inches(2.78), Inches(5.0))
        img_path = os.path.join(robot_dir, img_name)
        if os.path.exists(img_path):
            try:
                s13.shapes.add_picture(img_path, x_pos + Inches(0.2), Inches(2.0), width=Inches(2.38), height=Inches(2.2))
            except Exception as e:
                pass
        tf = s13.shapes.add_textbox(x_pos, Inches(4.3), Inches(2.78), Inches(2.3)).text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(14)
        pt.font.bold = True
        pt.font.color.rgb = ACCENT_CYAN
        pt.alignment = PP_ALIGN.CENTER
        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(10)
        pd.font.color.rgb = TEXT_SILVER
        pd.space_before = Pt(6)
        pd.alignment = PP_ALIGN.CENTER

    # Slide 14: End-to-End Task Chain Coverage
    s14 = add_blank_slide()
    add_header(s14, "能力互补：覆盖从扫测、复核到工程干预的全任务链", "PART 3: SUBSEA ROBOTICS")
    c14 = add_card(s14, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c14.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "水下机器人全流程分工协作链"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    chain = [
        ("广域扫描探测", "巡检 AUV 率先出动，进行千米水下声呐扫测，发现渗漏异常语义"),
        ("近场高清确认", "唤醒观察级 ROV 悬停近距离观察，摄像头结合声呐定位精细故障"),
        ("强力工程干预", "凤凰工作级 ROV 出动双臂，自适应切换大扭矩控制对准切紧阀门止漏"),
        ("二次扫测闭环", "巡检 AUV 重新扫测确认渗漏消失，报告自动归档入库")
    ]
    for title, desc in chain:
        pi = tf.add_paragraph()
        pi.text = "➔ " + title
        pi.font.size = Pt(14)
        pi.font.bold = True
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(10)
        pd = tf.add_paragraph()
        pd.text = "    " + desc
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_SILVER

    # Slide 15: Resident Subsea Operations Area Infrastructure (补能与通信)
    s15 = add_blank_slide()
    add_header(s15, "定点作业区基础设施", "PART 3: RESIDENT INFRASTRUCTURE")
    c15 = add_card(s15, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c15.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "定点作业区基站四大硬核防护系统"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    infras = [
        ("泥沙自洁与防沉降机构", "适应复杂海床底质，防吸附沉降"),
        ("感应式充电接口", "避免湿插拔电极腐蚀损耗，具体效率以测试为准"),
        ("水声通信中继模块", "优先传输任务、状态与压缩事件摘要；覆盖与速率以链路预算和测试为准"),
        ("耐压防爆边缘算力舱", "本地运行世界模型轻量推演与应急降级逻辑")
    ]
    for t, d in infras:
        pi = tf.add_paragraph()
        pi.text = "• " + t + "：" + d
        pi.font.size = Pt(13)
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(12)

    # Slide 16: Software Module 1: Natural Language Interaction
    s16 = add_blank_slide()
    add_header(s16, "01. 基于领域专用模型训练的水下自然语言交互系统", "PART 4: SEAGENT 7 MODULES")
    c16 = add_card(s16, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0), ACCENT_CYAN)
    tf = c16.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "水下工程领域专用大模型交互"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p = tf.add_paragraph()
    p.text = "• 懂专业语料：自动映射‘紧固3号防喷器’至物理结构 ID\n• 模糊意图补全：下发指令缺少约束时，模型主动发起反问\n• 安全反问确认：临界高风险操作提示人类节点双重审核"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(12)

    if os.path.exists(soft_img3):
        s16.shapes.add_picture(soft_img3, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.0))

    # Slide 17: Software Module 2: World Model
    s17 = add_blank_slide()
    add_header(s17, "02. 世界模型与环境认知：预判动作影响与辅助准入", "PART 4: SEAGENT 7 MODULES")
    c17 = add_card(s17, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c17.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Latent 世界模型与动作推演"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    p = tf.add_paragraph()
    p.text = "1. 多模态融合：视觉摄像头 + 前向声呐点云 + 传感器姿态\n2. 动作条件推演：预判推力器喷射引致的泥沙遮挡与水流突变\n3. 准入门限判定：推演结果超安全阈值时，自动拦截误操作指令"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 18: Software Module 3: Multi-Robot Allocation
    s18 = add_blank_slide()
    add_header(s18, "03. 面向集群的多机器人任务分配与人工调配逻辑", "PART 4: SEAGENT 7 MODULES")
    c18 = add_card(s18, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c18.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "MILP 求解器与时空拓扑规划"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    p = tf.add_paragraph()
    p.text = "• 综合约束模型：整合电量、距离航程、工具载荷与水声窗口\n• 动态约束求解：采用 Gurobi / MAPPO 生成候选分配方案，性能以基准测试为准\n• 人工插队接口：保留专家随时干预与优先级重置入口"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 19: Software Module 4: Control Strategy (Starfish vs Stone Example)
    s19 = add_blank_slide()
    add_header(s19, "04. 基于对象特性的智能控制策略：柔性与刚体例证", "PART 4: SEAGENT 7 MODULES")
    if gen_force and os.path.exists(gen_force):
        s19.shapes.add_picture(gen_force, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    else:
        c19 = add_card(s19, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
        tf = c19.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = "柔性生物抓取 vs 坚硬金属切阀策略强对比"
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = ACCENT_GREEN
        p = tf.add_paragraph()
        p.text = "案例 A (柔性生物/海缆)：抓取海星或软线时，触发低刚度顺应性力控防压伤\n案例 B (坚硬阀门/石头)：拧紧金属阀门时，瞬间切换高刚度位置与 50Nm 扭矩控制"
        p.font.size = Pt(13)
        p.font.color.rgb = TEXT_WHITE
        p.space_before = Pt(16)

    # Slide 20: Software Module 5: Sub-task Process Management
    s20 = add_blank_slide()
    add_header(s20, "05. 子任务流程管理：勘察、测算全节点观测与保护", "PART 4: SEAGENT 7 MODULES")
    c20 = add_card(s20, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c20.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "FSM 状态机与关键工序卡位"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    p = tf.add_paragraph()
    p.text = "• 勘察阶段：多角度定位校验，确保环境无未知绳缆缠绕威胁\n• 测算阶段：基于三维视觉对准差值，校验工具咬合几何位置\n• 阶段性判据：每个子阶段必须满足安全打勾才允许推进下一步"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 21: Software Module 6: Anomaly Handling Breakdown
    s21 = add_blank_slide()
    add_header(s21, "06. 异常处理与降级机制：推进器与通信故障拆解", "PART 4: SEAGENT 7 MODULES")
    c21_1 = add_card(s21, Inches(0.8), Inches(1.8), Inches(5.7), Inches(5.0), RED_ALERT)
    tf = c21_1.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "故障拆解 A：水下推进器卡死/故障"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = RED_ALERT
    p = tf.add_paragraph()
    p.text = "• 触发容错动力重分配：利用其余推力器力矩补偿姿态\n• 评估挂卡风险：无法解脱时原地紧急抛载下锚等待救援"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(12)

    c21_2 = add_card(s21, Inches(6.833), Inches(1.8), Inches(5.7), Inches(5.0), ACCENT_CYAN)
    tf = c21_2.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "故障拆解 B：水声通信链路中断掉线"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p = tf.add_paragraph()
    p.text = "• 激活局部自治模式：继续完成安全阈值内的局部任务\n• 优雅降级路线：超时失联自动原路返回‘定点作业区’基站返回对接位"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(12)

    # Slide 22: Software Module 7: Knowledge Base Foundation
    s22 = add_blank_slide()
    add_header(s22, "07. 水下资产与海事知识库：系统的知识底座", "PART 4: SEAGENT 7 MODULES")
    c22 = add_card(s22, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c22.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "多源深海知识图谱支撑底座"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    p = tf.add_paragraph()
    p.text = "• 机器人动力学参数库：每款装备电机扭矩与极限工况数据\n• 海域水文流速历史库：不同季节涌浪、泥沙沉降演变数据\n• 海事标准规程与案例库：合规作业导则与历史故障诊断经验"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 23: Scenario Story (1): Wake-up
    s23 = add_blank_slide()
    add_header(s23, "场景闭环（1）：周期任务下发与定点作业区机器人按需唤醒", "PART 5: DEMO SCENARIO")
    c23 = add_card(s23, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c23.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "阶段一：常驻‘定点作业区’按需激活"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p = tf.add_paragraph()
    p.text = "• 接收经过审批的周期巡检任务，定点作业区海底对接站解除机械锁止\n• 巡检 AUV 解除接驳，沿开放式导向滑轨驶离对接位\n• 开启水下油气管线沿线的声呐与光学巡航扫测"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 24: Scenario Story (2): Anomaly Detection & Re-planning
    s24 = add_blank_slide()
    add_header(s24, "场景闭环（2）：异常识别、风险评估与作业重规划", "PART 5: DEMO SCENARIO")
    c24 = add_card(s24, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c24.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "阶段二：渗漏异常识别与多机动态调度"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RED_ALERT
    p = tf.add_paragraph()
    p.text = "• 巡检 AUV 发现疑似管线渗漏羽流，回传压缩事件摘要、置信度与位置\n• SEAgent 任务编排系统结合资产履历生成近场复核建议\n• 人员审批关键节点后，形成观察级或工作级 ROV 的候选任务"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 25: Scenario Story (3): Adaptive Intervention & Closed Loop
    s25 = add_blank_slide()
    add_header(s25, "场景闭环（3）：多机协同工程干预、复检与履历入库", "PART 5: DEMO SCENARIO")
    c25 = add_card(s25, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0), ACCENT_GREEN)
    tf = c25.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "阶段三：工程干预切阀止漏与复检沉淀"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p = tf.add_paragraph()
    p.text = "• 观察级 ROV 近距离高清锁定，工作级 ROV 切换 50Nm 刚度力控拧紧阀门\n• 渗漏阻断后，巡检 AUV 重新扫描确认，显示绿光打勾成功闭环\n• 全过程日志自动归档写入水下资产履历，反哺知识库"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 26: Media Video Capabilities Showcase
    s26 = add_blank_slide()
    add_header(s26, "实测验证：水下试池与海试视频能力展示", "PART 5: VALIDATION")
    c26 = add_card(s26, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    if os.path.exists(soft_img4):
        s26.shapes.add_picture(soft_img4, Inches(1.2), Inches(2.2), Inches(4.5), Inches(4.0))
    tf = s26.shapes.add_textbox(Inches(6.0), Inches(2.2), Inches(6.2), Inches(4.0)).text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "SEAgent 1.0 闭环控制实测录像"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p = tf.add_paragraph()
    p.text = "• 水池试验闭环：自然语言下发后机器人自主抓取物性演练\n• 真实工程能力证明：拒绝商业幻想，用客观测试数据说话\n• 闭环控制视频集成：演示 SEAgent 软硬件对接落地成果"
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_SILVER
    p.space_before = Pt(12)

    # Slide 27: 5-Stage Technical Roadmap
    s27 = add_blank_slide()
    add_header(s27, "工程路线：分阶段推进 DeepMatrix 从验证走向商业常驻", "PART 5: ROADMAP")
    c27 = add_card(s27, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c27.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "五阶段工程实施路径"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    stages = [
        ("阶段 1：仿真数字孪生", "已完成：构建仿真水下物理与传感器推演环境"),
        ("阶段 2：单机 AI 与语言接口", "已完成：SEAgent 1.0 闭环算法与控制接口验证"),
        ("阶段 3：定点作业区与海底对接站测试", "在研中：攻坚多机协同与定点作业区感应式补能闭环"),
        ("阶段 4：典型海域示范", "规划中：开展深远海油气/风电真实海域试验"),
        ("阶段 5：7x24 商业常驻", "终极目标：实现全自治 7×24 常驻商业运维")
    ]
    for st, d in stages:
        pi = tf.add_paragraph()
        pi.text = "• " + st + " — " + d
        pi.font.size = Pt(12)
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(10)

    # Slide 28: Company Strengths & 250+ Patents
    s28 = add_blank_slide()
    add_header(s28, "深海智人：超 250 项知识产权与水下工程研发底座", "PART 5: COMPANY STRENGTH")
    c28 = add_card(s28, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c28.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "深海智人 SEALIEN ROBOTICS 企业底蕴"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    
    p = tf.add_paragraph()
    p.text = "• 成立于 2023 年（广州）：专注于高阶智能深海机器人研发与制造\n• 知识产权积累：拥有超过 250 项专利及软件著作权知识产权底座\n• 硬核基础设施：拥有独立研发实验室、自研电机推力器与大型水池测试基地\n• 软硬一体落地：具备从机器人本体、控制台到 AI 决策算法的全栈研发能力"
    p.font.size = Pt(13)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(16)

    # Slide 29: Open Partnership & Ecosystem
    s29 = add_blank_slide()
    add_header(s29, "共建生态：开放软件接口与场景联合验证", "PART 5: PARTNERSHIP")
    c29 = add_card(s29, Inches(0.8), Inches(1.8), Inches(11.733), Inches(5.0))
    tf = c29.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "四大开放合作共赢方向"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    
    coops = [
        ("联合研发与课题申报", "合作攻坚国家及省部级深海重大智能装备课题"),
        ("真实海域场景示范", "与油气/风电业主合作开展定点作业区常驻示范应用"),
        ("水下标准化接口制定", "共同推动水下感应式补能与任务数据接口标准统一"),
        ("海洋复合人才共育", "与顶尖高校联合培养 AI + 海洋工程复合型人才")
    ]
    for t, d in coops:
        pi = tf.add_paragraph()
        pi.text = "1. " + t + "：" + d
        pi.font.size = Pt(13)
        pi.font.color.rgb = TEXT_WHITE
        pi.space_before = Pt(12)

    # Slide 30: Closing Vision
    s30 = add_blank_slide()
    c30 = add_card(s30, Inches(0.8), Inches(1.0), Inches(11.733), Inches(5.5))
    tf30 = c30.text_frame
    tf30.word_wrap = True
    tf30.vertical_anchor = MSO_ANCHOR.MIDDLE

    p = tf30.paragraphs[0]
    p.text = "DeepMatrix SYSTEM"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p.alignment = PP_ALIGN.CENTER

    p = tf30.add_paragraph()
    p.text = "DeepMatrix 要升级的，是整个海底作业的组织方式"
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = TEXT_WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(16)

    p = tf30.add_paragraph()
    p.text = "共同推动深海作业走向长期驻留、异构协同与体系自治的新时代"
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_SILVER
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(16)

    p = tf30.add_paragraph()
    p.text = "深海智人 SEALIEN ROBOTICS  |  官方网站：www.sealien.net  |  谢谢大家！"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(30)

    output_pptx = os.path.join(workspace_dir, "output", "DeepMatrix_30页全景汇报演示.pptx")
    prs.save(output_pptx)
    print("Successfully built 30-slide PPTX at:", output_pptx)

if __name__ == "__main__":
    build_presentation()
