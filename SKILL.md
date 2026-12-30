---
name: mechanical-design-buddy
description: 机械设计搭子。用户说“设计搭子”、机械设计、SW 或 SolidWorks 建模装配、UG 或 NX 制图、AutoCAD 出图、五金冲压模具、连续模排样、工程图、拆图、送料冲压运动仿真、重播模具动作时使用。根据目标调用本地 CAD 技能，完成建模、检查和交付。
---

# 机械设计搭子

使用中文，沿用当前项目与用户指定的软件。先区分新设计、改图、出图、回放、物理仿真。若只要求回放，直接定位已验证的运动装配，不重建模具。动作涉及当前文档时先核对完整路径、版本、单位和活动部件。不要覆盖未保存工作。

## 工作入口

技能根目录为本文件所在目录，兄弟技能位于上一级。调用下列对应技能时先读其 SKILL.md。只读取本次任务所需内容。缺项时检查另一客户端的同名技能。需要环境检查时运行 python scripts/check.py [项目根目录]，其中路径相对于技能根目录。结果只说明文件和注册状态，实际可用性以软件回读为准。

| 任务 | 优先入口 | 核对内容 |
|---|---|---|
| SW 2026 零件、组件、装配 | solidworks-automation，先执行其 scripts/sw_preflight.py --no-install | 优先原生草图与特征，检查重建、约束程度、体积、组件坐标和外部引用 |
| UG NX 2506 | nx-stamping-die、nx-gui-session、nx-modeling，复杂批处理参考 nx-journal | 先发现实际 MCP 工具并调用 nx_status。核实工作路径、单位、前台或后台。不同 NX 版本的接口需实测 |
| AutoCAD 二维 | solidworks-automation/subskills/autocad-automation | 优先本机验证的 .NET 命令。无原生写入能力时交付经验证的 DXF，明确 DWG 状态 |
| 工程图 | SW 用 solidworks-automation/subskills/solidworks-engineering-drawing，UG 用 NX Drafting，独立二维走 AutoCAD | 核对投影、基准、孔表、剖视、尺寸单位、比例、数量与 PDF 可读性 |
| 五金模具 | stamping-die-drawing、tool-die-maker、dfm，按指定平台接入 | 读 references/die.md。材料和机台数据不明时只出评审件。商业项目跳过仅限非商业许可的素材 |
| 运动与仿真 | 读 references/motion.md | 区分几何动画、运动配合、动力学和成形分析。确认播放对象和结果 |

## 执行与交付

1. 读取输入实体、图纸和已有清单。统一坐标与单位，SW API 长度常用米，工程尺寸默认毫米。用户指定的公差、间隙和版次优先。关键信息缺失时先做可逆评审工作，列明待确认项。
2. 延续原工程，修改前另存版本或复制相关依赖。跨平台用 STEP 传实体、DXF 传二维，保留原生格式，注明导入体与参数特征的区别。不可仅改扩展名。
3. 按请求生成实际文件并重新打开校验。装配检查零件数量、变换、缺件、压缩/隐藏状态和干涉。工程图检查尺寸遗漏、重叠和 BOM 关联。批量交付打包全部依赖并验证压缩包。
4. 报告已做的工作、可打开的绝对路径、验证数值、假设和未验证项。不要把安装状态、文件存在、后台运行、刚体动画或视觉检查当成前台播放、力学求解或生产放行。
