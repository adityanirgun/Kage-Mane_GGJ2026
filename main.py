import pyglet
from pyglet.window import mouse, key

class Window(pyglet.window.Window):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        print('Window created')
        self.game_state = 0
        self.ui_text= ""
    def on_key_press(self, KEY, MOD):
        print(KEY)
        if KEY == 65307:
            pyglet.app.exit()
        if KEY and self.game_state == 1:
            t = music_player.time
            input_events.append(("key", KEY, t))
            print(f"KEY {KEY} @ {t:.4f}s")
    def on_mouse_press(self,x,y,button, modifiers):
        if button == 1 and self.game_state != 0:
            print('click')

            t = music_player.time
            input_events.append(("mouse", button, t))
            print(f"MOUSE {button} @ {t:.4f}s")
        if button == 1 and self.game_state == 0:
            #start game and change game state to 1 and stop music
            music_player.pause()
            music_player.delete()
            self.game_state = 1
            music = pyglet.resource.media("Kabuki_Dance.mp3")
            music_player.queue(music)
            setattr(music_player,'loop',False)
            music_player.play()
    def judge(self,input_time, beat_time):
        delta = abs(input_time - beat_time)
        for name, window in HIT_WINDOWS.items():
            if delta <= window:
                self.ui_text = name + str(delta)
                return name, delta
        self.ui_text = "MISS" + str(delta)
        return "miss", delta
        
    def start_menu(self):
        menu_pic= pyglet.image.load('resource/media/Kagemane_Cover.jpg')
        menu_music = pyglet.resource.media("Kagemane_TitleThemeLoop.mp3")
        music_player.queue(menu_music)
        setattr(music_player,'loop',False)
        music_player.play()
    def on_draw(self):
        if self.game_state == 0:
            window.clear()
            menu_pic= pyglet.image.load('resource/media/Kagemane_Cover.jpg')
            menu_pic.blit(window.width // 2 - menu_pic.width // 2, window.height // 2 - menu_pic.height // 2)
        if self.game_state == 1:
            window.clear()
            bkgd_pic = pyglet.image.load('resource/media/Stage_(Pattern).jpg')
            bkgd_pic.blit(window.width // 2 - bkgd_pic.width // 2, window.height // 2 - bkgd_pic.height // 2)
            center_in_window_width = (window.width - window.width) // 2
            menu_label = pyglet.text.Label(self.ui_text,
                font_name='Sekaiwo-Regular',
                font_size=34,
                x= center_in_window_width + 2, y= (window.height - window.height) // 2,
                color=(0, 0, 0, 255))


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
    window.set_fullscreen(False)
    print(window.event_types)
    mousebuttons = mouse.MouseStateHandler()
    keys = key.KeyStateHandler()
    #window.push_handlers(
    #    on_mouse_press=on_mouse_press,
    #    on_key_press=on_key_press)
    music_player = pyglet.media.Player()
    if window.game_state == 0:
        #main menu
        window.start_menu()

    #music = pyglet.resource.media("Kabuki_Dance.mp3")
    #music_player.queue(music)
    #setattr(music_player,'loop',False)

    #music_player.play()
    pyglet.resource.add_font('Sekaiwo-Regular.ttf')
    pyglet.font.load('Sekaiwo-Regular')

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
        if window.game_state == 1:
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

