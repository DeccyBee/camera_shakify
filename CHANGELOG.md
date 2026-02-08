# Changelog


## [Unreleased]

- Added seamless loop feature: user-defined loop start/end frames with automatic crossfade blending for invisible loop transitions. Includes easing options (Linear, Smooth, Ease In, Ease Out) and auto/manual blend frame control.


## [0.5.1] - 2026-02-07

- Fix bug caused by a change in Blender 5.0's Python API for creating drivers.  It caused the location component of the shake to not animate.


## [0.5.0] - 2025-02-10

- Update code to work properly with the new slotted/layered Action APIs in Blender 4.4.  Otherwise functionally identical to v0.4.0.


## [0.4.0] - 2025-02-10

- Added button to prep blend files for submission to render farms.  A common issue that people ran into when working with Camera Shakify is that they would have to bake their camera animation for submission to a Render Farm, since Camera Shakify shakes don't function without the addon installed.  This button addresses this by instead creating a small auto-execute Python script in the blend file that registers the minimal types and properties needed for the shakes to function.


## [0.3.0] - 2024-10-14

### Additions

- Turned into a [Blender Extension](https://extensions.blender.org/add-ons/camera-shakify/).  No functional changes.


[Unreleased]: https://github.com/EatTheFuture/camera_shakify/compare/v0.5.1...HEAD
[0.5.1]: https://github.com/EatTheFuture/camera_shakify/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/EatTheFuture/camera_shakify/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/EatTheFuture/camera_shakify/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/EatTheFuture/camera_shakify/releases/tag/v0.3.0
