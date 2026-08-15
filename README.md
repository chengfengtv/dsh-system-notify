# dsh-system-notify

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform: DSH](https://img.shields.io/badge/Platform-DeepSeek%20Harness-7C3AED?style=flat&logo=deepseek&logoColor=white)](https://github.com/deepseek-ai/deepseek-harness)
[![OS: macOS](https://img.shields.io/badge/OS-macOS-000000?style=flat&logo=apple&logoColor=white)]()
[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](./package.json)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)]()

DeepSeek Harness 系统通知插件：任务结束或出现审批提示时，通过 macOS 系统通知中心 + 提示音提醒用户。

## 功能

- **任务结束通知**：agent 状态从 `running` 回到 `idle` 时，发送系统通知「DSH 任务完成」
- **中途提示通知**：出现审批请求（`approval/request`）时，发送系统通知「DSH 需要操作」
- **声音提示**：默认使用 macOS 内置音效 `Glass`，可配置为其他系统音效
- **网页设置开关**：在“设置 → 通用设置”中控制弹窗通知和声音通知
- **原生滑块样式**：开关采用与 Harness 设置页一致的胶囊滑块交互

## 安装

```sh
dsh plugin --profile web add link:/path/to/dsh-system-notify
```

### 启用网页设置

当前 Harness 版本只向浏览器开放内置设置命名空间，因此插件附带一个独立兼容补丁。进入本插件目录后执行：

```sh
./scripts/apply-harness-patch.sh /path/to/deepseek-harness
```

然后重新构建并重启 Harness。补丁只把 `dsh-system-notify` 加入产品设置命名空间白名单，不修改其他安全策略。Harness 升级后如果相关源码变化，请重新检查并应用补丁。

## 配置（cordis.patch.yml 中的 config）

| 键 | 默认 | 说明 |
|---|---|---|
| `notifyOnIdle` | `true` | 任务结束时通知 |
| `notifyOnApproval` | `true` | 审批请求时通知 |
| `sound` | `'Glass'` | 系统声音名（Glass/Ping/Pop/Purr/Sosumi/Submarine/Tink/Basso/Blow/Bottle/Frog/Funk/Hero/Morse） |
| `withSound` | `true` | 是否附带声音 |
| `notificationEnabled` | `true` | 网页中的“弹窗通知”总开关 |

## 环境要求

- macOS（依赖 `osascript` 发送系统通知）
- DeepSeek Harness（含 Web GUI）
