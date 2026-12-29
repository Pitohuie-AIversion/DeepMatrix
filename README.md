# DeepMatrix 海底能源资源开发无人作业系统全景演示与自动化构建工具箱

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![Node.js ES Modules](https://img.shields.io/badge/node.js-ESM-green.svg)](https://nodejs.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

`DeepMatrix` 是针对**常驻式水下无人作业体系**（涵盖海底能源资源开发、海床驻留/对接基站、AUV/ROV 协调演进）打造的全景演示文稿构建、AI 图像处理与画质修复自动化工程代码库。

本项目包含了从演说文本编写、工程真实性校验、自动生成高品质 PPTX 演示文稿，到单页背景融合、OCR 文本提取、混合 AI 4K 超分及视频画质提升的全流程代码与工具链。

---

## 目录结构

```text
DeepMatrix/
├── build_expert_deck.py                              # DeepMatrix 30页专家汇报版 PPTX 核心生成脚本
├── build_30_slide_pptx.py                            # 30页全景演示生成逻辑
├── build_pptx.py                                     # PPTX 基础排版与组件样式库
├── video_enhance.py                                  # 基于 FFmpeg + Real-ESRGAN 的视频 4K AI 超分 CLI
├── DeepMatrix_全页内容与AI生图提示词手册_工程真实校正版.md  # 30页工程真实校正版 Prompt 与排版手册
├── DeepMatrix_完整演讲话术脚本.md                      # 35分钟专家汇报逐字稿
├── DeepMatrix_公开参数来源清单_20260721.md             # 量化数据与公开参数引用清单
├── 2026.7.20修改纪要.md                              # 架构审校与工程修改记录
├── 每页ppt分镜介绍.md                                # 分镜设计与视觉呈现规范
├── tools/                                            # 图像与演示文稿处理自动化工具箱
│   └── background_fusion/                            # 单页背景融合与 AI 重构工具链
│       ├── build_background_fusion.mjs               # 蓝白渐变背景融合与 PNG/PPTX 生成
│       ├── build_ai_deck.mjs                         # AI 超分融合版 PPTX 导出脚本
│       ├── build_hd_deck.mjs                         # 4K 高清版 PPTX 导出脚本
│       ├── build_text_rebuilt_deck.mjs               # AI 文字清理与矢量文本重制 PPTX 导出
│       ├── hybrid_ai_upscale.py                      # 混合边缘保护与 Real-ESRGAN 5K/4K 图像融合
│       ├── enhance_to_4k.py                          # Lanczos + Unsharp Mask 4K 提升
│       ├── ocr_extract_all.py                        # PaddleOCR 文字识别与坐标提取
│       ├── select_text_manifest.py                   # OCR 文字过滤与 Manifest 构建
│       ├── prepare_rebuild_assets.py                 # Telea 图像修复与底图文字擦除
│       └── package.json                              # 工具链依赖清单
└── .gitignore                                        # Git 忽略配置（已过滤大体积产物与环境）
```

---

## 🛠️ 核心功能模块与用法

### 1. 30页专家汇报演示文稿自动化构建

使用 Python 生成适配 Apple Keynote 风格的高质量 `.pptx` 文件：

```bash
python build_expert_deck.py
```

生成结果将存放在 `output/` 目录下（包括 HTML 预览与 PPTX 交付件）。

---

### 2. 视频 4K AI 画质修复工具 (`video_enhance.py`)

结合 FFmpeg 与 Real-ESRGAN Vulkan 引擎完成视频拆帧和画质放大。合成时直接复制原视频的第一条音轨，无音轨的视频也可处理。可选安装 ffprobe 以保留分数帧率。

```bash
# 基础用法（默认 4x 超分，输出带 _enhanced 后缀的视频）
python video_enhance.py input_video.mp4

# 指定模型与放大倍数
python video_enhance.py input_video.mp4 -o output_4k.mp4 -m realesrgan-x4plus -s 4
```

---

输入和输出必须是不同文件，且输出目录需已存在。临时帧存放在输出目录下的独立文件夹。工具会检查拆帧与增强后的 PNG 序列，确认编号连续、文件非空、帧数一致。若解码失败或最终编码帧数与拆帧结果不符，工具会保留已有的输出文件。音频采用直拷，目标容器需支持源音频编码。对于可变帧率视频，工具仍按固定帧率输出。

运行 `python -m unittest discover -s tests -v` 可检查错误处理和流程。安装 FFmpeg 后还会验证无音轨和 PCM 音轨两种视频的拆帧与合成，以及增强帧缺失或损坏时的文件保护。测试使用合成视频和模拟的超分步骤，无需 Vulkan。

### 3. 背景融合与 AI 重构工具链 (`tools/background_fusion/`)

针对历史幻灯片单页图像进行蓝白渐变背景替换、OCR 提取与文字修复：

#### (1) 背景融合处理
```bash
node tools/background_fusion/build_background_fusion.mjs
```

#### (2) 混合 AI 超分 (Real-ESRGAN + 边缘保护遮罩)
```bash
python tools/background_fusion/hybrid_ai_upscale.py
```

#### (3) OCR 识别与矢量文本重制
```bash
# 1. 提取文字坐标
python tools/background_fusion/ocr_extract_all.py

# 2. 生成清理底图与清单
python tools/background_fusion/prepare_rebuild_assets.py

# 3. 导出包含矢量文本框的重制 PPTX
node tools/background_fusion/build_text_rebuilt_deck.mjs
```

---

## 📖 工程与审核规范

详细的 DeepMatrix 30 页全景架构设计、7 大核心软件模块拆分规范、视觉 Prompt 手册及演说口播，请参考项目根目录下的 Markdown 手册：
- [DeepMatrix 全页内容与 AI 生图提示词手册（工程真实校正版）](DeepMatrix_全页内容与AI生图提示词手册_工程真实校正版.md)
- [DeepMatrix 完整演讲话术脚本](DeepMatrix_完整演讲话术脚本.md)
- [DeepMatrix 公开参数来源清单](DeepMatrix_公开参数来源清单_20260721.md)

---

## 📄 开源许可

本项目遵循 MIT 许可证。
