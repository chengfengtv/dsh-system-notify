/**
 * dsh-system-notify — DeepSeek Harness 系统通知插件
 *
 * 在任务结束（agent 状态回到 idle）或出现需要用户操作的中途提示
 * （审批请求）时，通过 macOS 系统通知中心 + 提示音提醒用户。
 *
 * 通知实现：调用 `osascript` 发送 `display notification`，
 * 并使用系统内置提示音（可配置声音名）。
 */

export const name = 'dsh-system-notify'

// 等待 shell 服务就绪（用于执行 osascript 命令）
export const inject = ['shell']

/** macOS 系统内置音效（/System/Library/Sounds/*.aiff） */
const VALID_SOUNDS = new Set([
  'Glass', 'Ping', 'Pop', 'Purr', 'Sosumi', 'Submarine',
  'Tink', 'Basso', 'Blow', 'Bottle', 'Frog', 'Funk', 'Hero', 'Morse',
])

/** 转义 shell 单引号内的字符串，防止 osascript 命令注入 */
function shellQuote(text) {
  return String(text)
    .replace(/\\/g, '\\\\')
    .replace(/'/g, "'\\''")
}

/** 校验并归一化声音名；非法值回退为 Glass */
function normalizeSound(sound) {
  return VALID_SOUNDS.has(sound) ? sound : 'Glass'
}

/**
 * 发送一条 macOS 系统通知（fire-and-forget，失败不影响主流程）。
 */
function notify(shell, title, message, sound, withSound) {
  const safeSound = normalizeSound(sound)
  const soundPart = withSound && safeSound ? ` sound name "${safeSound}"` : ''
  const command = `osascript -e 'display notification "${shellQuote(message)}" with title "${shellQuote(title)}"${soundPart}'`
  try {
    const spec = shell.resolve({ command, timeoutMs: 5000 })
    // 后台异步执行，不阻塞事件链
    void shell.run(spec)
  } catch (error) {
    // 通知失败不应影响主流程：静默吞掉
  }
}

/** 记录每个 agent 最近观察到的状态，用于去重（running→idle 才算一次"结束"） */
const lastStatus = new WeakMap()

/**
 * 插件入口。DSH loader 调用 apply(ctx, config)。
 */
export function apply(ctx, config = {}) {
  const shell = ctx.shell
  const notifyOnIdle = config.notifyOnIdle !== false
  const notifyOnApproval = config.notifyOnApproval !== false
  const sound = normalizeSound(config.sound ?? 'Glass')
  const withSound = config.withSound !== false

  // 任务结束：agent 状态从 running 回到 idle
  ctx.on('agent/status', ({ agent, status }) => {
    if (!notifyOnIdle) return
    const prev = lastStatus.get(agent)
    lastStatus.set(agent, status)
    // 仅当确实从 running 转 idle（首次观察为 idle 时不打扰）
    if (status === 'idle' && prev === 'running') {
      notify(shell, 'DSH 任务完成', '当前任务已处理完毕，可以回来查看结果了。', sound, withSound)
    }
  })

  // 中途提示：需要用户批准的操作
  if (notifyOnApproval) {
    ctx.on('approval/request', (req, next) => {
      const toolName = req?.toolName ?? '未知工具'
      const reason = req?.reason ?? ''
      const message = reason
        ? `工具「${toolName}」需要你的确认：${reason}`
        : `工具「${toolName}」需要你的确认，请返回 DSH 处理。`
      // 通知不阻塞审批链：立即发送，并继续调用 next()
      notify(shell, 'DSH 需要操作', message, sound, withSound)
      return next()
    })
  }
}
