# dsh-system-notify

DeepSeek Harness 系统通知插件：任务结束或出现审批提示时，通过 macOS 系统通知中心 + 提示音提醒用户。

## 功能

- **任务结束通知**：agent 状态从 `running` 回到 `idle` 时，发送系统通知「DSH 任务完成」
- **中途提示通知**：出现审批请求（`approval/request`）时，发送系统通知「DSH 需要操作」
- **声音提示**：默认使用 macOS 内置音效 `Glass`，可配置为其他系统音效

## 安装

```sh
dsh plugin --profile web add link:/path/to/dsh-system-notify
```

## 配置（cordis.patch.yml 中的 config）

| 键 | 默认 | 说明 |
|---|---|---|
| `notifyOnIdle` | `true` | 任务结束时通知 |
| `notifyOnApproval` | `true` | 审批请求时通知 |
| `sound` | `'Glass'` | 系统声音名（Glass/Ping/Pop/Purr/Sosumi/Submarine/Tink/Basso/Blow/Bottle/Frog/Funk/Hero/Morse） |
| `withSound` | `true` | 是否附带声音 |

## 环境要求

- macOS（依赖 `osascript` 发送系统通知）
- DeepSeek Harness（含 Web GUI）
