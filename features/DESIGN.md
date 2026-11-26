---
name: Obsidian Kinetic
colors:
  surface: '#131315'
  surface-dim: '#131315'
  surface-bright: '#39393b'
  surface-container-lowest: '#0e0e10'
  surface-container-low: '#1c1b1d'
  surface-container: '#201f21'
  surface-container-high: '#2a2a2c'
  surface-container-highest: '#353437'
  on-surface: '#e5e1e4'
  on-surface-variant: '#c4c7c8'
  inverse-surface: '#e5e1e4'
  inverse-on-surface: '#313032'
  outline: '#8e9192'
  outline-variant: '#444748'
  surface-tint: '#c6c6c7'
  primary: '#ffffff'
  on-primary: '#2f3131'
  primary-container: '#e2e2e2'
  on-primary-container: '#636565'
  inverse-primary: '#5d5f5f'
  secondary: '#c8c5cc'
  on-secondary: '#303035'
  secondary-container: '#47464c'
  on-secondary-container: '#b6b4bb'
  tertiary: '#ffffff'
  on-tertiary: '#2f3034'
  tertiary-container: '#e3e2e7'
  on-tertiary-container: '#636469'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#e2e2e2'
  primary-fixed-dim: '#c6c6c7'
  on-primary-fixed: '#1a1c1c'
  on-primary-fixed-variant: '#454747'
  secondary-fixed: '#e4e1e8'
  secondary-fixed-dim: '#c8c5cc'
  on-secondary-fixed: '#1b1b20'
  on-secondary-fixed-variant: '#47464c'
  tertiary-fixed: '#e3e2e7'
  tertiary-fixed-dim: '#c6c6cb'
  on-tertiary-fixed: '#1a1b1f'
  on-tertiary-fixed-variant: '#46464b'
  background: '#131315'
  on-background: '#e5e1e4'
  surface-variant: '#353437'
typography:
  display-lg:
    fontFamily: Manrope
    fontSize: 56px
    fontWeight: '700'
    lineHeight: 64px
    letterSpacing: -0.03em
  display-lg-mobile:
    fontFamily: Manrope
    fontSize: 36px
    fontWeight: '700'
    lineHeight: 44px
    letterSpacing: -0.025em
  headline-xl:
    fontFamily: Manrope
    fontSize: 40px
    fontWeight: '600'
    lineHeight: 48px
    letterSpacing: -0.025em
  headline-xl-mobile:
    fontFamily: Manrope
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Manrope
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.015em
  title-lg:
    fontFamily: Manrope
    fontSize: 20px
    fontWeight: '500'
    lineHeight: 28px
    letterSpacing: -0.01em
  title-md:
    fontFamily: Hanken Grotesk
    fontSize: 17px
    fontWeight: '600'
    lineHeight: 24px
    letterSpacing: -0.01em
  body-lg:
    fontFamily: Hanken Grotesk
    fontSize: 17px
    fontWeight: '400'
    lineHeight: 26px
    letterSpacing: -0.005em
  body-md:
    fontFamily: Hanken Grotesk
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 22px
    letterSpacing: 0em
  body-sm:
    fontFamily: Hanken Grotesk
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
    letterSpacing: 0.005em
  label-md:
    fontFamily: Hanken Grotesk
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Hanken Grotesk
    fontSize: 10px
    fontWeight: '600'
    lineHeight: 14px
    letterSpacing: 0.06em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-tablet: 1.5rem
  gutter-desktop: 2rem
  margin: 1rem
  margin-tablet: 2rem
  margin-desktop: 3rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2.5rem
---

## Brand & Style
The design system channels an uncompromising standard of computational luxury, pairing the deep physical immersion of an Apple Dynamic Island hardware-software continuum with the precision of machined titanium. The aesthetic evokes the quiet authority of high-end mechanical instruments, executive aerospace interfaces, and micro-machined obsidian surfaces.

The emotional signature is stoic, immediate, and ultra-refined. Visual friction is purged entirely in favor of fluid physical tactility, pure blacks, micro-luminescence, and surgical hairline delineations. Light is never emitted as gratuitous neon tint; rather, light exists strictly as optical energy—diffuse white highlights, glass reflections, and subtle silver radiants catching the edge of pure carbon-black planes.

## Colors
The system rejects polychromatic status cues in favor of strict tonal luminance. The palette constructs depth across OLED boundaries:

- **Absolute Ground (`#000000`)**: The infinite OLED baseline, reserved for true canvas backing and unilluminated negative space.
- **Obsidian Plate (`#0a0a0c` to `#16161a`)**: Foundational containment layers and dynamic island shells that hover directly above true black.
- **Machined Titanium (`#232328`)**: Interactive components, elevated segment surfaces, and depressed tactile targets.
- **Specular Gray (`#34343a`)**: Inactive states, micro-divider grooves, and passive tactile wells.
- **Atmospheric Zinc (`#8e8e93` / `#a1a1aa`)**: Low-energy metadata, secondary indicators, and passive instrumentation labels.
- **Specular Luminescence (`#ffffff`)**: High-priority alphanumeric data, primary action indicators, active micro-beacons, and focused states.

All translucent overlays use calibrated white luminescence (`rgba(255, 255, 255, 0.06)` to `rgba(255, 255, 255, 0.16)`) to produce structural borders without introducing chrominance.

