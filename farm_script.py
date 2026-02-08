# Code for managing a blend-file-local script that registers the minimal types
# and properties needed for Camera Shakify shakes to animate even without Camera
# Shakify installed. Useful mainly for submitting files to render farms.

import bpy

FARM_SCRIPT_NAME = "camera_shakify_init.py"

FARM_SCRIPT_CONTENTS = """\
import bpy

class CameraShakeInstance(bpy.types.PropertyGroup):
    # Don't include the shake type in this stand-in version of the class, as it's not necessary
    # for the shakes to animate (only for managing the shakes), and it would require including
    # a bunch more cruft in this script.
    #
    # shake_type: bpy.props.EnumProperty(
    #     name = "Shake Type",
    #     items = [(id, SHAKE_LIST[id][0], "") for id in SHAKE_LIST.keys()],
    #     options = set(), # Not animatable.
    #     override = set(), # Not library overridable.
    #     update = on_shake_type_update,
    # )

    influence: bpy.props.FloatProperty(
        name="Influence",
        description="How much the camera shake affects the camera",
        default=1.0,
        min=0.0, max={influence_max},
        soft_min=0.0, soft_max=1.0,
    )
    scale: bpy.props.FloatProperty(
        name="Scale",
        description="The scale of the shake's location component",
        default=1.0,
        min=0.0, max={scale_max},
        soft_min=0.0, soft_max=2.0,
    )
    use_manual_timing: bpy.props.BoolProperty(
        name="Manual Timing",
        description="Manually animate the progression of time through the camera shake animation",
        default=False,
    )
    time: bpy.props.FloatProperty(
        name="Time",
        description="Current time (in frame number) of the shake animation",
        default=0.0,
        precision=1,
        step=100.0,
    )
    speed: bpy.props.FloatProperty(
        name="Speed",
        description="Multiplier for how fast the shake animation plays",
        default=1.0,
        soft_min=0.0, soft_max=4.0,
        options = set(), # Not animatable.
    )
    offset: bpy.props.FloatProperty(
        name="Frame Offset",
        description="How many frames to offset the shake animation",
        default=0.0,
        precision=1,
        step=100.0,
    )
    use_loop: bpy.props.BoolProperty(
        name="Loop",
        default=False,
        options=set(),
    )
    loop_start: bpy.props.IntProperty(
        name="Loop Start",
        default=1,
        min=0,
        options=set(),
    )
    loop_end: bpy.props.IntProperty(
        name="Loop End",
        default=120,
        min=1,
        options=set(),
    )
    loop_blend_auto: bpy.props.BoolProperty(
        name="Auto Blend",
        default=True,
        options=set(),
    )
    loop_blend_frames: bpy.props.IntProperty(
        name="Blend Frames",
        default=24,
        min=1,
        options=set(),
    )
    loop_easing: bpy.props.EnumProperty(
        name="Easing",
        items=[
            ('LINEAR', "Linear", ""),
            ('SMOOTH', "Smooth", ""),
            ('EASE_IN', "Ease In", ""),
            ('EASE_OUT', "Ease Out", ""),
        ],
        default='SMOOTH',
        options=set(),
    )


def _camera_shakify_loop_eval(frame, frame_offset, speed, K,
                               loop_start, loop_end):
    L = max(loop_end - loop_start, 2.0)
    timeline_f = (-frame_offset + frame) - loop_start
    cycle_pos = timeline_f % L
    return (cycle_pos * speed * K) % 1.0


def _camera_shakify_loop_target_eval(frame, frame_offset, speed, K,
                                      loop_start, loop_end):
    L = max(loop_end - loop_start, 2.0)
    D = L * speed * K
    E = D - round(D)
    timeline_f = (-frame_offset + frame) - loop_start
    cycle_pos = timeline_f % L
    return (cycle_pos * speed * K - E) % 1.0


def _camera_shakify_loop_fade(frame, frame_offset,
                               loop_start, loop_end, blend_frames, easing_type):
    L = max(loop_end - loop_start, 2.0)
    B = blend_frames
    if B <= 0:
        B = max(6.0, L * 0.2)
    B = min(B, L * 0.9)
    B = max(B, 1.0)
    timeline_f = (-frame_offset + frame) - loop_start
    cycle_pos = timeline_f % L
    blend_start = L - B
    if cycle_pos < blend_start:
        return 1.0
    else:
        t = (cycle_pos - blend_start) / B
        t = max(0.0, min(1.0, t))
        easing = int(easing_type)
        if easing == 1:
            t = t * t * (3.0 - 2.0 * t)
        elif easing == 2:
            t = t * t
        elif easing == 3:
            t = 1.0 - (1.0 - t) * (1.0 - t)
        return 1.0 - t


if __name__ == "__main__":
    # Only register the property if it doesn't already exist.  This is to guard against replacing
    # the property with the stand-in class when the real one from the addon already exists.
    if not hasattr(bpy.types.Object, "camera_shakes"):
        bpy.utils.register_class(CameraShakeInstance)
        bpy.types.Object.camera_shakes = bpy.props.CollectionProperty(type=CameraShakeInstance)

    # Register the driver functions for looped shakes.
    if "camera_shakify_loop_eval" not in bpy.app.driver_namespace:
        bpy.app.driver_namespace["camera_shakify_loop_eval"] = _camera_shakify_loop_eval
    if "camera_shakify_loop_target_eval" not in bpy.app.driver_namespace:
        bpy.app.driver_namespace["camera_shakify_loop_target_eval"] = _camera_shakify_loop_target_eval
    if "camera_shakify_loop_fade" not in bpy.app.driver_namespace:
        bpy.app.driver_namespace["camera_shakify_loop_fade"] = _camera_shakify_loop_fade
"""


def ensure_farm_script(influence_max, scale_max):
    # Get existing script if it exists, or create it otherwise.
    if FARM_SCRIPT_NAME in bpy.data.texts:
        script = bpy.data.texts[FARM_SCRIPT_NAME]
    else:
        script = bpy.data.texts.new(FARM_SCRIPT_NAME)

    script.clear()
    script.write(FARM_SCRIPT_CONTENTS.format(influence_max = influence_max, scale_max = scale_max))

    # Make sure it doesn't get garbage collected.
    script.use_fake_user = True

    # Mark for auto-execute on file load.
    script.use_module = True
