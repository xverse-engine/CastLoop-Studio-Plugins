# Changelog

## 正式 1.5.0 与 SIT 0.1.42 · 2026-12-23

- 配套 Studio 3.53.0，补充宣发创作想法、分镜起草、保留原片重做、重新报价和原片语音核对步骤。
- 正式包同步爆款复刻分析与选版、上轨音频分离、片段水印和旧版工具兼容指引。
- Codex、Claude 与 Antigravity 使用同一套创作指引。各环境地址与授权设置保持不变。

## SIT 0.1.41 · 2026-12-23

- 配套 Studio 3.53.0-preview.2。补充爆款复刻、分析报价确认、选版交付、旧版回读及失败恢复指引。
- 补充上轨分离原声、CastLoop 片段水印、旧版剪辑服务与 Worker 降级说明。正式插件维持 1.4.0。

## 正式 1.4.0 与 SIT 0.1.40 · 2026-12-22

- 正式包配套 Studio 3.52.1，SIT 配套 3.52.0-preview.10。补充 3.52.1 的分镜覆盖与时长校验、旧工具目录刷新指引。正式包同步宣发工程、历史版本、分镜改稿和报价指引。
- Codex、Claude 和 Antigravity 增加多轨剪辑、音频分离、局部审片、导出与应用确认说明。补充项目复制、场景参考、角色音色和视频 QTE 校验步骤。

## SIT 0.1.39 · 2026-12-17

- Codex、Claude 和 Antigravity 的 SIT 指引增加宣发工程、历史版本、分镜改稿与时长调整。要求服务端工具提供 `operation=project`。
- 明确已保存工程的来源、执行确认、计费和失败恢复规则。保留旧版工具的规划与渲染路径。

## 正式 1.3.0 · 2026-12-14

- 配套 Studio 3.49.0，Codex、Claude 与 Antigravity 正式包同步 SIT 0.1.38 的创作指引。新增原稿评审、剧情与交互编辑、逐句配音、工程 ZIP 导入导出和只读发布预检说明。
- 画布生成前可估算费用。按原素材连线重做单张图片，转存失败时可复用已有生成结果。
- Video Studio 支持生成和重拍分镜、选片、裁剪、合成、导出历史成片并将选定版本设为剧情视频。
- 明确宣发视频的规划与渲染步骤。作者确认后使用专用渲染工具，避免重复提交画布生成任务。SIT 同步澄清这项指引，版本仍为 0.1.38。

## SIT 0.1.38 · 2026-12-13

- 下载当前选中的分镜时，按已保存的裁剪区间导出。下载其他历史版本时，返回该版本的完整视频。
- 说明源片时长和最短裁剪区间的填写方法。裁剪失败时保留原选片和剧情视频。

## SIT 0.1.37 · 2026-12-13

- 说明如何从当前对白和分支查询已完成、尚未采用的后台合并成片，按列表返回的版本 ID 导出或设为剧情视频。
- 区分选用历史成片与应用当前合并任务。查看版本时以生成时间为准，保存分镜会更新修改时间。

## SIT 0.1.36 · 2026-12-13

- 精确编辑剧情时，用 `pinnedNodeIds` 指定需要保留的节点。
- 图片历史可按角色阶段、状态筛选。补充最后一页的判断方法。
- 补充已保存分镜的检查步骤，区分手改提示词、历史输出和当前选片，避免为了查看历史切换运行。
- 说明用画布节点的 `redoKey` 确认单张重做，保留原素材连线。区分重做、项目卡片采用和失败转存重试。

## SIT 0.1.35 · 2026-12-13

- 同步六类项目生图的尺寸、场景主图与多视图方向，以及单独生成对白框时的参考图规则。
- 区分项目图片尺寸与画布扩图参数，补充保存后核对参考连线的方法。

## SIT 0.1.34 · 2026-12-12

- 同步 Video Studio 选片规则。重拍失败后保留当前选择，转存失败按原片段和输出重试。切换历史版本后重新核对裁剪区间。
- 区分画布预估与实际扣钻，补充小数费用累计结算的说明。

