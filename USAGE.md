# Social Content Studio 应用说明

本说明介绍如何把 `social-content-studio` 安装到支持 Skills 的 Codex 或 ChatGPT 环境，并开始使用。安装包已融合专业流程、参考资料和模板，不需要另外安装原来的 TVC Skills。

## 安装包内容

- 一个 Skill 入口：`social-content-studio/SKILL.md`
- 54 份原始 Markdown 来源资料，合计约 391 KB，其中含 8 份原始模板；完整正文集中在 `references/complete-professional-source-library.md`，专业流程按需并入各工作流手册。
- 两个可选表格转换脚本：将 TSV 转成 CSV 或 XLSX。
- 只保留一个可调用的 `SKILL.md` 入口；原来的专业 Skill 目录已融合，不需要另装或调用。
- 不包含图像或视频模型、渲染器、API 密钥。31 个 Seedance 评估案例随包提供，可用于人工复盘。原技能的界面配置收录为只读核对资料。

## 开源许可

融合版使用 [MIT 许可证](LICENSE)。再分发时请随附项目许可证和三份上游版权与许可声明，作者、来源版本及对应技能见[第三方声明](THIRD_PARTY_NOTICES.md)。

## 在 Codex 中安装

Windows 全新安装可使用个人技能目录 `~/.agents/skills`。已有安装请更新 Codex 已识别的同名目录，部分环境使用 `~/.codex/skills`。把以下命令里的 ZIP 路径替换成实际下载位置：

```powershell
$skillDir = Join-Path $env:USERPROFILE ".agents\skills"
New-Item -ItemType Directory -Path $skillDir -Force | Out-Null
Expand-Archive -LiteralPath "C:\Users\YourName\Downloads\social-content-studio-v1.4.1.zip" -DestinationPath $skillDir -Force
Test-Path (Join-Path $skillDir "social-content-studio\SKILL.md")
```

最后一行应返回 `True`。正确结构是：

```text
%USERPROFILE%\.agents\skills\social-content-studio\SKILL.md
```

带版本号的发布 ZIP 已有正确的根文件夹。如果从 GitHub 的 **Code → Download ZIP** 下载的是源码，先把含有 `SKILL.md` 的文件夹改名为 `social-content-studio`，再放入技能目录。若解压后出现 `skills\social-content-studio\social-content-studio\SKILL.md`，说明多嵌套了一层，请把内层文件夹移到 `skills` 目录下。

安装后打开新的 Codex 会话，在请求前写：

```text
$social-content-studio
```

Codex 也可能按任务自动选择 Skill；显式调用更容易确认它正在使用。刚安装后若找不到 Skill，检查路径并开始新会话。

## 在 ChatGPT 中安装

ChatGPT 和 Codex 的 Skills 分开管理。在 ChatGPT 侧栏进入 **Plugins → Skills → Create → Upload from your computer**，按界面提示上传 ZIP 或已解压的 `social-content-studio` 文件夹。等待扫描并完成安装。使用时在输入框输入 `@`，从列表选中 `social-content-studio`，再写任务。

Skills 是否可用取决于账号方案、产品开放情况和工作区设置。按当前官方帮助说明，符合条件的 Business、Enterprise、Healthcare 和 Edu 账号可使用；管理员也可能限制上传或安装。如果看不到 Skills 页面，先检查账号和工作区权限。

普通 GPT 对话没有 Skills 功能时，仅把 ZIP 解压到电脑不会让它自动识别或持久调用。把文件上传到单次对话可作为临时参考，但不会注册成 `$social-content-studio` Skill。

## Skill 的工作流程

1. **读取已有资料**：查看当前对话、产品文件、品牌要求和最近发布内容，沿用已确认的信息。
2. **确认产品信息和发布平台。** 先从资料整理经核实的功能、受众、市场和限制。首次为品牌准备发布内容，如果还没选平台，Skill 会把“这次发哪些平台？”和必要的产品问题一起问。简报里已经选了就直接沿用。平时发多个平台，本次也可以指定只做其中一个。
3. **选择所需创作阶段**：根据任务使用 brief、创意方案、导演阐述、分镜、提示词、修改或制作交接等完整方法。常规社媒任务不会自动展开整套 TVC 流程；需要 Seedance/TVC 长片方法时，再从完整来源库按模块读取。
4. **先说明视频是否值得分版本。** 如果同一段画面能让各平台观众看懂，给一条共用提示词。能靠裁切或移字幕解决的差异，附剪辑说明。只有需要不同的表演、机位或证明过程时，才分别写完整提示词。
5. **按观众看完要做什么来写。** 剧情从人物正在做的事切入，用选择和结果收尾。答疑把答案或辨认依据放在前三秒。操作演示从起始状态拍到操作成功，长按和等待按实际用时安排。已约定按剧情连载的系列延续剧情。各平台文案仍按本次选中的渠道分别写。
6. **交付前核对**：检查产品事实、品牌要求、平台格式、时间线、限制条件和来源。不会编造参数、功能、用户评价或法规结论。

