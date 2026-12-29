# 微信深色图标 Assets.car

黑底绿气泡，深色模式自动切换。

## 使用方法

1. 图标路径：把本仓库的 `Assets.car` 替换到微信目录
   `/var/containers/Bundle/Application/<微信UUID>/WeChat.app/Assets.car`
   （UUID 每次重装会变，进 `/var/containers/Bundle/Application/` 搜 `WeChat.app` 找）
2. 缓存路径：`/private/var/containers/Shared/SystemGroup/systemgroup.com.apple.lsd.iconscache/Library/Caches/com.apple.IconsCache`
   无法删除就重命名这个文件夹，再重启手机生效。

> ⚠️ 重启手机生效时务必选择明亮模式下操作，暗黑模式下重启会因系统第一时间图标自动着色而未正常匹配到新图标（交叉混乱）。

深色图标作者：@Cc_12578