## Typography
Typographic rhythm balances the sculptural weight of Manrope headlines with the razor-sharp legibility of Hanken Grotesk for interactive and numeric readouts. 

Headline hierarchies employ negative letter tracking to replicate high-density optical master printing. Body and label tiers leverage open tracking alongside tall x-height proportions to guarantee instant scannability against deep black backdrops. Micro-labels (`label-sm`) default to uppercase tracking, referencing military avionics and precision industrial engravings.

## Layout & Spacing
The layout adheres to an adaptive fluid grid structured around tight geometric nesting. Modular cards simulate machined surface pods resting within an OLED cockpit.

- **Mobile (<768px)**: 4-column fluid matrix, compact 16px margins, vertical stack reflows. Island-style controls remain docked or anchored to safe visual perimeters.
- **Tablet (768px–1024px)**: 8-column fluid matrix, 24px gutters, asymmetric multi-pane compositions.
- **Desktop (>1024px)**: 12-column disciplined layout constrained to a maximum content width of 1440px, anchored by 32px gutters and 48px outer margins.

Internal container padding strictly adheres to the 8pt spatial cadence (`0.5rem`, `1rem`, `1.5rem`), maintaining architectural rigidity across expanding dynamic capsules.

## Elevation & Depth
Depth is constructed through material density, internal reflections, and frosted hairline delineations rather than standard drop shadows:

- **Level 0 (Floor)**: `#000000` absolute OLED darkness. Pure light absorption.
- **Level 1 (Substratum Capsule)**: `#0a0a0c` backplate wrapped with a 1px frosted hairline (`rgba(255, 255, 255, 0.08)`).
- **Level 2 (Tactile Plate)**: `#16161a` to `#232328`, utilizing a double border: an outer 1px stroke of `rgba(255, 255, 255, 0.12)` paired with a soft top-edge highlight (`inset 0 1px 0 0 rgba(255, 255, 255, 0.18)`), mimicking chamfered titanium edges.
- **Level 3 (Dynamic Island / Floating Pod)**: `#000000` core with a 1px perimeter of `rgba(255, 255, 255, 0.16)`, reinforced by a multi-layered ambient obsidian drop: `0 8px 32px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(255, 255, 255, 0.08)`.
- **Level 4 (Luminescent Flare)**: Translucent overlays featuring `backdrop-filter: blur(24px) saturate(180%)`, catching ambient UI light.

## Shapes
Geometry uses calibrated continuous curvature (`roundedness: 2`). Standard containers and control panels rely on 0.5rem (`8px`) radii to reflect industrial chassis tooling. 

Hero capsules, audio indicators, dynamic badges, and primary pill actions use continuous super-ellipse contours (`rounded-xl` at `1.5rem` or full circular pills). This dual-radius language balances structural data grids against tactile interactive capsules that feel magnetic and kinetic.

## Components

### Buttons & Interactive Pills
- **Primary Kinetic Capsule**: Pure white (`#ffffff`) solid fill with rich graphite text (`#0a0a0c`). Focus states introduce an outer 2px halo (`rgba(255, 255, 255, 0.3)`).
- **Titanium Secondary**: Matte obsidian (`#232328`) base with a 1px specular perimeter (`rgba(255, 255, 255, 0.12)`) and pure white text. Active pressed states compress scale to `0.98` with an inset ambient shade.
- **Ghost Action**: Transparent fill, `rgba(255, 255, 255, 0.08)` border, brightening to `rgba(255, 255, 255, 0.2)` on pointer hover.

### Dynamic Audio Pulses & Badges
- **Luminescent Waveforms**: Rendered entirely in monochrome: active vertical bars alternate between `#ffffff` and `#8e8e93`, driven by subtle inner-glow filters rather than saturated colors.
- **Capsule Badges**: Ultra-compact pill architecture (`rounded-xl`), `#16161a` core, 1px frosted boundary, with 10px uppercase tracking for internal text.

### Chips & Filters
- Compact 28px height, rounded pill shape. Inactive chips use translucent obsidian (`rgba(35, 35, 40, 0.6)`) with muted zinc labels (`#8e8e93`). Active chips transition to solid titanium (`#232328`) with high-contrast `#ffffff` text and a luminous micro-dot indicator (`#ffffff`, 4px diameter).

### Input Fields & Controls
- **Input Troughs**: Inset dark wells (`#0a0a0c`) framed with a 1px border (`rgba(255, 255, 255, 0.1)`). Focused inputs transition the border to `rgba(255, 255, 255, 0.4)` accompanied by a subtle white ambient haze (`0 0 12px rgba(255, 255, 255, 0.05)`). Placeholder copy remains anchored at `#8e8e93`.
- **Switches & Radios**: Switches feature a pill-shaped obsidian trough (`#16161a`) housing a precision-machined titanium thumb (`#ffffff`) that snaps horizontally with high-velocity damping. Checkboxes and radios employ 1px specular white boundaries that fill with an opaque white disc when selected.

### Lists & Surface Cards
- **Cards**: Layered `#0a0a0c` plates bordered by a 1px hairline (`rgba(255, 255, 255, 0.08)`). Top edge carries a directional ambient bevel (`inset 0 1px 0 0 rgba(255, 255, 255, 0.1)`).
- **Segmented Lists**: Separated by ultra-fine horizontal borders (`rgba(255, 255, 255, 0.05)`). Interactive rows trigger a background shift to `rgba(255, 255, 255, 0.04)` upon hover or touch.