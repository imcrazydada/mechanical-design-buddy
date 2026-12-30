# 机械设计搭子 · Mechanical Design Buddy

面向 Codex 和 WorkBuddy 的中文机械设计技能。它提供 SolidWorks、Siemens NX、AutoCAD 的协作流程，以及一个可单独使用的平板冲压件 STEP 试排工具。

## 快速试排

在仓库根目录运行以下命令。将输入文件换成自己的单实体平板 STEP，厚度沿 Z，轮廓由直线和圆弧组成。尺寸单位为毫米。

```sh
python -m pip install cadquery ezdxf
python scripts/layout.py blank.step layout-result --angle 90 --edge 1.5 --web 2 --gap 2 --lanes 2 --count 7
```

输出目录必须尚不存在。打开 `strip.dxf` 查看平行排样，读取 `layout.json` 比较不同排数的步距、料宽与净利用率。示例参数只用于演示。详见[排样与模具评审](references/die.md)。

## 作为技能使用

将含有 SKILL.md 的整个目录命名为 `mechanical-design-buddy`，放在 Codex 的 `~/.codex/skills/` 或 WorkBuddy 的 `~/.workbuddy/skills/` 下。重新加载技能后可说“机械设计搭子，比较这张平板件一出一和一出二的排样”。

运行 `python scripts/check.py` 查看本机技能和 CAD 接口，追加项目目录可汇总图纸和模型文件数量。检查不会启动 CAD。

## 使用范围

原生建模、出图和[运动回放](references/motion.md)需要自行安装相应 CAD 软件、授权、配套技能或接口。本仓库不附带厂商软件、客户模型或第三方技能。试排不能替代工位设计、强度校核和试模。
