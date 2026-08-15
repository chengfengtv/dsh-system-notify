import { useSyncExternalStore } from 'react'
import type { ClientContext } from '@deepseek-ai/dsh-client-runtime/client'
import type { PropsLocale, PropsRuntime } from '@deepseek-ai/dsh-client-ui-slots'
import type {} from '@deepseek-ai/dsh-client-ui-settings/client'
const NS = 'dsh-system-notify'
const LOCALE = 'settings.dshSystemNotify'
type State = { notificationEnabled: boolean; withSound: boolean }
type Scope = { getSnapshot: () => { status: string; value?: Record<string, unknown>; writable: boolean }; subscribe: (fn: () => void) => () => void; set: (key: string, value: unknown) => Promise<void> }
const Row = (props: PropsRuntime<'settings.general.item'> & PropsLocale<typeof LOCALE> & { scope: Scope }) => {
  const snapshot = useSyncExternalStore(
    listener => props.scope.subscribe(listener),
    () => props.scope.getSnapshot(),
  )
  if (snapshot.status === 'unavailable') return null
  const value = (snapshot.value ?? {}) as Partial<State>
  return <div style={{ display: 'grid', gap: 10, padding: '12px 0' }}><div style={{ fontWeight: 600 }}>{props.t('title')}</div><div style={{ display: 'grid', gap: 14 }}>{([['notificationEnabled', 'notifications'], ['withSound', 'sound']] as const).map(([key, label]) => {
    const enabled = value[key] !== false
    return <div key={key} style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', minHeight: 38 }}><span>{props.t(label)}</span><button type="button" role="switch" aria-checked={enabled} aria-label={props.t(label)} disabled={!snapshot.writable} onClick={() => { void props.scope.set(key, !enabled) }} style={{ position: 'relative', width: 48, height: 28, padding: 0, border: 0, borderRadius: 999, background: enabled ? '#111318' : '#c9cbd1', cursor: snapshot.writable ? 'pointer' : 'not-allowed', opacity: snapshot.writable ? 1 : 0.55, transition: 'background-color 160ms ease' }}><span aria-hidden="true" style={{ position: 'absolute', top: 3, left: enabled ? 23 : 3, width: 22, height: 22, borderRadius: '50%', background: '#fff', boxShadow: '0 1px 3px rgba(0,0,0,.22)', transition: 'left 160ms ease' }} /></button></div>
  })}</div></div>
}
export const inject = ['slots', 'locale', 'remote', 'settingsScope']
export function apply(ctx: ClientContext): void {
  const scope = ctx.settingsScope.bind<State>({ namespace: NS })
  ctx.effect(() => ctx.locale.register(LOCALE, { zh: { title: '系统通知', notifications: '弹窗通知', sound: '声音通知' }, en: { title: 'System notifications', notifications: 'Popup notifications', sound: 'Sound notifications' } }), 'dsh-system-notify: locales')
  ctx.slots.inject('settings.general.item', () => ctx.slots.register({ name: 'settings.general.item', id: NS, order: 30, locale: LOCALE, inject: () => ({ scope }) }, Row))
}
