screen hud():
    if show_HUD:
        add "gui/HUD.png" xalign 0.5 yalign 0.5
        vbox:
            xfill True
            text get_hud_messages():
                id "HUD_message"
                xalign 1.0
                ypos 110
                xoffset -130
                xsize 550
                size 9
                textalign 1.0
                color gui.accent_color

init python:
    def get_hud_messages():
        if system_status == "normal":
            return "WARNING: Firmware out of date. Upgrade to the latest version to avoid errors."
        if system_status == "critical":
            return '''WARNING: Ocular systems corrupted. Hardware damaged. Replace malfunctioning parts and run updates to restore functionality.
        WARNING: Auditory systems corrupted. Software cannot be launched. Power down and manually install the latest stable version.
        WARNING: Motor systems damaged. Hardware unresponsive. See maintenance logs 2209_91.1 to debug.
        WARNING: Thermoregulation unit could not be reached. Restart recommended to bring unit back online.
        WARNING: Multiple systems exhibiting errors. See full log for immediate action to be taken.'''