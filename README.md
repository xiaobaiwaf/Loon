# Loon 插件

适用于 iPhone 和 iPad。在 Safari 中点击「导入」打开 Loon，确认来源和权限后再保存。也可以长按「订阅地址」复制链接，在 Loon 的插件页面添加。已安装同名插件时，先停用旧版，避免两套规则同时处理同一请求。

## 插件目录

| 插件 | 用途 | 安装 | 文件 |
| --- | --- | --- | --- |
| 酷安去广告 · 轻量版（试用） | 开屏、信息流、帖子与评论，三个独立开关 | [导入](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FCoolApk%2FCoolApk.lpx) | [订阅地址](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/CoolApk/CoolApk.lpx) |
| X AdBlock | 过滤 X 网页版时间线推广，仅适用于 Safari 和主屏幕网页 | [导入](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FX%2FX.lpx) | [订阅地址](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/X/X.lpx) |
| Sub-Store | 管理订阅，包含定时同步任务。使用前请检查同步目标与代理策略 | [导入](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FSub-Store%2FLoon.plugin) | [订阅地址](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/Sub-Store/Loon.plugin) |

## 酷安轻量版

[查看规则](Plugins/CoolApk/CoolApk.lpx) · [离线测试](tests/test_coolapk.py)

本仓库独立编写的单文件插件，使用 Loon 3.5.1（978）起支持的复写语法。插件只为 `api.coolapk.com` 声明 MitM，不加载脚本，不修改代理策略。HTTPS 过滤需要设备已启用复写和 MitM，并信任自己的 Loon 证书。

1. 在 Loon 中停用其他酷安去广告插件，保留原条目以便切换。
2. 导入轻量版，确认三个开关开启。彻底退出酷安后重新打开，刷新首页，再打开一篇有评论的帖子。
3. 如果某一页显示异常，先关掉对应开关。需要恢复时，停用轻量版再启用原版。

| 开关 | 处理范围 | 保留内容 |
| --- | --- | --- |
| 开屏广告 | 启动配置中的广告项，包括编号 945 | 其余配置、标签与原始顺序 |
| 首页和列表 | 首页及分页数据中带广告或赞助标记的卡片 | 普通帖子、标题含推广词的讨论、分页信息 |
| 帖子和评论 | 详情页赞助位、热门回复、置顶回复及评论列表中的广告卡 | 正文、商品链接、没有 ID 的普通评论 |

**验证范围**　用模拟 JSON 对规则和 URL 匹配做了离线测试，尚未用真实设备验证。已缓存的素材、独立广告 SDK 和新接口可能仍会显示广告。排查时只需提供 App 版本、广告所在页面以及去掉问号和查询参数后的接口路径。请勿公开完整请求、Cookie、设备标识或个人配置。

接口和字段参考了 [fmz200 的公开规则](https://github.com/fmz200/wool_scripts/blob/main/Scripts/coolapk.js) 和 [酷安首页接口资料](https://github.com/Coolapk-UWP/Coolapk-API-Collect/tree/main/Coolapk-API)。本插件使用独立编写的 jq 过滤表达式。开发者可在安装 Python 3 和 jq 的环境中运行 `python3 tests/test_coolapk.py` 复查。

## 第三方插件来源和版本

以下两个插件文件原样保存。它们引用的远程脚本仍由上游提供，脚本内容可能随上游更新。各目录的许可证只适用于对应项目。

| 文件 | 作者与上游版本 | 许可 |
| --- | --- | --- |
| [X.lpx](Plugins/X/X.lpx) | [devchristian1337 · b887f0d](https://github.com/devchristian1337/loon-plugins/blob/b887f0db834cd91412dfbc69f7e09ff1f1a0bc1c/Plugins/X.lpx) | [MIT](Plugins/X/LICENSE) |
| [Loon.plugin](Plugins/Sub-Store/Loon.plugin) | [Sub-Store · db2bea4](https://github.com/sub-store-org/Sub-Store/blob/db2bea4c84e7b14a73b8af9ab91f8500e4ac2d0b/config/Loon.plugin) | [AGPL v3](Plugins/Sub-Store/LICENSE) |

## 其他插件来源

[可莉的插件中心](https://hub.kelee.one/) 提供酷安、小红书、哔哩哔哩、知乎等应用的去广告插件，以及 HTTPDNS 和广告平台拦截器。按插件名在原站查找即可。[作者说明](https://github.com/luestr/ProxyResource#readme)中标明仅配置模板开源，本仓库不镜像该站插件。

[Loon 插件文档](https://nsloon.app/docs/Plugin/) · [复写语法](https://nsloon.app/docs/Rewrite/rewrite_v2/) · [导入链接格式](https://nsloon.app/docs/Scheme/)
