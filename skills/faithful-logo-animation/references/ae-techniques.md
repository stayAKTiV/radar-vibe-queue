# After Effects Techniques — Faithful Logo Animation

Read this file when building the comp. All techniques operate only on duplicates/mattes of the supplied artwork; the locked source layer is never altered.

## Horizontal glitch

- Duplicate the preserved artwork layer into `LOGO_GLITCH_BANDS`.
- Apply rectangular masks to narrow horizontal bands.
- Offset each band by a very small amount (a few pixels).
- Keyframe with short hold/linear keys lasting 1–4 frames.
- Keep displacement purely horizontal and controlled.
- Alternatives at very low values: `Transform`, `Displacement Map`, or `Turbulent Displace` driven by a matte derived from the existing artwork.

## Scanline motion

- Derive a temporary matte from the existing artwork (`LOGO_REVEAL_MATTE`).
- Animate the matte vertically across the logo during reveal/glitch windows only.
- Keep opacity and contrast restrained.
- Do not draw a visible scanline texture if the source does not contain one.

## Texture flicker

- Use the `LOGO_TEXTURE_FLICKER` duplicate.
- Modulate opacity, contrast, or threshold for only a few frames, synchronized with glitch moments.
- Use hold keyframes or stepped interpolation so changes snap rather than drift.

## Crisp mechanical timing

- Hold keyframes for sudden changes; linear keyframes for deliberate movement.
- Short ease-in/ease-out only where needed.
- Avoid bounce, overshoot, elastic presets, and slow cinematic easing.
- Posterize Time (12–18 fps) may be applied to glitch/assembly elements only when the reference has a choppy mechanical quality — not to the whole comp by default.

## Reveal and assembly

- Reveal only pixels that already exist: mask wipe, crop, or opacity ramp over 0.00–0.40s, centered and structurally faithful.
- Assembly (0.40–1.20s): move existing sections with small translations/rotations/scale changes into their exact final positions; end precisely on the source layout.
- If a section's boundary is not clearly visible, do not separate it — animate the whole preserved layer instead.

## Final resolve check

- At 9.50–10.00s, disable/hide all glitch, flicker, and matte layers and confirm the visible stack reproduces the source image pixel-for-pixel in wording, color, and placement.
- Compare against `SOURCE_LOCKED_DO_NOT_EDIT` before export.
