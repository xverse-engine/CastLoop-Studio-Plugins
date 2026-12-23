# CastLoop Studio SIT

在宣发任务中，直接提供剧情可用于起草分镜。重做已保存的视频时先核对原始创意、角色顺序和对白语言，保留原片，审阅新版分镜后再确认费用。更新插件后重新连接，若工具列表未显示新操作，请刷新工具目录。

可从已保存的宣发工程选择视频，进行多轨剪辑、分离音频和局部审片。导出与应用分别确认，首次应用保留原视频。以连接后公布的工具和操作为准。

本目录提供 Codex 插件。Claude 聊天、Cowork 与 Claude Code 使用独立的 [Claude SIT 包](../../claude/castloop-studio-sit/README.md)；ChatGPT 通过连接器接入。安装与授权见[客户端指南](../../docs/agent-clients.md)。Codex 与 Claude 使用各自客户端的 OAuth 自动注册，不共享固定 Client ID。

Codex 插件版本 **0.1.42**，连接测试环境。配套 Studio 3.53.0。本机私有参考片上传默认关闭，请勿向共享素材库上传私人视频。可用项目视频复刻参考片节奏，比较多个开头，单独确认分析费用和合成版本。支持分离上轨原声和设置片段水印。带水印的草稿需要新版剪辑器，后台审片和导出还需新版剪辑 Worker。

宣发工程支持查历史、从旧版改分镜、调时长和查报价。没有确认执行和费用时只保留提议。下载当前分镜时保留裁剪，下载同一分镜的其他历史版本时返回完整视频。可在 Video Studio 中查询尚未采用的后台合并成片。按同一对白和分支查询，使用返回的版本 ID 导出。作者明确指定后再设为剧情视频。画布重做需用节点详情返回的 `redoKey`，采用到项目卡片需单独操作。

场景主图默认 9:16，多视图默认 16:9。单独重做对白框时沿用已保存的参考图，未设置过才用封面。`referenceImageUrls: []` 明确清空。先确认配套后端已部署，再按当前授权下的实时工具执行。

角色新增造型使用状态。H5 小游戏创作和项目素材上传继续沿用现有流程。上传本地素材时优先使用后端直传，已有公网链接可直接导入。独立生成结果可自动保存到故事画布并补存成功产物。精确地点／道具／世界观文字、历史图片采用、音色查询及项目 JSON／ZIP 传输以实时工具为准。

## 能力

