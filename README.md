# Loon 插件

适用于 iPhone 和 iPad。安装同名插件前，请先停用旧版。

- **在 Loon 里粘贴**　长按表格里的「复制直链」，选择「拷贝链接」，粘贴到插件页面的 URL 栏。地址应以 `https://raw.githubusercontent.com/` 开头。
- **在 Safari 里安装**　轻点「打开 Loon」，确认来源和权限后保存。`www.nsloon.com/openloon/` 是打开应用的链接，不能粘贴到插件 URL 栏。

## 插件目录

| 插件 | 用途 | Safari 轻点 | Loon 长按复制 |
| --- | --- | --- | --- |
| 掌上英雄联盟去广告（试用） | 拦截开屏和推广弹窗，可单独隐藏热搜、热榜和底栏提示 | [打开 Loon](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FLOL%2FLOL.lpx) | [复制直链](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/LOL/LOL.lpx) |
| 酷安去广告 · 轻量版（试用） | 开屏、信息流、帖子与评论，三个独立开关 | [打开 Loon](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FCoolApk%2FCoolApk.lpx) | [复制直链](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/CoolApk/CoolApk.lpx) |
| X AdBlock | 过滤 X 网页版时间线推广，仅适用于 Safari 和主屏幕网页 | [打开 Loon](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FX%2FX.lpx) | [复制直链](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/X/X.lpx) |
| Sub-Store | 管理订阅，包含定时同步任务。使用前请检查同步目标与代理策略 | [打开 Loon](https://www.nsloon.com/openloon/import?plugin=https%3A%2F%2Fraw.githubusercontent.com%2Fxiaobaiwaf%2FLoon%2Fmain%2FPlugins%2FSub-Store%2FLoon.plugin) | [复制直链](https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/Sub-Store/Loon.plugin) |

## 掌上英雄联盟

**掌盟插件直链**　手动添加时只复制框内这一行。

```text
https://raw.githubusercontent.com/xiaobaiwaf/Loon/main/Plugins/LOL/LOL.lpx
```

如果提示「插件内容不是有效的文本或加密包」，请先在 Safari 打开这行直链。正常应看到以 `#!name = 掌上英雄联盟去广告` 开头的文本，或下载到内容相同的文件。若看到空白页、GitHub 文件预览页或网络错误，Loon 就没有拿到插件正文。

[查看规则](Plugins/LOL/LOL.lpx) · [离线测试](tests/test_lol.py)

使用 Loon 3.5.1（978）或更高版本。先停用已有的掌上英雄联盟去广告插件，保留旧条目以便恢复。导入后确认已开启复写和 MitM，并信任自己的 Loon 证书。完全退出掌盟后重新打开，检查开屏和弹窗，再试一次战绩查询及普通搜索。

| 开关 | 默认 | 作用 |
| --- | --- | --- |
| 开屏广告 | 开 | 过滤带掌盟标识的腾讯开屏请求和特定广告图片 |
| 推广弹窗 | 开 | 过滤 `platstrongshell`，保留其他推荐接口 |
| 隐藏热搜和推荐词 | 关 | 隐藏热词及对局搜索建议 |
| 隐藏文章热榜 | 关 | 隐藏热榜标签和榜单内容 |
| 隐藏底栏提示 | 关 | 隐藏底栏提示，也可能隐藏非广告活动提醒 |

**作用范围**　插件只使用 Loon 内置复写，不加载外部脚本。MitM 涵盖 `mlol.qt.qq.com`、`us.l.qq.com` 和 `ossweb-img.qq.com` 三个域名。后两个是腾讯共享域名，规则仅在 User-Agent 以 `QTL/版本号` 开头或 Referer 指向掌盟域名时拦截特定路径。开关控制复写，关闭开关后插件声明的 MitM 域名仍在。若其他应用出现连接异常，可停用整个插件。

**验证范围**　已用模拟 URL 和请求头测试，尚未在真机验证。缓存素材、不带掌盟标识的共享请求或新版接口可能漏过。反馈时仅需说明应用版本、页面及不含查询参数的域名和路径，请勿上传完整请求或个人配置。

配置依据为 Loon 官方的[插件参数](https://nsloon.app/docs/Plugin/)、[复写语法](https://nsloon.app/docs/Rewrite/rewrite_v2/)和 [MitM 指南](https://nsloon.app/docs/MitM/)。接口与请求头线索来自[掌盟开屏规则](https://github.com/intsingZ/Loon/blob/main/%E5%A5%B6%E6%80%9D%E5%8E%BB%E5%B9%BF%E5%91%8A#L3069-L3074)、[掌盟推广接口记录](https://github.com/zwjtano/kelee-loon-surge-modules/blob/master/modules/LOL_Bible_remove_ads.sgmodule)和 [QTL 请求头示例](https://github.com/wuyukobe24/HMApp_ArkTS/blob/main/README.md)。在仓库根目录运行 `python3 tests/test_lol.py` 可复查匹配范围。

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
