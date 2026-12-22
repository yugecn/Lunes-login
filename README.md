## 🚀 lunes host 自动登录续期（GitHub Actions）

这是一个基于 GitHub Actions 的自动化脚本，用于定时登录自动续期[lunes host](https://betadash.lunes.host/) 应用。

⚠️ 有cf盾,太垃圾的机房节点可能过不了，建议用稍微干净点的节点  [B2proxy住宅代理](https://www.b2proxy.com/signup?code=0F5133)

━━━━━━━━━━━━━━━━━━━━━━

🔐 Secrets 配置说明

| Secret 名称         | 是否必填 | 说明                                              |
|---------------------|----------|---------------------------------------------------|
| LUNES_EMAIL     | ✅ 必填  | lunes 登录邮箱                                    |
| LUNES_PASSWORD  | ✅ 必填  | lunes 登录密码                                    | 
| NODE_LINK       | ❌ 可选  | 代理链接，如 vless:// vmess:// tuic:// hysteria2:// anttls:// socks5://|
| TG_BOT_TOKEN    | ❌ 可选  | Telegram Bot Token（用于发送通知）                     |
| TG_CHAT_ID      | ❌ 可选  | Telegram Chat ID（接收通知的用户或群组 ID）              |

━━━━━━━━━━━━━━━━━━━━━━
### 代理格式（确认在v2rayN里使用正常的节点）

`NODE_LINK` 支持以下任意一种代理协议的完整分享链接（不配置则直连）：

- **VLESS**：`vless://uuid@server:port?security=reality&sni=...&type=ws&...`
- **VMess**：`vmess://base64encoded...`
- **Trojan**：`trojan://password@server:port?sni=...&type=ws&...`
- **tuic**：`tuic://uuid:password@server:port...`
- **anytls**：`anytls://uuid@server:port...`
- **hysteria2**：`hysteria2://base64@server:port...`
- **SOCKS5**：`socks5://user:pass@server:port` 或 `socks://user:pass@server:port`

### 注意事项
- 尽量添加一个干净的节点，以免过不了cf盾


### 多账号

第二个账号添加 Secret `LUNES_EMAIL_2` 和 `LUNES_PASSWORD_2` 即可，工作流会依次登录两个账号，任一失败则整次运行标红。

## 随机排期（模仿人工登录）

Lunes 要求每 15 天内登录一次 Betadash。工作流在工作日北京时间 9:17~17:17 每小时检查一次 `schedule.json`：
每个账号各自在上次成功后 6~11 天内随机挑一个工作日的 9:00~17:59 登录，到点前会等到具体的分钟再打开。
登录成功后重新随机排期；失败则下个小时重试。手动运行时勾选 `force` 可立即登录全部账号。

## 更新记录
- 2026-12-22：登录页 Turnstile 改为交替使用 SeleniumBase 自带的 `uc_gui_click_captcha()` 与原 xdotool 坐标点击（原方法在新版 Chrome 下连续失败）；失败时把截图作为 Artifact 上传（保留 7 天），方便排查。
- 2026-12-22：新增 `gcp/`，可在谷歌云 VM 上经住宅代理运行（`LUNES_PROXY` 环境变量指定本地 HTTP 代理，pproxy 转发到 xray 配置里 tag=resi 的 SOCKS5）。每日 02:17 / 07:47 UTC 检查，距上次成功满 9 天才登录；日志 `/var/log/lunes.log`。GitHub Actions 数据中心 IP 过不了登录页 Turnstile。