| 工具 | 用途 |
| --- | --- |
| `exportStory` / `prepareStoryImport` / `importStory` | 私有链接传输 JSON 或含 `flow.json` 和嵌入图片的 ZIP，默认导入新草稿。替换未发布草稿时需确认目标、核对版本并提供稳定请求 ID。默认传输上限 20 MiB。 |
| `createStory` / `copyStory` | 新建空白草稿、复制自己拥有的作品；不确定响应先查询，勿盲重试 |
| `prepareStoryAssetUpload` / `uploadStoryAsset` / `applyStoryAsset` | 直传本地文件或导入公网 URL。配套后端支持 GIF、UTF-8 TXT、PDF 等格式，TXT 保存为可用的画布文本。视频上限 200 MiB，TXT 上限 20 MiB，Base64 上限 512 KiB。 |
| `readGenerationTasks` / `manageGenerationTask` | 查询 MCP 任务；图片及独立生成任务按实际状态取消排队、补存成功结果，或在明确授权后重新付费生成 |
| `listStories` | 列出可操作的故事，或按名称片段搜索；支持分页，同名作品分别返回。需后端部署该工具 |
| `readStoryCharacters` | 读取已保存故事的角色，支持分页及指定角色 |
| `composeCharacter` | 统一新建/修改角色：资料生成、音色/TTS 设置与角色状态造型管理（新增造型统一使用 `stateOperations`）；需实时 schema 支持 |
| `add/removeCharacterState`（及历史阶段维护） | 角色状态独立增删入口，不生图；不再新增阶段 |
| `readStorySections` / `readStoryGraph` / `readStoryNodes` | 读取故事、资产和剧情 |
| `readDocument` | 按行读取显式选定故事的已保存原稿或关联全文评审文本，支持续读和源版本校验。用 `readStorySections(section=structureReview)` 查看已保存的标题标记和批注正文。需实时工具支持。 |
| `readManuscriptReview` / `editManuscriptReview` | 读取与批注原稿或关联全文，核对原文后修改、处理修订和标记 |
| `previewManuscriptStructure` / `readManuscriptStructure` / `applyManuscriptStructure` | 经授权解析原稿、分页检查场景与出口，确认后选择写入 |
| `readSourceDigest` / `buildSourceDigest` / `refreshSourceDigestForDocument` | 免费提取或经授权生成模型摘要，核对来源版本与调用上限 |
| `checkChapterAgainstSource` / `checkSourceConsistency` / `qualityCheck` / `validateStory` | 比对原文证据、检查剧情质量和结构 |
| `readAuthoringTask` / `storyIntake` / `storyIntakePatchCharacterRoster` | 读取创作版本、登记设定、调整角色名单、轮询创作任务 |
| `rewriteStoryFlow` / `expand_outline` / `generate_linear_story` / `grow_world` / `growWorldFromStoryIntake` | 提出大纲、扩写章节或生成整篇。先确认费用和已有内容的替换范围 |
| `generateDialogueSpeech` | 逐句配音，绑定正文、条件分支和具体台词 |
| `readStoryInteractions` / `editStoryInteractions` | 检查和调整交互步骤、锚点、条件、出口、参数及 HUD |
| `listMiniGames` / `draftMiniGame` / `saveMiniGameDraft` / `applyMiniGame` | 按指定草稿生成可预览版本，核对资源及成功失败出口后应用 |
| `readProjectAssets` / `manageProjectAssets` | 检索项目素材，管理文件夹与文件名、移动素材、核对引用后移除上传文件 |
| `readProjectAssetCard` / `editProjectAssetCard` | 查看角色、场景和道具影响，确认改名、复制或删除 |
| `readAssetCanvas` / `editAssetCanvas` / `processCanvasImage` | 读取节点和生成参数、操作连线和排版、删除节点、裁剪、抠图与扩图 |
| `set_ui_customization` | 主题、字体、复位与完整九宫格对话框 |
| `precheckRelease` | 创建者只读发布预检，工作区检查主线 |
| `generate_project_music` | 经用户明确授权，生成并登记项目音乐库。查询 `readGenerationTasks` 确认逐首入库结果 |
| `patchStoryOutline` | 修改大纲，不直接修改剧情节点 |
| `composeStoryFlow` | 精确节点/选项/对话编辑；新后端支持单个 AI 剧情子图生成并保存，可能收费，需实时 schema 暴露 generateSubgraphs |
| `composeLocation` / `composeItem` / `composeWorldSetting` | 创建/修改资产文字资料与世界观，不生图 |
| `generate_item_images` | 对已保存道具批量补缺图或重新生成，可能收费 |
| `generate_cover_poster` | 生成单张故事封面，可指定参考图，可能收费 |
| `generate_location_images` | 批量地点主图/多视图，自动补缺失主图并引用；可能收费 |
| `generate_dialogue_frame` | 单张对话框及完整九宫格结果；可能收费 |
| `generate_character_images` | 按阶段/状态选择立绘、头像、多视图；头像裁剪免费，立绘及多视图可能收费 |
| `genAllImages` | 五类图片统一批次，角色仅默认阶段/状态，封面和对话框各一张；可能收费 |
| `readImageTasks` | 查询已提交图片任务与结果写回状态 |
| `quoteCanvasMedia` | `kind=image` 查询图片估价，`kind=music` 查询每首音乐的估价。传入生成时相同的模型、设置与图片引用。输出估价不含输入费用，未知金额保持待估 |
| `quoteCanvasVideo` | 使用与生成相同的参数和引用只读估价。区间同时显示上下限，空值代表价格未知。草稿转正与额外无声补做单独计算 |
| `generateMedia` / `readMediaTasks` | 独立文本、图片、语音、纯音乐和视频。支持素材连线、画布节点原地重做、保留原音轨和经授权的无声补做。转存失败只重试转存 |
| `video_studio` | 操作已保存的对白或条件分支片段，支持提示词、整套工作流、历史选片、片段调整、排队取消、转存重试、合成、设为剧情视频与导出。需要配套后端与作品编辑权限，生成前确认费用 |
| `renderPromoVideo` | 按确认的方案执行。支持原有宣传片制作、品牌片尾、转录和分渠道导出，以及已保存工程的渲染、生成、查单与单项恢复 |
| `planPromoVideo` | 规划宣发、编排剪辑单、查询已保存的宣发工程和历史版本、派生或继续改稿、取得报价 |

