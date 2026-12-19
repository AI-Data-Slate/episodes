/**
 * Nine Companion (Os Capitis IX) — Hermes Desktop / Web plugin.
 *
 * Install path: ~/.hermes/desktop-plugins/nine-companion/plugin.js
 * Folder name must match export default `id` ('nine-companion').
 *
 * Plain uncompiled ESM — UI uses jsx()/jsxs() from react/jsx-runtime.
 * Only imports allowed: @hermes/plugin-sdk, react, react/jsx-runtime.
 */

import {
  atom,
  Badge,
  Button,
  cn,
  haptic,
  host,
  PALETTE_AREA,
  Separator,
  STATUSBAR_AREAS,
  Switch,
  Tip,
  useValue
} from '@hermes/plugin-sdk'
import { Fragment, jsx, jsxs } from 'react/jsx-runtime'

const ID = 'nine-companion'
const DEFAULT_PREFS = {
  bubblesEnabled: true,
  sfxEnabled: false,
  sfxVolume: 0.16,
  cooldownMs: 4500,
  ttlMs: 5500,
  quietFocused: false,
  fallbackToasts: false
}

const VOX_LINES = {
  work: [
    'Cogitating…',
    'Parsing sacred scrolls.',
    'Servo-gears turning.',
    'Executing writ…',
    'Querying data-slate.',
    'Crunching runes.'
  ],
  scan: [
    'Auspex sweeping…',
    'Scanning cogitator logs.',
    'Tracing fault vectors.',
    'Reading parchment deltas.',
    'Evaluating logic-tree.'
  ],
  done: [
    'Task complete. Praise the slate.',
    'Writ sealed.',
    'Vox-chime: all clear.',
    'Output sanctified.',
    'Ledger updated.'
  ],
  wait: [
    'Awaiting orders, Magos.',
    'Your decree is required.',
    'Beacon lit — over to you.',
    'Input pending.'
  ],
  error: [
    'Short-circuit detected!',
    'Smoke in the crown candles!',
    'Logic fault — check trace.',
    'Machine-spirit displeased.'
  ],
  greet: [
    'Os Capitis IX online.',
    'Data-slate warm and ready.',
    'Candles lit. Standing by.'
  ]
}

const SCALE_PRESETS = [0.65, 0.85, 1.0, 1.2]
const VOLUME_PRESETS = [
  { label: 'Low', value: 0.08 },
  { label: 'Med', value: 0.16 },
  { label: 'High', value: 0.3 }
]
const TTL_PRESETS = [
  { label: '3.5s', value: 3500 },
  { label: '5.5s', value: 5500 },
  { label: '9s', value: 9000 }
]

const $prefs = atom({ ...DEFAULT_PREFS })
const $mood = atom('idle')
const $lastLine = atom('')
const $hasPetBubbleApi = atom(false)
const $activeScale = atom(null)

function pickLine(mood, prev) {
  const pool = VOX_LINES[mood] || VOX_LINES.greet
  if (pool.length <= 1) return pool[0] || ''
  let next = prev
  let guard = 0
  while (next === prev && guard < 8) {
    next = pool[Math.floor(Math.random() * pool.length)]
    guard += 1
  }
  return next
}

function toneForMood(mood) {
  if (mood === 'error') return 'error'
  if (mood === 'wait') return 'wait'
  return 'info'
}

function moodDotClass(mood) {
  if (mood === 'error') return 'bg-(--ui-red)'
  if (mood === 'wait') return 'bg-(--ui-yellow)'
  if (mood === 'work' || mood === 'scan') return 'bg-(--ui-accent)'
  if (mood === 'done') return 'bg-(--ui-green)'
  return 'bg-(--ui-text-quaternary)'
}

