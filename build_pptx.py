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
BENTO_BORDER = RGBColor(50, 50, 60)     # Hairline Silver Border
TEXT_WHITE = RGBColor(255, 255, 255)   # Pristine White Title
TEXT_SILVER = RGBColor(161, 161, 166)  # Apple Subtitle Silver #A1A1A6
ACCENT_CYAN = RGBColor(90, 200, 250)   # Apple Cyan #5AC8FA
ACCENT_GREEN = RGBColor(52, 199, 89)   # Apple Green #34C759
RED_ALERT = RGBColor(255, 69, 58)      # Apple Red #FF453A

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    workspace_dir = r"d:\📁 05_Documents_and_Admin (文档与行政区)\DeepMatrix"
    pic_dir = os.path.join(workspace_dir, "pic")
    robot_dir = os.path.join(pic_dir, "robot-pic")
    soft_dir = os.path.join(pic_dir, "software-demo-pic")

    def add_blank_slide():
        slide = prs.slides.add_slide(blank_layout)
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_BLACK
        bg.line.fill.background()
        return slide

    def add_apple_header(slide, title_text, category_text="DeepMatrix"):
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
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_WHITE
        p_title.font.name = "Microsoft YaHei"
        p_title.space_before = Pt(4)

    # -------------------------------------------------------------
    # Slide 1: Apple Hero Keynote Cover
    # -------------------------------------------------------------
    slide1 = add_blank_slide()

    hero_bento = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.0), Inches(11.733), Inches(5.5))
    hero_bento.fill.solid()
    hero_bento.fill.fore_color.rgb = BENTO_CARD_BG
    hero_bento.line.color.rgb = BENTO_BORDER
    hero_bento.line.width = Pt(1)

    tf1 = hero_bento.text_frame
    tf1.word_wrap = True
    tf1.vertical_anchor = MSO_ANCHOR.MIDDLE

    p0 = tf1.paragraphs[0]
    p0.text = "DeepMatrix KEYNOTE"
    p0.font.size = Pt(11)
    p0.font.bold = True
    p0.font.color.rgb = ACCENT_CYAN
    p0.font.name = "Arial"
    p0.alignment = PP_ALIGN.CENTER

    p1 = tf1.add_paragraph()
    p1.text = "DeepMatrix. Subsea autonomy, redefined."
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = TEXT_WHITE
    p1.font.name = "Arial"
    p1.alignment = PP_ALIGN.CENTER
    p1.space_before = Pt(10)

    p2 = tf1.add_paragraph()
    p2.text = "常驻式海底无人作业总体架构与 SEAgent 任务智能"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_SILVER
    p2.font.name = "Microsoft YaHei"
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(10)

    p3 = tf1.add_paragraph()
    p3.text = "长期驻留  •  按需唤醒  •  异构协同  •  少人干预  •  风险可控  •  持续进化"
    p3.font.size = Pt(13)
    p3.font.color.rgb = ACCENT_GREEN
    p3.font.name = "Microsoft YaHei"
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(24)

    # -------------------------------------------------------------
    # Slide 2: Bento Paradigm Shift (Legacy vs. DeepMatrix)
    # -------------------------------------------------------------
    slide2 = add_blank_slide()
    add_apple_header(slide2, "范式转变：从“单机替代”到“体系赋能”", "PARADIGM SHIFT")

    # Bento Box 1: Legacy
    b1 = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    b1.fill.solid()
    b1.fill.fore_color.rgb = BENTO_CARD_BG
    b1.line.color.rgb = RED_ALERT
    b1.line.width = Pt(1)
    tf_b1 = b1.text_frame
    tf_b1.word_wrap = True

    p = tf_b1.paragraphs[0]
    p.text = "传统单机模式瓶颈"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = RED_ALERT
    p.font.name = "Microsoft YaHei"

    pts1 = [
        ("极度依赖母船", "天价租船成本、受限于恶劣海况天气窗口"),
        ("人工遥控主导", "解决局部环节，缺乏跨装备、跨周期协同"),
        ("弱通信传输受限", "水下低带宽与高时延，无法支撑密集自治"),
        ("作业经验未沉淀", "历史数据无法转化为可推理的企业数字资产")
    ]
    for title, desc in pts1:
        pi = tf_b1.add_paragraph()
        pi.text = "— " + title
        pi.font.size = Pt(13)
        pi.font.bold = True
        pi.font.color.rgb = TEXT_WHITE
        pi.font.name = "Microsoft YaHei"
        pi.space_before = Pt(12)
        
        pd = tf_b1.add_paragraph()
        pd.text = "   " + desc
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_SILVER
        pd.font.name = "Microsoft YaHei"

    # Bento Box 2: DeepMatrix
    b2 = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    b2.fill.solid()
    b2.fill.fore_color.rgb = BENTO_CARD_BG
    b2.line.color.rgb = ACCENT_GREEN
    b2.line.width = Pt(1)
    tf_b2 = b2.text_frame
    tf_b2.word_wrap = True

    p = tf_b2.paragraphs[0]
    p.text = "DeepMatrix 体系化自治"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.font.name = "Microsoft YaHei"

    pts2 = [
        ("常驻海底基础设施", "摆脱水面母船支撑，实现 24/7 按需快速唤醒"),
        ("任务驱动系统协同", "由“人操作单机”转向“人定义目标，系统组织作业”"),
        ("异构装备协同分工", "AUV(广域巡检) + ROV(近场干预) + 重型机器人闭环"),
        ("能力持续闭环演进", "基于 SEAgent 与世界模型，持续积累经验与策略")
    ]
    for title, desc in pts2:
        pi = tf_b2.add_paragraph()
        pi.text = "+ " + title
        pi.font.size = Pt(13)
        pi.font.bold = True
        pi.font.color.rgb = TEXT_WHITE
        pi.font.name = "Microsoft YaHei"
        pi.space_before = Pt(12)

        pd = tf_b2.add_paragraph()
        pd.text = "   " + desc
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_SILVER
        pd.font.name = "Microsoft YaHei"

    # -------------------------------------------------------------
    # Slide 3: Three-Tier Subsea Architecture Bento
    # -------------------------------------------------------------
    slide3 = add_blank_slide()
    add_apple_header(slide3, "总体架构：DeepMatrix 三层协同闭环体系", "SYSTEM ARCHITECTURE")

    tiers = [
        ("01  软件矩阵：SEAgent 任务编排", "面向自然语言任务发布，负责环境理解、多机任务分解、资源调度、策略选择、子任务监控、异常处置与知识积累闭环。", ACCENT_GREEN),
        ("02  硬件矩阵：异构执行端装备", "由广域巡检 AUV、近场观测电动 ROV、工作级 ROV 及专用重型机器人构成异构分工执行实体。", ACCENT_CYAN),
        ("03  基础设施：海底对接站保障与边缘计算", "承担驻留停靠、感应式补能、通信中继、数据回传、边缘计算支撑与安全恢复。", TEXT_WHITE)
    ]

    for idx, (title, desc, color) in enumerate(tiers):
        card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6 + idx * 1.65), Inches(11.733), Inches(1.4))
        card.fill.solid()
        card.fill.fore_color.rgb = BENTO_CARD_BG
        card.line.color.rgb = BENTO_BORDER
        card.line.width = Pt(1)
        
        tf = card.text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = color
        pt.font.name = "Microsoft YaHei"

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(11)
        pd.font.color.rgb = TEXT_SILVER
        pd.font.name = "Microsoft YaHei"
        pd.space_before = Pt(4)

    # -------------------------------------------------------------
    # Slide 4: Subsea Robot Fleet Showcase
    # -------------------------------------------------------------
    slide4 = add_blank_slide()
    add_apple_header(slide4, "硬件矩阵：常驻海底异构机器人与基础设施", "HARDWARE MATRIX")

    robots = [
        ("广域巡检 AUV", "AUV.png", "大范围地貌扫描巡检"),
        ("观察级电动 ROV", "观察级ROV.png", "近场高清观测轻型干预"),
        ("工作级 ROV", "工作级ROV.png", "重型切阀水下工程作业"),
        ("金牛座机器人", "金牛座.png", "专用重型作业机器人"),
        ("海床作业装备构型参照", "凤凰座.png", "仅参考低矮宽体布局，非海底对接站实物")
    ]

    for idx, (title, img_name, desc) in enumerate(robots):
        x_pos = Inches(0.8 + idx * 2.38)
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(1.6), Inches(2.2), Inches(5.2))
        card.fill.solid()
        card.fill.fore_color.rgb = BENTO_CARD_BG
        card.line.color.rgb = BENTO_BORDER
        card.line.width = Pt(1)

        img_path = os.path.join(robot_dir, img_name)
        if os.path.exists(img_path):
            try:
                slide4.shapes.add_picture(img_path, x_pos + Inches(0.1), Inches(1.75), width=Inches(2.0), height=Inches(2.4))
            except Exception as e:
                print(f"Error adding robot img {img_name}: {e}")

        tf = slide4.shapes.add_textbox(x_pos, Inches(4.3), Inches(2.2), Inches(2.2)).text_frame
        tf.word_wrap = True
        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(13)
        pt.font.bold = True
        pt.font.color.rgb = ACCENT_CYAN
        pt.font.name = "Microsoft YaHei"
        pt.alignment = PP_ALIGN.CENTER

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(10)
        pd.font.color.rgb = TEXT_SILVER
        pd.font.name = "Microsoft YaHei"
        pd.space_before = Pt(6)
        pd.alignment = PP_ALIGN.CENTER

    # -------------------------------------------------------------
    # Slide 5: Software Matrix & SEAgent Master Diagram
    # -------------------------------------------------------------
    slide5 = add_blank_slide()
    add_apple_header(slide5, "软件矩阵：以 SEAgent 为核心的体系任务智能", "SOFTWARE MATRIX")

    b_left = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    b_left.fill.solid()
    b_left.fill.fore_color.rgb = BENTO_CARD_BG
    b_left.line.color.rgb = BENTO_BORDER
    b_left.line.width = Pt(1)
    tf_l = b_left.text_frame
    tf_l.word_wrap = True

    p = tf_l.paragraphs[0]
    p.text = "SEAgent 的任务编排定位与能力"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.font.name = "Microsoft YaHei"

    points = [
        "介于人的任务需求与底层硬件控制系统之间的任务编排与调度层",
        "自然语言任务解析：将抽象目标分解为依赖约束关系图",
        "全局多机资源调度：结合电量、载荷、通信动态分配方案",
        "多模态环境态势推演：基于世界模型实现状态预测与风险推演",
        "异常子任务监控：结合专家经验库实现自动归因与重规划",
        "资产知识库演进：自动沉淀作业案例与规程，形成企业资产"
    ]
    for pt in points:
        pi = tf_l.add_paragraph()
        pi.text = "• " + pt
        pi.font.size = Pt(11)
        pi.font.color.rgb = TEXT_WHITE
        pi.font.name = "Microsoft YaHei"
        pi.space_before = Pt(8)

    soft_img1 = os.path.join(soft_dir, "897c37333025ca73dc91c8bb79ab93d2.jpg")
    if os.path.exists(soft_img1):
        try:
            slide5.shapes.add_picture(soft_img1, Inches(6.7), Inches(1.6), Inches(5.8), Inches(5.2))
        except Exception as e:
            print(f"Error inserting software diagram: {e}")

    # -------------------------------------------------------------
    # Slide 6: AI Subsystems 1 & 2
    # -------------------------------------------------------------
    slide6 = add_blank_slide()
    add_apple_header(slide6, "AI 子系统版图：感知与智能任务分配 (1 & 2)", "SUB-SYSTEMS 01-02")

    b1 = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    b1.fill.solid()
    b1.fill.fore_color.rgb = BENTO_CARD_BG
    b1.line.color.rgb = BENTO_BORDER
    tf1 = b1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "01. 基于世界模型的多模态环境感知"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf1.add_paragraph()
    p.text = "【定位】面向水下复杂场景多模态状态建模与态势预测\n\n【核心问题】\n1. 融合视觉、声呐、传感器与任务上下文，构建统一环境表征。\n2. 表达流速、浊度、能见度与障碍物等关键任务变量。\n3. 预测短时间内环境变化并输出置信度与决策语义。\n\n【技术路线】\n多模态大模型(VLM) + 视频 Encoder + 动作输入 + Latent世界模型 + LLM解释输出。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    b2 = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    b2.fill.solid()
    b2.fill.fore_color.rgb = BENTO_CARD_BG
    b2.line.color.rgb = BENTO_BORDER
    tf2 = b2.text_frame
    tf2.word_wrap = True
    p = tf2.paragraphs[0]
    p.text = "02. 水下多智能体任务分配与决策"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf2.add_paragraph()
    p.text = "【定位】多机器人、多任务、多约束决策中枢\n\n【核心问题】\n1. 将自然语言指令转化为任务依赖图与约束集合。\n2. 抽象机器人能力、时间窗口、能源与安全约束。\n3. 环境变化或装备异常时执行动态重规划，性能以基准测试为准。\n\n【技术路线】\nLLM任务解析 + 约束生成 + MILP/Gurobi求解 + MARL/MAPPO搜索 + 方案解释。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    # -------------------------------------------------------------
    # Slide 7: AI Subsystems 3 & 4
    # -------------------------------------------------------------
    slide7 = add_blank_slide()
    add_apple_header(slide7, "AI 子系统版图：策略选择与水下资产知识库 (3 & 4)", "SUB-SYSTEMS 03-04")

    b3 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    b3.fill.solid()
    b3.fill.fore_color.rgb = BENTO_CARD_BG
    b3.line.color.rgb = BENTO_BORDER
    tf3 = b3.text_frame
    tf3.word_wrap = True
    p = tf3.paragraphs[0]
    p.text = "03. 基于状态信息的策略选择与决策"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf3.add_paragraph()
    p.text = "【定位】不同环境与作业状态下的控制模式编排\n\n【核心问题】\n1. 根据环境、作业目标与机器人状态实时选择最佳执行策略。\n2. 从历史任务案例与异常处置中自适应学习编排经验。\n3. 提供透明可解释的策略推荐而非单调规则匹配。\n\n【技术路线】\nLLM/Agent 策略编排 + 案例库 RAG + 上下文 Bandit / 强化学习 + 工具调用框架。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    b4 = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    b4.fill.solid()
    b4.fill.fore_color.rgb = BENTO_CARD_BG
    b4.line.color.rgb = BENTO_BORDER
    tf4 = b4.text_frame
    tf4.word_wrap = True
    p = tf4.paragraphs[0]
    p.text = "04. 水下资产知识库与运维决策"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf4.add_paragraph()
    p.text = "【定位】水下资产与装备长期知识管理与运维智能\n\n【核心问题】\n1. 构建水下资产结构化档案、拓扑部件关系与履历档案。\n2. 将声呐、视频、传感器日志及人工结论自动结构化入库。\n3. 基于演化规律自动生成巡检建议、维修清单与客制报告。\n\n【技术路线】\nLLM + RAG + 知识图谱 + 多模态信息提取 + 专家规程推理。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    # -------------------------------------------------------------
    # Slide 8: AI Subsystems 5 & 6
    # -------------------------------------------------------------
    slide8 = add_blank_slide()
    add_apple_header(slide8, "AI 子系统版图：子任务监控与弱通信协同 (5 & 6)", "SUB-SYSTEMS 05-06")

    b5 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    b5.fill.solid()
    b5.fill.fore_color.rgb = BENTO_CARD_BG
    b5.line.color.rgb = BENTO_BORDER
    tf5 = b5.text_frame
    tf5.word_wrap = True
    p = tf5.paragraphs[0]
    p.text = "05. 子任务监控与异常处理"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf5.add_paragraph()
    p.text = "【定位】任务执行阶段识别、完成判定与异常归因处置\n\n【核心问题】\n1. 准确识别当前任务阶段，判断前置条件与人工审核节点。\n2. 映射传感器与视觉日志为高层子任务完成判定状态。\n3. 对异常进行风险分级归因，自动生成处置指导建议。\n\n【技术路线】\nLLM状态推理 + VLM识别推理 + 状态机/规则库 + 异常案例 RAG + 专家经验库。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    b6 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(1.6), Inches(5.6), Inches(5.2))
    b6.fill.solid()
    b6.fill.fore_color.rgb = BENTO_CARD_BG
    b6.line.color.rgb = BENTO_BORDER
    tf6 = b6.text_frame
    tf6.word_wrap = True
    p = tf6.paragraphs[0]
    p.text = "06. 水下弱通信语义协同与群体认知"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN

    p = tf6.add_paragraph()
    p.text = "【定位】受限通信条件下用极少信息达成高效群体协同\n\n【核心问题】\n1. 压缩声呐、图像与日志为任务紧密相关的高维语义包。\n2. 评估事件通信价值，控制事件触发通信门限。\n3. 在高时延与断连链路下共享 Belief State，维持局部自治。\n\n【技术路线】\nLLM语义摘要 + 信息价值评估 + 事件触发通信 + Belief Sharing + 分布式 MARL。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    # -------------------------------------------------------------
    # Slide 9: Subsystem 7 & Master Architecture
    # -------------------------------------------------------------
    slide9 = add_blank_slide()
    add_apple_header(slide9, "AI 子系统版图：长期自治 Agent 与总体蓝图 (7)", "SUB-SYSTEM 07")

    b7 = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2))
    b7.fill.solid()
    b7.fill.fore_color.rgb = BENTO_CARD_BG
    b7.line.color.rgb = BENTO_BORDER
    tf7 = b7.text_frame
    tf7.word_wrap = True
    p = tf7.paragraphs[0]
    p.text = "07. 驻留式水下机器人长期自治 Agent"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN

    p = tf7.add_paragraph()
    p.text = "【定位】面向长期驻留、周期巡检与突发响应运营智能\n\n【核心问题】\n1. 基于资产风险与履历自动生成周期性巡检运维计划。\n2. 动态平衡电池电量、健康状态、通信窗口与任务优先级。\n3. 优雅处理周期任务与突发抢占插队的调度与延期。\n4. 构建长短期任务记忆，复用故障处置规律。\n\n【技术路线】\n长期规划 Agent + 资产 RAG + 调度优化 + 机器人健康建模 + 记忆系统。"
    p.font.size = Pt(11)
    p.font.color.rgb = TEXT_SILVER

    soft_img2 = os.path.join(soft_dir, "cdd010c1bca3873a17cc70a9f3b3cf72.jpg")
    if os.path.exists(soft_img2):
        try:
            slide9.shapes.add_picture(soft_img2, Inches(6.7), Inches(1.6), Inches(5.8), Inches(5.2))
        except Exception as e:
            print(f"Error inserting master plan picture: {e}")

    # -------------------------------------------------------------
    # Slide 10: Apple Closing Vision
    # -------------------------------------------------------------
    slide10 = add_blank_slide()

    card10 = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.2), Inches(11.733), Inches(5.2))
    card10.fill.solid()
    card10.fill.fore_color.rgb = BENTO_CARD_BG
    card10.line.color.rgb = BENTO_BORDER
    card10.line.width = Pt(1)

    tf10 = card10.text_frame
    tf10.word_wrap = True
    tf10.vertical_anchor = MSO_ANCHOR.MIDDLE

    p = tf10.paragraphs[0]
    p.text = "Designed for the ocean floor.\nEngineered for autonomy."
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = ACCENT_GREEN
    p.font.name = "Arial"
    p.alignment = PP_ALIGN.CENTER

    p_body = tf10.add_paragraph()
    p_body.text = "让整个海底作业体系具备智能"
    p_body.font.size = Pt(22)
    p_body.font.bold = True
    p_body.font.color.rgb = TEXT_WHITE
    p_body.font.name = "Microsoft YaHei"
    p_body.alignment = PP_ALIGN.CENTER
    p_body.space_before = Pt(16)

    p_call = tf10.add_paragraph()
    p_call.text = "共同推动海底能源开发由遥操主导、单机自动化\n走向长期驻留、异构协同和体系自治的新时代。"
    p_call.font.size = Pt(14)
    p_call.font.color.rgb = TEXT_SILVER
    p_call.font.name = "Microsoft YaHei"
    p_call.alignment = PP_ALIGN.CENTER
    p_call.space_before = Pt(20)

    output_pptx = os.path.join(workspace_dir, "DeepMatrix主旨报告_Apple致敬版.pptx")
    try:
        prs.save(output_pptx)
        print(f"Apple Edition PPTX generated at: {output_pptx}")
    except Exception as e:
        print(f"Error saving pptx: {e}")

if __name__ == "__main__":
    create_deck()