提前做某一集时，稿件标明计划发布日和实际交稿日。计划当天再次运行会识别已有稿；要求改稿、加更或调换排期时，按当次指示处理。教程只有信号、没有固定等待时间时，按实机信号松手。系列需要复用动态尾帧时，视频提示词与剪辑交接分开，交接写明母版和它占用的成片区间。

写分镜或带时间的提示词时，先在纸上试走最难的一镜，检查机位、手上动作、台词和字幕能否配合，再交付修好的稿。发布文案沿用实际账号的口吻；品牌可以描述演员的动作，创始人或达人可以用第一人称讲资料已确认的亲身经历。

### 产品更正、周更与成片返修

- 产品资料有更正时，写明已确认的新事实和适用范围。例如，“仅德国版 B 的盒内附带支架，请改本批草稿的字幕和文案。”技能会查同义说法、画面提示与跨型号比较。只要求核查时，会列出位置和建议替换句。
- 连载时，技能对照最近各集的人物目标、障碍、选择和结果。保留已定的周主题、集号与视觉线索，改写仅仅换了人物或场景的重复情节。单要今天一集时，直接交今天的稿。
- 比较成片时，可以给满意样片、待改成片和已有母版。技能按时间点说明差异，给出具体的改稿、局部重生成或剪辑操作，并标出能保留的镜头和验收方法。只有静帧时，能确认的内容限于画面。

## 可直接复制的请求

### 新产品首次使用

```text
请使用 $social-content-studio。先阅读我提供的品牌和产品资料，整理已确认的产品基准；只对创作前必须补充的信息一次性提问。不要猜测产品参数或功能。
```

### 制作短视频内容包

```text
请使用 $social-content-studio。这次选 TikTok 和 X。用已确认的产品资料做一条 15 秒英文剧情短片，先说这两个平台能否共用同一条视频，再给分镜、所需的提示词，以及各自的英文发布文案。
```

### 答疑或操作演示

同一产品也可以直接指定观众的任务。例如，“给新用户拍一条能区分两种提示灯的 15 秒答疑，用资料里的真实信号”；或者“给新用户拍一条可以跟着操作的开机演示，手指按键和开机反馈必须看得清”。如果只需要发布文案，直接写明平台即可。

### 延续已发布系列

```text
请使用 $social-content-studio。先检查最近交付的内容和当前周主题，再制作下一集。延续既有故事线，避免重复近期钩子、场景和动作。
```

以上示例使用 Codex 的调用写法。ChatGPT 安装后先在 @ 菜单选中技能，再输入任务。把方括号中的市场、时长、语言和交付内容换成实际要求即可。

维护者可用[社媒回归用例](evals/social-content-cases.json)复测升级行为。只把每条用例的请求交给独立会话，再用随附的验收条件核对实际输出。

Windows 维护者运行格式检查时，可用 Python 的 UTF-8 模式读取技能文件。下面以已有的 Codex 安装目录为例，把两个路径换成本机的实际位置。

```powershell
$validator = Join-Path $env:USERPROFILE ".codex\skills\.system\skill-creator\scripts\quick_validate.py"
$installedSkill = Join-Path $env:USERPROFILE ".codex\skills\social-content-studio"
python -X utf8 $validator $installedSkill
```

格式检查通过后，可用上面的社媒用例测试实际输出。

## 能力范围

Skill 提供内容策略、故事、脚本、分镜、提示词、平台文案和制作交接。真正生成或渲染图片、视频，需要运行环境另有可用的媒体工具；没有相应工具时，它应交付文字提示词和制作说明，不会声称媒体已生成。

两个转换脚本只负责把 TSV 表格转为 CSV 或 XLSX，不会生成媒体或调用模型。Skill 不会自动发布内容、联系第三方，也不会在其他电脑上自动更新；新版本需要重新传送并安装。

## 常见问题

**Codex 找不到 Skill**：确认 `SKILL.md` 在 `social-content-studio` 文件夹根部，检查它是否位于当前 Codex 用户的 `.agents\skills` 目录，再开始新会话并显式输入 `$social-content-studio`。

**ChatGPT 没有 Skills 页面**：检查账号方案、工作区设置和管理员权限。ChatGPT Skills 与 Codex Skills 分开安装。

**没有生成图像或视频**：安装包不含生成器；请在目标环境启用相应工具，或直接使用 Skill 产出的提示词。

## 官方说明

- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [官方技能调用与安装目录说明](https://learn.chatgpt.com/docs/build-skills)
- [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills)