## SIT 0.1.33 · 2026-12-12

- Codex、Claude 和 Antigravity 的 SIT 指引新增 `quoteCanvasMedia`。画布图片可查看输出费用及已计入的输入，音乐按每首显示。
- 说明按图片模型选择画幅、精确尺寸的优先级，以及提交后如何核对生成和保存结果。

## SIT 0.1.32 · 2026-12-12

- Codex、Claude 与 Antigravity 的 SIT 指引新增 `quoteCanvasVideo`。按本次参数和素材估算首轮费用，区分确定数值、区间和未知价格。草稿转正与额外无声补做单独计费。
- 画布引用项目卡片和副本时使用当前画板上的节点 ID，生成完成后检查落点和素材连线。
- 补充分镜重拍的单段参数、自适应时长、项目图片模型和新增角色音色字段说明。
- 明确手动合成样片的选项、整套生成的视频数量上限，以及转存失败时如何保留当前选择。

## SIT 0.1.31 · 2026-12-12

- 同步 Codex、Claude 与 Antigravity 的测试环境指引。新增原稿评审与场景解析、整篇创作、逐句配音、交互、小游戏草稿、投稿前检查和宣传片导出。
- 区分上传文件与项目卡片、画布与分镜草稿转正。补充按节点重做、自动修图、视频工作流与版本管理，明确扣费、失败转存与确认后写回的处理方式。

## SIT 0.1.30 · 2026-12-12

- 补充项目音乐库生成、项目素材检索、角色参考音频、标题与主角精确编辑，以及 Video Studio 运行和成片历史。使用前核对当前连接的工具字段。

## SIT 0.1.29 · 2026-12-12

- 同步 Codex、Claude 和 Antigravity 的 SIT 指引。补充 Video Studio 片段排序、删除与合成结果应用，工程 ZIP 导入导出、明确确认后的版本化草稿替换，以及按行读取已保存的原文。

## SIT 0.1.28 · 2026-12-11

- 补充 Codex、Claude 和 Antigravity 的 Video Studio 指引，覆盖保存片段、生成和重放、选片和裁剪、转存重试、合成并设为剧情视频。后端部署后通过实时 `video_studio` 工具核验。

## 正式 1.2.0 · 2026-12-09

- 配套 Studio 3.47.0，将 Codex、Claude 和 Antigravity 正式包同步至与 SIT 0.1.27 一致的创作指引：
  - 新增宣发视频规划指引（`planPromoVideo`），覆盖模板起稿、参考片替换主角分镜和高光混剪剪辑单编排。
  - 统一角色造型写入规则，新增造型统一使用角色状态（`stateOperations`），兼容已有阶段与新式 `appearanceMode: "states"` 角色。

## SIT 0.1.27 · 2026-12-09

- Codex、Claude 和 Antigravity 的 SIT 创作指引统一使用角色状态新增造型。说明新版服务端可省略新式角色的 `names`，已有阶段继续兼容。

## SIT 0.1.26 · 2026-12-08

- 新增宣发视频规划和验收指引。连接已部署配套能力的 SIT 后，按实时工具列表使用 `planPromoVideo`。

## 正式 1.1.1 / SIT 0.1.25 · 2026-11-30

- 同步发布 Antigravity 原生插件包（正式与 SIT），并将插件内 `mcp_config.json` 的 MCP server key 缩短为 `mcp`，修复 Antigravity 拼接工具全名超过 64 字符导致部分生图与上传工具被丢弃的问题。

## 正式 1.1.0 · 2026-11-26

- Codex 和 Claude 正式包加入 H5 小游戏创作，支持屏幕与触控适配、封面校验、个人与项目素材库复用，以及确认胜负去向后写入故事节点。
- 同步故事素材本地文件直传指引。

## SIT 0.1.24

小游戏缺少结果去向时，先询问作者，收到回答后复用已保存的资产继续应用。聊天分别说明入库和节点应用结果。

## 1.0.4 / SIT 0.1.23

