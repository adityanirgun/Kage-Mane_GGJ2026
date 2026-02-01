import pyglet
from pyglet.window import mouse, key

class Window(pyglet.window.Window):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        print('Window created')
    def on_key_press(self, KEY, MOD):
        print(KEY)
        if KEY == 65307:
            pyglet.app.exit()
        if KEY:
            t = music_player.time
            input_events.append(("key", KEY, t))
            print(f"KEY {KEY} @ {t:.4f}s")
    def on_mouse_press(self,x,y,button, modifiers):
        if button == 1:
            print('click')

            t = music_player.time
            input_events.append(("mouse", button, t))
            print(f"MOUSE {button} @ {t:.4f}s")
    def judge(self,input_time, beat_time):
        delta = abs(input_time - beat_time)
        for name, window in HIT_WINDOWS.items():
            if delta <= window:
                return name, delta
        return "miss", delta


if __name__ == '__main__':
    pyglet.resource.path = ['resource/media']
     # if getattr(sys, 'frozen', False):
    #     base_path = sys._MEIPASS
    # else:
    #     base_path = os.path.dirname(__file__)

    # pyglet.resource.path = [
    #     os.path.join(base_path, "resources", "media"),
    # ]

    pyglet.resource.reindex()
    clock = pyglet.clock
    window = Window(style=pyglet.window.Window.WINDOW_STYLE_BORDERLESS, vsync=False)
    window.set_fullscreen(True)
    print(window.event_types)
    mousebuttons = mouse.MouseStateHandler()
    keys = key.KeyStateHandler()
    #window.push_handlers(
    #    on_mouse_press=on_mouse_press,
    #    on_key_press=on_key_press)
    music_player = pyglet.media.Player()
    music = pyglet.resource.media("audio1.mp3")
    music_player.queue(music)
    setattr(music_player,'loop',True)

    music_player.play()
    input_events = []
    beat_times = [
        1,
        2,
        3,
        4,
        5,
    ]
    HIT_WINDOWS = {
        "perfect": 0.20,
        "good":    0.40,
        "ok":      0.60,
    }
    def tick(dt):
        t_audio = music_player.time
        #print(t_audio)
        now = music_player.time

        # process queued inputs
        while input_events:
            print('test')
            event_type, data, t_input = input_events.pop(0)

            # find nearest beat
            nearest = min(beat_times, key=lambda b: abs(b - t_input))
            result, error = window.judge(t_input, nearest)

            print(f"{result.upper()}  error={error*1000:.1f}ms")

        pass
    clock.schedule_interval(tick, 1/60)


    #clock.schedule_interval(tick, 0.001)
    window.push_handlers(mousebuttons)
    window.push_handlers(keys)

    print('app will run')
    pyglet.app.run()
    print('app ran')

