# Introduction and Help

Hey Kage-Mane Devs! This program was written in python's pyglet game library so once you have python installed you can navigate to this parent directory and run >python main.py and the game should start.

this game can be packaged into an exe with PyInstaller to run on any windows PC. its a pretty easy process, steps can be followed online. issues ive had with it have included not being able to access resource files which were fixed by added the code I included in main.py (commented out) starting with 'if getattr'.

# Dev'ing and Adding Assets

Right now, theres a placeholder song playing, found in resource/media called 'audio1.mp3'

to include your own song, simply add your audio file to the same resource/media folder

and in main.py line 53, which looks like 'music = pyglet.resource.media("audio1.mp3")' replace the filename 'audio1.mp3' with the filename for your own track.

now heres the important part:

uncomment line 73 '#print(t_audio)

and when you run the game, the terminal window should output audio clock time at every tick (1/60 sec but can be changed with line 88)

you have to take note with what timestamp shows up when the audio que for when you want the user to press a certain button comes up. then use those values to replace the contents of the array beat_times located at line 59. and thats it.

I'm working on Title Screen and adding images and animations. If you guys have animations, export them as mp4's for the time being and ill look into adding them. if its an mp4 that starts exactly when the audio track needs to start and stays synced, thats ideal. then we can just play the visuals start to finish with the audio and game timing matches the audio which in turn matches the visual. but thats just a theory.

