# Telegram Web 防钓鱼扩展

仅适用于电脑端 Chrome 和 Edge。非官方项目。

**[下载网页版 ZIP](https://github.com/vietchinhchan12-cmyk/Telegram-Web-Guard/raw/refs/heads/main/Telegram-Web-Guard.zip)**

解压后只有一份中文安装说明和一个 `extension` 文件夹。无需运行脚本。

## 安装

1. **新建专用浏览器资料**，关闭同步。不要安装在日常浏览资料里，其他普通网站也会被拦截。
2. 在专用资料的地址栏输入 `chrome://extensions/` 或 `edge://extensions/`。
3. 开启开发者模式，点击「加载已解压的扩展程序」，选择解压后的 `extension` 文件夹。安装后保留文件夹。

## 登录前验证

| 输入地址 | 预期结果 |
| --- | --- |
| https://example.com/ | 明确显示被扩展阻止，断网不算通过 |
| https://web.telegram.org/ | 可打开官方登录页，证书无警告 |

如果任一检查不通过，请先不要登录。不要转发登录码或扫描他人发送的登录二维码。

## 防护范围

静态规则仅过滤此浏览器资料中交给扩展处理的 HTTP(S) 页面和嵌入页。外部链接及部分小程序会受限。扩展无后台程序、内容脚本或聊天记录读取功能，无法防止木马、会话泄露或其他设备登录。请另行开启 Telegram 两步验证。

卸载前先退出网页版，再到扩展管理页移除扩展。
