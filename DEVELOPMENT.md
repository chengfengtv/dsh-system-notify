# Development Guide — DSH 插件四层链路检查清单

> 本文档来自 `dsh-system-notify` 开发过程中的实战踩坑总结。
> 修改本插件（或其他 DSH 插件）时，**照这条链路检查**，就不会再出现
> "代码改了、构建成功了，但页面没有变化"的情况。

---

## 🎯 核心认知：不是"一个点"，而是"四层"必须同时正确

插件修改不生效，问题不是单点，而是 **后端设置、前端组件、客户端构建、运行进程** 四层必须**同时**正确：

```
后端注册设置 → 放行命名空间 → 前端组件 → 客户端构建 → 运行进程
     ①              ②             ③           ④          ⑤
```

---

## ① 后端注册设置

插件通过 `ctx.settings.register()` 注册命名空间和字段：

```ts
ctx.settings.register('dsh-system-notify', {  // 命名空间
  notificationEnabled: ...,  // 字段1
  withSound: ...,            // 字段2
})
```

⚠️ 只完成这一步，**设置 API 里能看到字段，但页面不会自动出现开关**。

---

## ② 放行设置命名空间

Harness 的 `dsh-host-apiproxy` 只允许**指定命名空间**出现在产品设置 API 中。必须把：

```
dsh-system-notify
```

加入 **`PRODUCT_SETTINGS_NAMESPACES`**。

**验证方法**：调用 `settings.describe`，确认返回结果**同时包含**：

- `dsh-system-notify`
- `notificationEnabled`
- `withSound`

---

## ③ 前端设置组件（必须单独实现）

Harness 的"通用设置"**不会根据后端 schema 自动生成 UI**。插件必须注册：

```
settings.general.item
```

⚠️ 否则后端字段存在，页面仍然什么都没有。

---

## ④ 客户端构建（两件事必须同时做对）

### (a) 前端插件必须写入 package.json

需要提供：

```json
"exports": {
  "./client": "./lib/client.js"
}
```

以及：

```json
"dsh": {
  "client": {
    "platform": "web",
    "inject": [...]
  }
}
```

否则 Harness **不会把插件加入浏览器启动清单**。

### (b) 必须使用 Harness 专用 clientBundle 构建

**不能**直接生成普通 ESM 文件（普通文件开头类似 `import ...`）。

Harness 要求客户端文件必须以类似下面的代码注册：

```js
window.__ModuleLoader__.load({
  id: "dsh-system-notify",
  factory: ...
})
```

否则会报错：**`loaded without registering "dsh-system-notify"`**

⚠️ **验证时必须直接检查浏览器实际收到的文件**：

```
http://127.0.0.1:3080/plugins/dsh-system-notify/client.js
```

不能只检查源目录里的文件！

---

## ⑤ 运行进程（最常见坑）

### 重启时必须先结束真正占用 3080 的旧进程

多次出现"新文件已经生成，但页面还是旧版本"，原因是**旧 Harness 进程仍占用 3080**，新进程启动时实际报了：

```
EADDRINUSE
```

**正确流程**：

```bash
# 1. 找到真实 PID
lsof -nP -iTCP:3080 -sTCP:LISTEN

# 2. 停止该 PID
kill <PID>

# 3. 再启动 Harness

# 4. 确认 3080 的新 PID

# 5. 重新请求插件 client.js，确认内容确实更新
```

---

## 🔧 React 外部状态订阅：保留 this（隐蔽 bug）

开关不显示的最后一个实际代码错误：

```jsx
// ❌ 错误：丢失方法 this，组件渲染时异常
useSyncExternalStore(
  props.scope.subscribe,
  props.scope.getSnapshot
)
```

```jsx
// ✅ 正确：用闭包保留 this
useSyncExternalStore(
  listener => props.scope.subscribe(listener),
  () => props.scope.getSnapshot()
)
```

---

## ✅ 最重要的验收标准（七项全过才算成功）

| # | 验收项 | 检查方式 |
|---|--------|---------|
| 1 | `settings.describe` 有两个设置字段 | API 调用 |
| 2 | 首页启动清单有 `dsh-system-notify` | 浏览器启动清单 |
| 3 | `/plugins/dsh-system-notify/client.js` 返回 200 | HTTP 请求 |
| 4 | 文件包含 `window.__ModuleLoader__.load` | 文件内容 |
| 5 | 插件 ID 正确 | 文件内容 |
| 6 | 3080 没有旧进程占用 | `lsof` |
| 7 | 设置页面真实显示并能保存 | 页面操作 |

最后再检查设置页面是否真实显示并能保存。

---

## 📌 本仓库开发备忘

- **host 半区**：`lib/index.js`（后端：设置注册、事件监听）
- **client 半区**：`lib/client.js`（浏览器：设置组件、UI）
- **构建**：`tsdown.config.ts`（tsdown 打包 clientBundle）
- **安装**：`dsh plugin --profile web add link:/path/to/dsh-system-notify`
