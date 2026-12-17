---
name: threejs-scene-engineering
description: Build browser-based 3D scenes with Three.js, WebGL or WebGPU within a measured frame and asset budget. Use for 3D web experiences, shaders, glTF loading, scene performance and rendered-output verification.
---

# Three.js and Real-Time 3D Scene Engineering

Measure frame time on a named device and inspect the rendered frame. Code that compiles is not a scene that works.

## Inputs

- Target devices and browsers, and the frame budget (e.g. 16 ms at 60 fps).
- Asset budget: total download size, texture memory, triangle count.
- The interaction the scene must support.

## Procedure

1. **Set the budget first.** Frame time, asset weight, draw calls. Write it down.
2. **Build the scene graph.** Camera, lights, materials, controls. Keep the render loop free of allocation.
3. **Load assets deliberately.** glTF with Draco/meshopt where needed; dispose geometries, materials and textures on teardown.
4. **Write shaders with a fallback.** Check WebGL2/WebGPU support; provide a reduced path if the feature is missing.
5. **Profile.** Use the browser's performance tools; record frame time, draw calls and memory on a named device.
6. **Verify visually.** Render a screenshot in a headless browser and inspect it — not just the console.
7. **Record.** Three.js version, asset sizes, measured frame time, browser tested.

## Quality standards

- Renders in a headless browser screenshot.
- Frame time and asset weight measured against the budget.
- GPU resources disposed on unmount.
- No console errors or warnings in the recorded run.

## Security

- Treat loaded models and textures as untrusted input; validate size and format.
- Do not load assets from origins the user has not approved.

## References

`source.threejs`, `source.webgl`, `source.webgpu`, `source.gltf`, `source.webxr`.
