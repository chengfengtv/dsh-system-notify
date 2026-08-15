window.__ModuleLoader__.load({
	id: "dsh-system-notify",
	factory: (require) => {
		var module = { exports: {} };
		var exports = module.exports;
		Object.defineProperty(exports, Symbol.toStringTag, { value: "Module" });
		let react = require("react");
		let react_jsx_runtime = require("react/jsx-runtime");
		//#region src-client.tsx
		const NS = "dsh-system-notify";
		const LOCALE = "settings.dshSystemNotify";
		const Row = (props) => {
			const snapshot = (0, react.useSyncExternalStore)((listener) => props.scope.subscribe(listener), () => props.scope.getSnapshot());
			if (snapshot.status === "unavailable") return null;
			const value = snapshot.value ?? {};
			return /* @__PURE__ */ (0, react_jsx_runtime.jsxs)("div", {
				style: {
					display: "grid",
					gap: 10,
					padding: "12px 0"
				},
				children: [/* @__PURE__ */ (0, react_jsx_runtime.jsx)("div", {
					style: { fontWeight: 600 },
					children: props.t("title")
				}), /* @__PURE__ */ (0, react_jsx_runtime.jsx)("div", {
					style: {
						display: "grid",
						gap: 14
					},
					children: [["notificationEnabled", "notifications"], ["withSound", "sound"]].map(([key, label]) => {
						const enabled = value[key] !== false;
						return /* @__PURE__ */ (0, react_jsx_runtime.jsxs)("div", {
							style: {
								display: "flex",
								justifyContent: "space-between",
								alignItems: "center",
								minHeight: 38
							},
							children: [/* @__PURE__ */ (0, react_jsx_runtime.jsx)("span", { children: props.t(label) }), /* @__PURE__ */ (0, react_jsx_runtime.jsx)("button", {
								type: "button",
								role: "switch",
								"aria-checked": enabled,
								"aria-label": props.t(label),
								disabled: !snapshot.writable,
								onClick: () => {
									props.scope.set(key, !enabled);
								},
								style: {
									position: "relative",
									width: 48,
									height: 28,
									padding: 0,
									border: 0,
									borderRadius: 999,
									background: enabled ? "#111318" : "#c9cbd1",
									cursor: snapshot.writable ? "pointer" : "not-allowed",
									opacity: snapshot.writable ? 1 : .55,
									transition: "background-color 160ms ease"
								},
								children: /* @__PURE__ */ (0, react_jsx_runtime.jsx)("span", {
									"aria-hidden": "true",
									style: {
										position: "absolute",
										top: 3,
										left: enabled ? 23 : 3,
										width: 22,
										height: 22,
										borderRadius: "50%",
										background: "#fff",
										boxShadow: "0 1px 3px rgba(0,0,0,.22)",
										transition: "left 160ms ease"
									}
								})
							})]
						}, key);
					})
				})]
			});
		};
		const inject = [
			"slots",
			"locale",
			"remote",
			"settingsScope"
		];
		function apply(ctx) {
			const scope = ctx.settingsScope.bind({ namespace: NS });
			ctx.effect(() => ctx.locale.register(LOCALE, {
				zh: {
					title: "系统通知",
					notifications: "弹窗通知",
					sound: "声音通知"
				},
				en: {
					title: "System notifications",
					notifications: "Popup notifications",
					sound: "Sound notifications"
				}
			}), "dsh-system-notify: locales");
			ctx.slots.inject("settings.general.item", () => ctx.slots.register({
				name: "settings.general.item",
				id: NS,
				order: 30,
				locale: LOCALE,
				inject: () => ({ scope })
			}, Row));
		}
		//#endregion
		exports.apply = apply;
		exports.inject = inject;
		return module.exports;
	}
});

//# sourceMappingURL=client.js.map