首次接入优先复用插件自带连接并打开授权。Claude 指引支持授权后继续原任务。维护者手动配置请参阅接入指南。


## SIT 0.1.22 — 2026-11-24

- 小游戏创作先读取上下文、附件和 UI，再确认玩法。通用脚本精简为 validate-runtime 和 assemble-runtime，与 Caster 共用运行包格式。

## 统一多客户端版本：正式 1.0.2／SIT 0.1.18 — 2026-11-13

- Codex 与 Claude 同环境共用插件版本，Claude 不再维护独立的 0.1.x 版本序列。
- 自动从对应环境 Codex 清单生成 Claude 版本、README 和 ZIP 文件名；保留桌面 Add plugins 安装引导与原 OAuth 配置。

## Claude 插件 0.1.1 — 2026-11-13

- 补齐桌面 Code 的 + → Add plugins／Plugins → Browse plugins 安装入口，与 CLI 的 /plugin、/mcp 流程分开说明。
- 同步两环境的 Skill、README 和连接指南，连接器保留为插件不可用时的备用方式。

## Claude 插件 0.1.0（待客户端验收）— 2026-11-13

- 同仓库增加 Claude 市场，正式／SIT 各一包，覆盖 Claude 聊天、Cowork 和 Claude Code。
- Claude 使用独立目录、固定环境 MCP URL 与 OAuth 自动注册，不继承 Codex 的 Client ID 或本地回调；Codex 已发布配置保持原状，ChatGPT 继续走连接器。
- 从对应环境创作 Skill 派生规则，补齐首次连接检查、不主动选故事、首次只读与收费任务约束。
- 提供可复现 ZIP 导出、生成内容校验与环境隔离测试；清单校验通过不代表 OAuth 登录、账号同步或实际工具调用已通过。

## 正式 1.0.2 / SIT 0.1.18 — 2026-11-12

- 配套 Studio 3.34.0，在国内 PRD Pod 更新并通过运行验证后发布插件指引。
- 正式包同步独立文本、图片、语音、音乐和视频结果自动保存到故事画布的使用说明。
- 两包明确 applied、canvasNodeIds 和 canRetryApplication 的完成判定，修正独立任务 retry_application 的旧说明，保存失败可复用成功产物补存。
- 正式 MCP 对应海外服务由维护者手动更新；插件按连接后的实时工具定义识别能力，部署与客户端刷新分别核验。

## 待发布 · 正式 1.0.1 / SIT 0.1.17 — 2026-11-12

- 同步地点、道具和世界观的 updates 精确修改说明，保留 fields 生成入口。
- 增加历史图片查询／采用、音色查询及 200 字符标题的使用指引。
- 明确精确剧情编辑的 requestId 范围，补充双端对齐验收清单。
- 新增能力依赖配套 Server；插件版本与环境部署分别核对。

## CastLoop Studio 1.0.0 — 2026-11-11

- 增加独立正式环境插件，连接 studio.castloop.ai/mcp 和 HK Logto 的正式公共客户端；保留 SIT 插件及其认证配置。
- 市场展示名改为 CastLoop Studio，保留市场身份以兼容已安装用户。
- 共用创作指引与图标，增加同步校验脚本；通过 Git 市场分发，无需 GitHub Release。

## Unreleased

- 补充 3.31.0-preview.6 收尾验收：画布缺图标志、故事内替换／故事外新建导入，以及素材应用重放。插件包保持 0.1.16；排队取消和失败付费重试无自然样本时明确记未观察，不制造收费测试。

- Add conditional applyStoryAsset requestId guidance and acceptance checks for replay, changed targets and preserving later manual image choices. Requires a later Server deployment; preview.5 does not expose this parameter.

## 0.1.16 — 2026-11-10

- Add import integrity, narrator voice preservation, explicit missing-image choices and result summary guidance; include Editor round-trip checks. Requires the corresponding server update.

- Document stable requestId receipts for synchronous mutations and standalone media cancellation/explicit paid retry.
- Add next-release acceptance cases and production configuration checklist.
- Paired with Editor/Server 3.31.0-preview.5; retains the existing marketplace identity, MCP address and OAuth configuration.