当两个工具的实时参数中包含 `operation=project` 时，使用作者指定的可编辑作品及本人的已保存工程。先读版本和修订，改稿或调整剪点只保存提议。25 秒为 `targetDurationMs=25000`，已含一次片尾。整片重做需先取得报价并由作者确认。旧服务端缺少此操作时，保留已有宣发规划和渲染用法。无法访问网页未保存的草稿。

故事读改仍使用明确的 storyId 和作品编辑权限；可先通过 listStories 将名称解析为 ID，重名时由用户确认。旧后端未提供列表时仍手动指定 ID，未开放新参数时保留基础修改范围。上述新增能力需后端部署，不能仅凭插件版本判断可用。默认 Narrator 受保护；读取线上已保存的可编辑草稿，不包含浏览器未保存内容。生图须明确请求，提交任务不代表结果已保存；轮询后独立读回核对。独立语音合成需新后端 generateMedia；不提供发布能力。

## 连接配置

- MCP：`https://castloop-sit.xverse.cn/mcp`
- OAuth：由客户端通过授权服务器 discovery 中的注册端点执行 DCR。
- Client ID 与本地回调由客户端管理，插件不固定 ID、回调地址或端口。
- 申请权限：`openid`、`studio:read`、`studio:write`、`offline_access`
- 采用公共客户端的授权码与 PKCE 流程，不携带 Client Secret 或用户凭据。

本插件使用 `.codex-plugin/plugin.json` 引用 `.mcp.json` 和 Skills。工具列表来自远程 MCP 服务，不在插件内复制。不要将插件包地址作为 MCP 服务地址。

## 安装与登录

按[仓库安装说明](../../README.md)添加 Git 市场并安装。在客户端的 MCP 管理入口完成登录授权；已有手动配置的同环境连接可由用户禁用，避免重复。

当前包没有托管 App 绑定，不保证出现 Figma 式「已连接账号」区域。插件安装成功不代表 OAuth 成功；新会话应发现实际可调用的 `readStoryCharacters`、`composeCharacter`。新登录应使用注册端点返回的 Client ID，而不是旧固定 ID 或 chatgpt.com 元数据 URL；出现后者时检查是否仍加载旧配置及当前环境 discovery。

已有授权可能继续使用旧客户端；更新插件不保证立即重新注册。需要验收 DCR 时，用客户端提供的断开／重新认证操作再登录，随后开启新会话读取明确指定的测试故事。不要手改用户凭据或插件缓存。旧预注册应用仍作为服务端 DCR 权限模板使用，不能删除。

配置回归、注册检查与真实客户端登录分开记录，见 [Codex DCR 迁移说明](../../docs/codex-dcr.md)。

## 验收记录

2026-11-05：客户端已发现两个工具；用户反馈 SIT 登录授权、角色读取、修改、读回及 Studio 保存核对测试通过。该结论不替代拒绝授权、无权作品、Token 过期与刷新等异常路径的单独验收。

只读示例：

> 读取故事 <storyId> 的角色，先不要修改。

修改时明确角色和需要调整的字段。成功后读回核对，再打开 Studio 检查保存结果。请求结果不确定时先读取，不盲目重复写入。

## 更新

更新插件配置、Skills 或资源时提升插件版本，并通过客户端支持的更新流程重新加载。Go MCP 服务独立部署；未实现的工具不能仅通过更新 Skill 声明为可用。