function createVoxSynth() {
  let audioCtx = null

  const ensureContext = () => {
    if (typeof window === 'undefined') return null
    const Ctor = window.AudioContext || window.webkitAudioContext
    if (!Ctor) return null
    if (!audioCtx) {
      try {
        audioCtx = new Ctor()
      } catch {
        return null
      }
    }
    if (audioCtx.state === 'suspended') {
      audioCtx.resume().catch(() => {})
    }
    return audioCtx
  }

  const playTone = (ctx, freq, startOffset, duration, gainPeak, type = 'triangle', endFreq = null) => {
    const now = ctx.currentTime + startOffset
    const osc = ctx.createOscillator()
    const gain = ctx.createGain()
    osc.type = type
    osc.frequency.setValueAtTime(freq, now)
    if (endFreq !== null) {
      osc.frequency.exponentialRampToValueAtTime(Math.max(40, endFreq), now + duration)
    }
    gain.gain.setValueAtTime(0.0001, now)
    gain.gain.linearRampToValueAtTime(gainPeak, now + 0.015)
    gain.gain.exponentialRampToValueAtTime(0.0001, now + duration)
    osc.connect(gain)
    gain.connect(ctx.destination)
    osc.start(now)
    osc.stop(now + duration + 0.02)
  }

  return {
    unlock() {
      ensureContext()
    },
    play(mood, volume) {
      const ctx = ensureContext()
      if (!ctx || ctx.state !== 'running') return
      const v = Math.max(0.02, Math.min(0.45, Number(volume) || 0.16))
      try {
        if (mood === 'done') {
          playTone(ctx, 523.25, 0, 0.11, v * 0.85, 'triangle')
          playTone(ctx, 783.99, 0.09, 0.18, v, 'sine')
        } else if (mood === 'wait') {
          playTone(ctx, 659.25, 0, 0.22, v * 0.75, 'sine', 587.33)
        } else if (mood === 'error') {
          playTone(ctx, 210, 0, 0.14, v, 'sawtooth', 125)
          playTone(ctx, 160, 0.12, 0.16, v * 0.7, 'square', 96)
        } else if (mood === 'greet') {
          playTone(ctx, 440, 0, 0.07, v * 0.6, 'triangle', 620)
        } else if (mood === 'scan') {
          playTone(ctx, 880, 0, 0.06, v * 0.25, 'sine', 1046)
        }
      } catch {
        // Ignore audio scheduling errors in restricted contexts.
      }
    },
    dispose() {
      if (audioCtx && typeof audioCtx.close === 'function') {
        audioCtx.close().catch(() => {})
      }
      audioCtx = null
    }
  }
}