## 0.1.13 — 2026-11-09

- 增加新建/复制作品、外部图片/音频/视频上传及应用的条件式工具指引。
- 增加任务读取、排队取消、仅重试保存和明确授权重新付费生成的边界说明。
- 增加第一批综合验收，保留 AI 子图用例；后端部署后工具为 28 个，只读 7 个。未改市场身份或认证配置。

## 0.1.12 — 2026-11-09（待新后端部署验收）

- 补充 composeStoryFlow.generateSubgraphs 的单子图生成、结果保存、原请求复用及失败处理指引，实时 schema 缺失时不调用。
- 增加最多两次付费剧情生成的增量验收，包括无对白/带对白、原请求重放、参数冲突和 Studio 人工显示。
- 保持插件身份、市场和认证配置不变；工具仍来自后端，不在插件里复制。3.31.0-preview.1 尚不包含本次生成执行链路。

## 0.1.9 — 2026-11-06

- 补充道具批量生图、单张封面生图、任务查询、结果保存与重复请求处理指引。
- 更新插件展示说明，明确生图可能收费，能力以服务端实际 schema 为准。
- 通用验收文档切换到 3.30.3-preview.1 增量验收，最多生成 4 张图片；历史报告与测试数据不随插件分发。
- 保持插件身份、市场配置和 OAuth 连接配置不变；SIT 新增能力待本轮验收。

## 历史更新

### 0.1.7（待配套后端部署验收）

- 补充角色精确新建且 ttsLanguage=other 时不调用模型的适用条件；以实时工具说明为准。
- 增加 composeStoryFlow.modifyNodes 使用指引，仅覆盖已有节点的五项资料，不宣称完整剧情写入。
- 补充验收续跑指引与可选节点修改测试；不重复发布用户验收报告或故事数据。

### 0.1.6

- 将唯一 Skill 从 Studio Characters 更名为「Studio 创作」（studio-creation），覆盖故事读取、角色、资产、世界观和大纲操作。
- 同步插件简介；不改变 MCP 工具、登录配置和执行流程。

### 0.1.5 源码准备（待配套后端部署验收）

- 角色统一入口补充新建、资料/音色描述生成、自动/精确音色、TTS 设置和阶段/状态批量修改指引；加入地点、道具和世界观文本工具使用规则。
- 保留同一个 Skill、插件 ID 和 OAuth 配置；使用前检查实际 schema，旧后端不发送新增参数。
- 同步版本和展示说明。源码完成不代表市场发布或 SIT 实际调用已验收。

- 补充故事资料、世界观、大纲、资产资料与剧情读取指引，以及明确大纲修改的顺序定位规则。
- 复用现有 Skill，不按工具数量增加 Skill；以后端实际 tools/list 为准。
- 对应后端本地测试完成后再统一部署验收；先部署后端，再发布本批插件。

## 0.1.4 — 2026-11-05

- 增加 `listStories` 的列表、名称搜索、分页和重名确认指引，仍按远程工具实际暴露情况使用。
- 兼容只有角色读改工具的旧后端：没有 `listStories` 时仍请求明确故事 ID，不绕过 MCP 调用 HTTP。
- 后端实现已进入本地验证阶段，部署后的列表与搜索仍需 SIT 验收；不将 0.1.3 的读改验收视为新功能已上线。

## 0.1.3 — 2026-11-05

- 将已验收的 SIT 插件迁入独立分发仓库，保留插件和市场 ID、版本、OAuth Client ID、回调及远程 MCP 地址。
- 使用 `.codex-plugin/plugin.json` 与 `.mcp.json`，避免混用清单导致只加载 Skills 而不发现 MCP。
- 包含角色读取与已有角色基础资料修改的使用指导，以及 CastLoop 图标。
- 已确认客户端发现两个工具；用户反馈 SIT 登录授权、角色读取、修改、读回及 Studio 保存核对通过。
- 正式环境插件暂未提供。Token 过期、拒绝授权等异常路径不据此视为已完整验收。
