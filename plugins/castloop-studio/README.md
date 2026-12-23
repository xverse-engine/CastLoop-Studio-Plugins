# CastLoop Studio

在宣发任务中，直接提供剧情可用于起草分镜。重做已保存的视频时先核对原始创意、角色顺序和对白语言，保留原片，审阅新版分镜后再确认费用。更新插件后重新连接，若工具列表未显示新操作，请刷新工具目录。

可从已保存的宣发工程选择视频，进行多轨剪辑、分离音频和局部审片。导出与应用分别确认，首次应用保留原视频。以连接后公布的工具和操作为准。

正式插件 **1.5.0** 配套 Studio **3.53.0**。Codex 使用预注册公开客户端，Claude／Claude Code 使用同仓库的 Claude 插件，ChatGPT 使用账号可见的 Studio 插件或既有连接器。正式 Logto 已开放 DCR，普通用户无需创建 OAuth 应用。已有只读授权的用户需要重新授权才能写入。必要时移除旧连接后重新添加。

本目录提供 Codex 插件。Claude 聊天、Cowork 与 Claude Code 使用独立的 [Claude 正式包](../../claude/castloop-studio/README.md)；ChatGPT 通过连接器接入。安装与授权见[客户端指南](../../docs/agent-clients.md)。下方 Client ID 仅用于现有 Codex 接入。

## 创作功能

- 读取已保存的原稿，评审故事、编辑剧情和交互、逐句配音，管理角色、地点、道具和音乐。可以导入导出项目 JSON 和 ZIP，发布前可执行只读预检。
- 在画布上生成图片、文本、语音、音乐和视频，提交前按可用工具估算费用。重做时保留素材连线，转存失败时可尝试补存已有结果。
- 在 Video Studio 生成、重拍和裁剪分镜，选择片段合成成片。可以导出历史成片，也可以将选定版本设为剧情视频。
- 用 `planPromoVideo` 编排分镜或高光混剪，确认设置与费用后通过 `renderPromoVideo` 导出宣发视频。成片独立交付，保留原剧情和画布。
- 在对话中设计和试玩 H5 小游戏，保存到个人或项目素材库，再应用到指定对白、视频时间点或节点出口。

具体操作取决于当前连接提供的工具和账号权限。部分生成会扣钻。发布预检只列出待处理的问题，发布作品仍需在 Studio 中完成。

## 安装

按[仓库安装说明](../../README.md)添加 Git 市场，选择 **CastLoop Studio**，登录并授权。SIT 是独立测试插件，不连接正式作品。

可以先说「介绍你能怎样帮我创作」，之后再指定故事名称或 ID；也可以从 Studio 故事内的「工具 → 在 Codex 中继续」打开。先保存浏览器里的修改，读取并确认目标后再编辑；作品同名时应确认具体 ID。

## 连接配置

- MCP：`https://studio.castloop.ai/mcp`
- Logto issuer：`https://auth.castloop.ai/oidc`
- 公开 OAuth Client ID：`zl6mpa97xs5zdjt3by7pr`
- 本地回调：`http://127.0.0.1/callback`
- 权限：`openid`、`studio:read`、`studio:write`、`offline_access`

采用与 SIT 已验收插件相同的公共 Native 客户端、授权码及 PKCE 配置，不携带 Client Secret。账号授权和作品权限均在服务端校验。插件不包含服务器代码、用户故事或密钥。

## 验证连接

在新对话中先检查实际可用工具，再读取一个正式测试故事；明确授权修改一个字段后读回，并在 Studio 核对。登录首次成功后，在访问令牌到期后再次调用，核对 Logto 的 Refresh Token 交换成功。工具列表可见不等于实际读写成功；超时先查询结果，不盲目重复生成。

正式服务独立部署。服务端需要 `MCP_ENABLED=true`、`MCP_PUBLIC_URL=https://studio.castloop.ai/mcp`，并将 `/mcp` 及 `/.well-known/oauth-protected-resource/mcp` 转发到 Go 服务。保留原 Studio 的 `LOGTO_API_RESOURCE`；MCP 使用自己的资源标识。HK Logto 的固定客户端兼容变量为 `MCP_OFFLINE_ACCESS_CONSENT_CLIENT_IDS=zl6mpa97xs5zdjt3by7pr`，并在该应用授予正式 MCP 资源的读写权限。