export default {
  id: ID,
  name: 'Nine Companion',
  description: 'Os Capitis IX servo-skull speech bubbles, optional vox chimes, and quick controls.',

  register(ctx) {
    const loadPrefs = () => {
      const stored = ctx.storage.get('prefs', {})
      const merged = { ...DEFAULT_PREFS, ...(stored && typeof stored === 'object' ? stored : {}) }
      $prefs.set(merged)
      return merged
    }

    const savePrefs = patch => {
      const next = { ...$prefs.get(), ...patch }
      $prefs.set(next)
      ctx.storage.set('prefs', next)
      return next
    }

    loadPrefs()

    const synth = createVoxSynth()
    ctx.onDispose(() => synth.dispose())

    const petApi = ctx.pet && typeof ctx.pet.say === 'function' ? ctx.pet : null
    $hasPetBubbleApi.set(Boolean(petApi))

    let lastEmitAt = 0
    let lastMoodSpoken = ''

    const currentProfile = () => {
      try {
        return host.state.focusedSessionProfile?.get?.() || host.state.profile?.get?.() || undefined
      } catch {
        return undefined
      }
    }

    const setScale = async scale => {
      haptic('tap')
      try {
        const profile = currentProfile()
        const params = profile ? { scale, profile } : { scale }
        await host.request('pet.scale', params)
        $activeScale.set(scale)
        host.notify({ kind: 'info', message: `Nine scale set to ${scale}x` })
      } catch (err) {
        const detail = err instanceof Error ? err.message : String(err)
        host.notify({ kind: 'error', message: `Could not update Nine scale: ${detail}` })
      }
    }

    const speak = (mood, opts = {}) => {
      const prefs = $prefs.get()
      const force = Boolean(opts.force)
      const text = opts.text || pickLine(mood, $lastLine.get())
      if (!text) return

      $mood.set(mood)

      if (!force) {
        if (!prefs.bubblesEnabled && !prefs.sfxEnabled) return
        if (prefs.quietFocused && typeof document !== 'undefined' && document.hasFocus()) {
          if (mood === 'work' || mood === 'scan') return
        }
        const now = Date.now()
        const minGap = mood === 'error' || mood === 'wait' ? 1500 : prefs.cooldownMs
        if (mood === lastMoodSpoken && now - lastEmitAt < minGap) return
        if (now - lastEmitAt < Math.min(1800, minGap)) return
        lastEmitAt = now
        lastMoodSpoken = mood
      } else {
        lastEmitAt = Date.now()
        lastMoodSpoken = mood
      }

      if (prefs.bubblesEnabled || force) {
        $lastLine.set(text)
        const ttlMs = Math.max(1000, Math.min(30000, Number(prefs.ttlMs) || 5500))
        if (petApi) {
          try {
            petApi.say(text, {
              id: 'nine-vox',
              tone: toneForMood(mood),
              ttlMs
            })
          } catch {
            // Fall back cleanly if the pet bubble store refuses the call.
          }
        } else if (prefs.fallbackToasts || force) {
          host.notify({
            kind: mood === 'error' ? 'error' : mood === 'wait' ? 'warning' : 'info',
            message: `IX: ${text}`
          })
        }
      }

      if (prefs.sfxEnabled && opts.sfx !== false) {
        synth.play(mood, prefs.sfxVolume)
      }
    }

    const onUnlock = () => synth.unlock()
    if (typeof window !== 'undefined') {
      ctx.addEventListener(window, 'pointerdown', onUnlock, { once: true, passive: true })
      ctx.addEventListener(window, 'keydown', onUnlock, { once: true, passive: true })
    }

    let prevBusy = Boolean(host.state.busy?.get?.())
    let prevAwaiting = Boolean(host.state.awaitingResponse?.get?.())

    const unsubBusy = host.state.busy?.subscribe?.(busy => {
      const isBusy = Boolean(busy)
      if (isBusy && !prevBusy) {
        speak('work')
      } else if (!isBusy && prevBusy) {
        if ($mood.get() !== 'error') {
          speak('done')
        }
      }
      prevBusy = isBusy
    })
    if (typeof unsubBusy === 'function') ctx.onDispose(unsubBusy)

    const unsubAwait = host.state.awaitingResponse?.subscribe?.(awaiting => {
      const isAwaiting = Boolean(awaiting)
      if (isAwaiting && !prevAwaiting) {
        speak('wait')
      }
      prevAwaiting = isAwaiting
    })
    if (typeof unsubAwait === 'function') ctx.onDispose(unsubAwait)

    ctx.onEvent('*', event => {
      const type = String(event?.type || '').toLowerCase()
      if (!type) return
      if (type.includes('error') || type.includes('failed')) {
        speak('error')
      } else if (type.includes('clarify') || type.includes('approval') || type.includes('attention')) {
        speak('wait')
      } else if (type.includes('reason') || type.includes('thinking')) {
        speak('scan')
      } else if (type.includes('tool')) {
        speak('work')
      } else if (type.includes('complete') || type.includes('finished')) {
        speak('done')
      }
    })

    const profile = currentProfile()
    host
      .request('pet.info.meta', profile ? { profile } : {})
      .then(meta => {
        if (meta && typeof meta.scale === 'number') {
          $activeScale.set(meta.scale)
        }
      })
      .catch(() => {})

    ctx.setTimeout(() => {
      if ($prefs.get().bubblesEnabled && petApi) {
        speak('greet', { sfx: false })
      }
    }, 1200)

    function NineChip() {
      const prefs = useValue($prefs)
      const mood = useValue($mood)
      const lastLine = useValue($lastLine)
      const hasBubble = useValue($hasPetBubbleApi)

      const tipLines = [
        `Nine Companion (${mood})`,
        `Bubbles: ${prefs.bubblesEnabled ? 'on' : 'muted'} · SFX: ${prefs.sfxEnabled ? 'on' : 'off'}`,
        hasBubble ? 'Output: core pet bubble' : 'Output: status-bar fallback',
        lastLine ? `Last: "${lastLine}"` : 'Click to toggle speech bubbles'
      ]

      return jsx(Tip, {
        label: tipLines.join('\n'),
        children: jsxs('button', {
          type: 'button',
          className: cn(
            'inline-flex h-full items-center gap-1.5 px-1.5 text-[0.6875rem] transition-colors',
            'text-(--ui-text-tertiary) hover:bg-(--chrome-action-hover) hover:text-foreground'
          ),
          onClick: () => {
            haptic('tap')
            const next = savePrefs({ bubblesEnabled: !prefs.bubblesEnabled })
            if (next.bubblesEnabled) {
              speak('greet', { force: true })
            } else if (petApi && typeof petApi.clear === 'function') {
              petApi.clear('nine-vox')
            }
          },
          children: [
            jsx('span', {
              className: cn(
                'inline-block h-1.5 w-1.5 rounded-full',
                prefs.bubblesEnabled ? moodDotClass(mood) : 'bg-(--ui-text-quaternary) opacity-45'
              )
            }),
            jsx('span', {
              className: 'font-medium tracking-tight',
              children: prefs.bubblesEnabled ? 'IX' : 'IX·off'
            })
          ]
        })
      })
    }

    function NineSettingsPage() {
      const prefs = useValue($prefs)
      const mood = useValue($mood)
      const lastLine = useValue($lastLine)
      const hasBubble = useValue($hasPetBubbleApi)
      const activeScale = useValue($activeScale)

      const toggleRow = (title, desc, checked, onChange) =>
        jsxs('div', {
          className: 'flex items-center justify-between gap-4 py-2',
          children: [
            jsxs('div', {
              className: 'min-w-0',
              children: [
                jsx('div', { className: 'text-sm font-medium text-foreground', children: title }),
                jsx('div', { className: 'text-xs text-(--ui-text-tertiary)', children: desc })
              ]
            }),
            jsx(Switch, { checked, onCheckedChange: onChange })
          ]
        })

      return jsxs('div', {
        className: 'flex max-w-xl flex-col gap-4 p-4 text-sm',
        children: [
          jsxs('div', {
            className: 'flex items-center justify-between gap-3',
            children: [
              jsxs('div', {
                children: [
                  jsx('h2', { className: 'text-base font-semibold text-foreground', children: 'Nine Companion' }),
                  jsx('p', {
                    className: 'text-xs text-(--ui-text-tertiary)',
                    children: 'Os Capitis IX in-window servo-skull bubbles, chimes, and scale presets.'
                  })
                ]
              }),
              jsx(Badge, {
                variant: hasBubble ? 'default' : 'secondary',
                children: hasBubble ? 'ctx.pet.say active' : 'status fallback'
              })
            ]
          }),

          jsx(Separator, {}),

          jsxs('div', {
            className: 'flex flex-col',
            children: [
              toggleRow(
                'Speech bubbles',
                'Emit short Os Capitis IX lines on turn, reasoning, wait, and fault events.',
                prefs.bubblesEnabled,
                val => savePrefs({ bubblesEnabled: Boolean(val) })
              ),
              toggleRow(
                'Vox / SFX chimes',
                'Play subtle Web Audio servo-chimes (unlocked on first click or keypress).',
                prefs.sfxEnabled,
                val => {
                  savePrefs({ sfxEnabled: Boolean(val) })
                  if (val) {
                    synth.unlock()
                    synth.play('greet', prefs.sfxVolume)
                  }
                }
              ),
              toggleRow(
                'Quiet while focused',
                'Suppress routine work/scan chatter while the Hermes window has focus.',
                prefs.quietFocused,
                val => savePrefs({ quietFocused: Boolean(val) })
              ),
              !hasBubble &&
                toggleRow(
                  'Fallback toasts',
                  'This build does not expose ctx.pet.say — optionally mirror lines as in-app toasts.',
                  prefs.fallbackToasts,
                  val => savePrefs({ fallbackToasts: Boolean(val) })
                )
            ]
          }),

          jsx(Separator, {}),

          jsxs('div', {
            className: 'flex flex-col gap-2',
            children: [
              jsx('div', { className: 'text-xs font-medium text-(--ui-text-secondary)', children: 'Chime volume' }),
              jsx('div', {
                className: 'flex flex-wrap gap-2',
                children: VOLUME_PRESETS.map(p =>
                  jsx(
                    Button,
                    {
                      size: 'sm',
                      variant: Math.abs(prefs.sfxVolume - p.value) < 0.01 ? 'default' : 'outline',
                      onClick: () => {
                        savePrefs({ sfxVolume: p.value })
                        synth.unlock()
                        synth.play('done', p.value)
                      },
                      children: p.label
                    },
                    p.label
                  )
                )
              })
            ]
          }),

          jsxs('div', {
            className: 'flex flex-col gap-2',
            children: [
              jsx('div', { className: 'text-xs font-medium text-(--ui-text-secondary)', children: 'Bubble duration' }),
              jsx('div', {
                className: 'flex flex-wrap gap-2',
                children: TTL_PRESETS.map(p =>
                  jsx(
                    Button,
                    {
                      size: 'sm',
                      variant: prefs.ttlMs === p.value ? 'default' : 'outline',
                      onClick: () => savePrefs({ ttlMs: p.value }),
                      children: p.label
                    },
                    p.label
                  )
                )
              })
            ]
          }),

          jsxs('div', {
            className: 'flex flex-col gap-2',
            children: [
              jsxs('div', {
                className: 'text-xs font-medium text-(--ui-text-secondary)',
                children: [
                  'Nine display scale',
                  activeScale !== null ? ` (current: ${activeScale}x)` : ''
                ]
              }),
              jsx('div', {
                className: 'flex flex-wrap gap-2',
                children: SCALE_PRESETS.map(scale =>
                  jsx(
                    Button,
                    {
                      size: 'sm',
                      variant: activeScale !== null && Math.abs(activeScale - scale) < 0.01 ? 'default' : 'outline',
                      onClick: () => void setScale(scale),
                      children: `${scale}x`
                    },
                    String(scale)
                  )
                )
              })
            ]
          }),

          jsx(Separator, {}),

          jsxs('div', {
            className: 'flex flex-col gap-2',
            children: [
              jsx('div', { className: 'text-xs font-medium text-(--ui-text-secondary)', children: 'Preview voice & chimes' }),
              jsx('div', {
                className: 'flex flex-wrap gap-2',
                children: ['greet', 'work', 'scan', 'done', 'wait', 'error'].map(m =>
                  jsx(
                    Button,
                    {
                      size: 'sm',
                      variant: 'outline',
                      onClick: () => speak(m, { force: true }),
                      children: m
                    },
                    m
                  )
                )
              })
            ]
          }),

          jsx('div', {
            className: 'rounded-md border border-(--ui-stroke-secondary) px-3 py-2 text-xs text-(--ui-text-tertiary)',
            children: jsxs(Fragment, {
              children: [
                jsx('span', { className: 'font-medium text-(--ui-text-secondary)', children: `Mood: ${mood}` }),
                lastLine ? ` — "${lastLine}"` : ' — waiting for activity'
              ]
            })
          })
        ]
      })
    }

    ctx.register({
      id: 'chip',
      area: STATUSBAR_AREAS.right,
      order: 128,
      render: () => jsx(NineChip, {})
    })

    if (typeof ctx.registerSettingsPage === 'function') {
      ctx.registerSettingsPage({
        id: 'settings',
        title: 'Nine Companion',
        icon: 'sparkle',
        order: 60,
        render: () => jsx(NineSettingsPage, {})
      })
    }

    if (PALETTE_AREA) {
      const paletteCmds = [
        {
          id: 'cmd-toggle-bubbles',
          title: 'Nine: Toggle speech bubbles',
          run: () => {
            const next = savePrefs({ bubblesEnabled: !$prefs.get().bubblesEnabled })
            host.notify({ kind: 'info', message: `Nine bubbles ${next.bubblesEnabled ? 'enabled' : 'muted'}` })
          }
        },
        {
          id: 'cmd-toggle-sfx',
          title: 'Nine: Toggle vox/SFX chimes',
          run: () => {
            const next = savePrefs({ sfxEnabled: !$prefs.get().sfxEnabled })
            if (next.sfxEnabled) {
              synth.unlock()
              synth.play('greet', next.sfxVolume)
            }
            host.notify({ kind: 'info', message: `Nine SFX ${next.sfxEnabled ? 'enabled' : 'muted'}` })
          }
        },
        {
          id: 'cmd-test-done',
          title: 'Nine: Test vox-chime (done)',
          run: () => speak('done', { force: true })
        },
        {
          id: 'cmd-test-scan',
          title: 'Nine: Test auspex line (scan)',
          run: () => speak('scan', { force: true })
        },
        ...SCALE_PRESETS.map(scale => ({
          id: `cmd-scale-${String(scale).replace('.', '_')}`,
          title: `Nine: Set scale ${scale}x`,
          run: () => void setScale(scale)
        }))
      ]

      for (const cmd of paletteCmds) {
        ctx.register({
          id: cmd.id,
          area: PALETTE_AREA,
          title: cmd.title,
          data: {
            group: 'Nine Companion',
            label: cmd.title,
            run: cmd.run
          }
        })
      }
    }
  }
}
