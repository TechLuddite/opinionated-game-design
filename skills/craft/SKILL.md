---
name: craft
description: Concrete HTML5 Canvas and Three.js game craft standards for visual art direction, game feel, audio, gamepad safety, and genre patterns.
---

# Game Craft Guide

Actionable HTML5 Canvas and Three.js craft standards for single-file playable builds. Treat `problems` records as a failure-prevention floor, never a visual ceiling.

## Visual Art Direction

- Commit to a bold, cohesive palette, silhouette contrast, and lighting mood instead of generic boxes or flat primitives.
- Derive vivid arcade colors from `PALETTE` with an HSL saturation booster (`setHSL(h, Math.max(s, 0.85), l)`) for focal characters, projectiles, and sky accents instead of linearly `.lerp()`-mixing pastel themes like Catppuccin toward gray or white.
- Pre-bake rich sky gradients, glowing suns, lit skyline windows, and `shadowBlur` glows onto static offscreen `CanvasTexture` backdrops or cached sprites once inside `build()` (zero per-frame cost), paired with dark-theme `emissive` highlights and crisp figure/ground contrast.
- Build multi-part entities (segmented characters, hulls with wings/canopies, turrets, destructible props) and pair every airborne or lane entity with a ground shadow matching its actual hitbox.
- Use additive (`globalCompositeOperation = 'lighter'`) double-stroke halos or pre-baked cached sprites during gameplay, and never call `ctx.shadowBlur` or allocate `createRadialGradient` per entity per frame inside the hot render loop (`build()` one-time texture baking is fine).
- Always wrap `globalCompositeOperation` and `globalAlpha` changes in `save()`/`restore()` so glow effects do not wash out the HUD.
- Keep the HUD compact and pinned to viewport corners with high contrast, leaving the center arena clear.

## Game Feel and Juice

- Add crisp hitstop (`0.035 to 0.085s` brief impact freeze on heavy hits or kills), smooth exponentially decaying camera shake (`trauma * trauma` scaled by `Math.exp(-k * dt)`), muzzle flashes, and directional knockback.
- Pre-allocate fixed-size particle pools (`maxParticles` ring buffers) to prevent GC spikes during dense waves.
- Cap replicating hazards, splitters, and wave-spawning enemies (`<= 40` active) plus active projectiles (`<= 120`), skipping or recycling spawns at cap instead of letting exponential replication tank frame rate.
- Pair impacts with `1 to 3` frame bright hit flashes, scale pop, and brief floating combat/score feedback.
- Give enemies readable wind-up telegraphs (`>= 0.25s` color/pose cue) before fast strikes, dashes, or boss attacks.

## Audio and Music

- Synthesize procedural Web Audio sound effects and ambient/driving basslines from Turn 1 using one shared `AudioContext` resumed on the first keyboard, pointer, or gamepad input.
- Differentiate attack, hit, parry/block, pickup, warning, and explosion envelopes through a master `GainNode` with per-sound cooldown/polyphony limits so rapid hits do not clip.
- Provide a simple `M` key mute toggle and start audio gracefully if autoplay is blocked.

## HTML5 and Gamepad Safety

- Never rely on inline HTML `onclick="fn()"` inside `<script type="module">` unless bound via `addEventListener` inside the module or explicitly attached to `window`. Prefer `addEventListener` for all buttons and focus overlays.
- Support both keyboard and Gamepad (`navigator.getGamepads()`), applying `0.18` stick deadzones and rising-edge button tracking for one-press actions.
- Never bind Gamepad `B` (`buttons[1]`) or `A` (`buttons[0]`) to Pause or Cancel during active play. Keep face buttons (`A`/`B`/`X`/`Y`) and triggers/bumpers on gameplay actions, and bind `Start` (`buttons[9]`), `Escape`, or `P` to Pause.
- Clamp frame delta (`dt = Math.min(rawDt, 0.05)`) and step fast projectiles, pinball balls, or rotating flippers across `4 to 8` physics substeps per frame with swept segment/capsule checks so fast collisions never tunnel.

## Genre Craft Checklist

- **Brawler / Beat-em-up:** Keep depth lane `y`/`z` separate from jump `altitude`. Match shadow footprint to lane tolerance, cap concurrent active attackers, and include combos, grabs/throws, or a distinct power transformation.
- **3D Flight / Dogfight / Vehicle:** Smooth damped chase camera (`1 - Math.exp(-k * dt)`), readable pitch/roll/yaw banking, target lock-on + lead indicator, and clear horizon/terrain landmarks.
- **Shmup / Survivors / Action Platformer:** Distinct silhouette and hue separation between player and enemy projectiles, generous player core hitbox (`50 to 70%` of sprite), and escalating multi-phase waves with telegraphed boss patterns.
- **Pinball / Rescue / Arena:** Multi-substep swept ball/flipper physics, readable scoring multipliers and targets, clear objective beacons, fuel/shield status, and crisp recovery feedback.
