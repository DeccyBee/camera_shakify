# Camera Shakify

An addon for Blender that lets you easily add [realistic camera shake](https://youtu.be/4lCm_jqoBrI) to your cameras.

Versions 0.3.x and 0.4.x of this addon require Blender 4.2 or 4.3.

Versions 0.5.0 or later require Blender 4.4 or later.

## Features

- 9 pre-recorded camera shake presets captured from real handheld footage
- Per-shake controls for influence, scale, speed, and frame offset
- Multiple shakes can be stacked on a single camera
- Manual timing mode for hand-animated shake progression
- **Seamless looping** — define a loop range and the shake repeats invisibly, perfect for looping animations and game cinematics
- Render farm support — prep your .blend file so shakes work without the addon installed

## Seamless Loop

Enable **Loop** on any shake to make it repeat seamlessly between a start and end frame. The addon uses a dual-empty crossfade system that blends between two phase-shifted versions of the shake animation, so the loop transition is invisible — no pops, no calming, no speed changes.

**Loop controls:**
- **Loop Start / End** — timeline frames where the loop begins and repeats
- **Easing** — blend curve type (Linear, Smooth, Ease In, Ease Out)
- **Auto Blend** — automatically calculates blend duration (20% of loop range)
- **Blend Frames** — manual control over how many frames the crossfade takes (when Auto Blend is off)

Loop works alongside speed, offset, influence, and scale — all parameters remain fully controllable.

# License

The code in this addon is licensed under the GNU General Public License, version 3.  Please see LICENSE_CODE.md for details.

The camera shake data is [CC0](https://creativecommons.org/publicdomain/zero/1.0/).  Please see LICENSE_DATA.md for details.

# Contributing

Although we are not specifically looking for contributions right now, if you would like to contribute please keep in mind the following things:

- By submitting any work for inclusion in this addon, you agree to license it under the same terms as above, and you assert that you have the rights to do so.
- Larger changes to the addon are likely to be rejected unless by pure coincidence they happen to align with our goals for the project.  So if you are considering a larger change, please either file an issue or otherwise contact us to discuss your idea before starting work on it, so that you don't inadvertantly waste your time.
