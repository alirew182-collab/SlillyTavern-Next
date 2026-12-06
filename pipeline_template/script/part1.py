# Example scene. scene(id, title, ambience, music); L(speaker, text, emotion, sfx, visual)
# ambience: fire interior_day interior_dawn garden_day hall snow casino street_night city_rain rain_room train (default: night interior)
# music: tension_pulse dark_pad light_ostinato investigation climax resolve endscreen
scene("s01_hook", "Cold open", "city_rain", "dark_pad")
L("Narrator", "Every story starts somewhere. This one starts tonight.", "quiet", ["wind"])
L("Hero", "Okay. Okay. I can do this. Probably.", "nervous")
L("System", "New quest available. Accept?", "cold", ["ui_tick"])
