Object.defineProperty(exports, Symbol.toStringTag, { value: "Module" });
let react = require("react");
let react_jsx_runtime = require("react/jsx-runtime");
//#region src-client.tsx
const NS = "dsh-system-notify";
const LOCALE = "settings.dshSystemNotify";
const Row = (props) => {
	const snapshot = (0, react.useSyncExternalStore)(props.scope.subscribe, props.scope.getSnapshot);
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
				gap: 8
			},
			children: [["notificationEnabled", "notifications"], ["withSound", "sound"]].map(([key, label]) => /* @__PURE__ */ (0, react_jsx_runtime.jsxs)("label", {
				style: {
					display: "flex",
					justifyContent: "space-between",
					alignItems: "center",
					cursor: snapshot.writable ? "pointer" : "default"
				},
				children: [/* @__PURE__ */ (0, react_jsx_runtime.jsx)("span", { children: props.t(label) }), /* @__PURE__ */ (0, react_jsx_runtime.jsx)("input", {
					type: "checkbox",
					role: "switch",
					checked: value[key] !== false,
					disabled: !snapshot.writable,
					onChange: () => {
						props.scope.set(key, !value[key]);
					}
				})]
			}, key))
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
