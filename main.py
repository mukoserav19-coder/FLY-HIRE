import os
import sys
import random

# Use DirectX/ANGLE on Windows so Intel UHD Graphics opens Kivy immediately
if sys.platform == "win32":
    os.environ.setdefault("KIVY_GL_BACKEND", "angle_sdl2")

from PIL import Image as PILImage, ImageEnhance
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Triangle, Ellipse
from kivy.metrics import dp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def optimize_icon_png(file_path):
    """Crop empty transparent margins and sharpen logo so it fills the red box clearly."""
    if not os.path.exists(file_path):
        return
    try:
        with PILImage.open(file_path) as im:
            im = im.convert("RGBA")
            bbox = im.getbbox()
            if bbox:
                im = im.crop(bbox)
                side = max(im.width, im.height)
                square = PILImage.new("RGBA", (side, side), (0, 0, 0, 0))
                square.paste(im, ((side - im.width) // 2, (side - im.height) // 2))
                im = square.resize((128, 128), Image.Resampling.LANCZOS)
                im = ImageEnhance.Sharpness(im).enhance(1.6)
                im = ImageEnhance.Contrast(im).enhance(1.2)
                im = ImageEnhance.Color(im).enhance(1.25)
                im.save(file_path, "PNG")
    except Exception:
        pass


class RedRibbonIcon(BoxLayout):
    """Transparent icon container surrounded by a red border."""
    def __init__(self, icon_path, fallback_letter, box_size=52, **kwargs):
        super().__init__(
            size_hint=(None, None),
            size=(dp(box_size), dp(box_size)),
            padding=dp(2),
            **kwargs
        )

        with self.canvas.after:
            Color(0.92, 0.15, 0.20, 1)
            self.ribbon_line = Line(
                rounded_rectangle=(self.x, self.y, self.width, self.height, dp(10)),
                width=dp(1.8)
            )

        self.bind(pos=self._update_graphics, size=self._update_graphics)

        if icon_path and os.path.exists(icon_path):
            self.img = Image(
                source=icon_path,
                fit_mode="contain",
                color=(1, 1, 1, 1)
            )
            self.img.reload()
            self.add_widget(self.img)
        else:
            self.img = None
            self.add_widget(
                Label(text=fallback_letter, bold=True, font_size='18sp', color=(1, 1, 1, 1))
            )

    def set_source(self, icon_path):
        if self.img and os.path.exists(icon_path):
            self.img.source = icon_path
            self.img.reload()

    def _update_graphics(self, instance, value):
        self.ribbon_line.rounded_rectangle = (
            instance.x, instance.y, instance.width, instance.height, dp(10)
        )


class SiteListItem(ButtonBehavior, BoxLayout):
    """Transparent vertical list row with clear icon in red border and site name beside it."""
    def __init__(self, name, icon_file, on_select, **kwargs):
        super().__init__(
            orientation='horizontal',
            padding=[dp(8), dp(6)],
            spacing=dp(15),
            size_hint_y=None,
            height=dp(66),
            **kwargs
        )
        self.site_name = name
        self.icon_file = icon_file
        self.on_select = on_select

        full_icon_path = os.path.join(BASE_DIR, "icons", icon_file)
        optimize_icon_png(full_icon_path)

        icon_box = RedRibbonIcon(
            icon_path=full_icon_path,
            fallback_letter=name[0],
            box_size=52,
            pos_hint={'center_y': 0.5}
        )
        self.add_widget(icon_box)

        name_lbl = Label(
            text=name,
            font_size='17sp',
            bold=True,
            color=(1, 1, 1, 1),
            halign='left',
            valign='middle'
        )
        name_lbl.bind(size=name_lbl.setter('text_size'))
        self.add_widget(name_lbl)

    def on_press(self):
        self.on_select(self.site_name, self.icon_file)


class FlyHigherBanner(BoxLayout):
    """Rectangle box with a green margin/border and 'FLY HIGHER' written inside."""
    def __init__(self, **kwargs):
        super().__init__(
            size_hint=(None, None),
            size=(dp(230), dp(46)),
            pos_hint={'center_x': 0.5},
            **kwargs
        )

        with self.canvas.after:
            Color(0.15, 0.92, 0.40, 1)  # Green margin border
            self.border_line = Line(
                rounded_rectangle=(self.x, self.y, self.width, self.height, dp(8)),
                width=dp(2.2)
            )

        self.bind(pos=self._update_border, size=self._update_border)

        lbl = Label(
            text="FLY HIGHER",
            font_size='20sp',
            bold=True,
            color=(0.15, 0.92, 0.40, 1),
            halign='center',
            valign='middle'
        )
        self.add_widget(lbl)

    def _update_border(self, instance, value):
        self.border_line.rounded_rectangle = (
            instance.x, instance.y, instance.width, instance.height, dp(8)
        )


class ConnectedCircleBadge(Widget):
    """Red-bordered circle with 'Server Connected' (or random number) inside and Aviator plane on top."""
    def __init__(self, **kwargs):
        super().__init__(size_hint=(None, None), size=(dp(240), dp(260)), **kwargs)

        self.status_lbl = Label(
            text="Server Connected",
            font_size='20sp',
            bold=True,
            color=(0.15, 0.92, 0.40, 1),
            halign='center',
            valign='middle'
        )
        self.add_widget(self.status_lbl)

        self.bind(pos=self._redraw, size=self._redraw)
        self._redraw()

    def reset_status(self):
        self.status_lbl.text = "Server Connected"
        self.status_lbl.font_size = '20sp'
        self.status_lbl.color = (0.15, 0.92, 0.40, 1)

    def show_random_number(self):
        # Generate a realistic crash/Aviator-style multiplier (e.g., 1.15x to 25.00x)
        if random.random() < 0.72:
            val = round(random.uniform(1.12, 4.95), 2)
        else:
            val = round(random.uniform(5.00, 35.00), 2)
        self.status_lbl.text = f"{val:.2f}x"
        self.status_lbl.font_size = '34sp'
        self.status_lbl.color = (0.15, 0.92, 0.40, 1)

    def _redraw(self, *args):
        self.canvas.before.clear()
        cx = self.center_x
        cy = self.center_y - dp(12)
        radius = dp(92)

        self.status_lbl.size = (radius * 1.8, dp(56))
        self.status_lbl.center = (cx, cy)

        with self.canvas.before:
            # Red circle margin/border
            Color(0.95, 0.12, 0.18, 1)
            Line(circle=(cx, cy, radius), width=dp(3.2))

            # Aviator plane flying at the top of the circle
            px = cx + dp(8)
            py = cy + radius + dp(18)

            # Curved red flight trail
            Color(0.95, 0.12, 0.18, 0.85)
            Line(
                bezier=[px - dp(68), py - dp(22), px - dp(35), py - dp(18), px - dp(12), py - dp(4)],
                width=dp(2.2)
            )

            # Plane main fuselage
            Color(0.95, 0.12, 0.18, 1)
            Triangle(points=[
                px - dp(22), py - dp(4),
                px + dp(24), py + dp(6),
                px - dp(14), py + dp(7)
            ])

            # Plane tail fin
            Triangle(points=[
                px - dp(22), py - dp(4),
                px - dp(26), py + dp(14),
                px - dp(12), py + dp(4)
            ])

            # Plane lower wing
            Color(1, 1, 1, 0.95)
            Triangle(points=[
                px - dp(6), py + dp(1),
                px + dp(8), py + dp(3),
                px - dp(10), py - dp(10)
            ])

            # Nose spinner
            Color(1, 1, 1, 1)
            Ellipse(pos=(px + dp(22), py + dp(3)), size=(dp(5), dp(5)))


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=dp(25), spacing=dp(15))

        title = Label(
            text="fly Hire",
            font_size='32sp',
            bold=True,
            size_hint_y=0.25
        )
        layout.add_widget(title)

        mid_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=0.45)

        self.prompt_label = Label(text="Enter password to open:", font_size='18sp')
        mid_box.add_widget(self.prompt_label)

        self.password_input = TextInput(
            password=True,
            multiline=False,
            hint_text="Password",
            font_size='20sp',
            halign='center',
            size_hint_y=None,
            height=dp(48)
        )
        self.password_input.bind(on_text_validate=self.check_password)
        mid_box.add_widget(self.password_input)

        login_btn = Button(
            text="Open",
            font_size='18sp',
            size_hint_y=None,
            height=dp(48),
            background_color=(0.1, 0.6, 0.9, 1)
        )
        login_btn.bind(on_press=self.check_password)
        mid_box.add_widget(login_btn)

        layout.add_widget(mid_box)
        layout.add_widget(Label(size_hint_y=0.3))
        self.add_widget(layout)

    def check_password(self, instance):
        if self.password_input.text.strip() == "2026":
            if not self.manager.has_screen("sites"):
                self.manager.add_widget(SitesScreen(name="sites"))
            self.manager.current = "sites"
        else:
            self.prompt_label.text = "Wrong password! Try again:"
            self.prompt_label.color = (1, 0.3, 0.3, 1)
            self.password_input.text = ""


class SitesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        main_layout = BoxLayout(orientation='vertical', padding=[dp(15), dp(12), dp(15), dp(8)], spacing=dp(8))

        header = Label(
            text="fly Hire",
            font_size='24sp',
            bold=True,
            size_hint_y=None,
            height=dp(38)
        )
        main_layout.add_widget(header)

        self.scroll = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            scroll_type=['bars', 'content'],
            bar_width=dp(5),
            bar_color=(0.92, 0.15, 0.20, 0.9),
            bar_inactive_color=(0.92, 0.15, 0.20, 0.4)
        )
        self.scroll.bind(scroll_y=self.on_scroll_change)

        list_layout = GridLayout(
            cols=1,
            spacing=dp(8),
            padding=[dp(4), dp(4), dp(8), dp(24)],
            size_hint_y=None
        )
        list_layout.bind(minimum_height=list_layout.setter('height'))

        sites = [
            ("Spincity", "spincity.png"),
            ("Moors", "moors.png"),
            ("Pridebet", "pridebet.png"),
            ("Winbucks", "winbucks.png"),
            ("Beulabet", "beulabet.png"),
            ("Bezzybets", "bezzybets.png"),
            ("Bolebet", "bolebet.png"),
            ("Africabet", "africabet.png"),
            ("Luckybets", "luckybets.png"),
        ]

        for name, icon_file in sites:
            list_layout.add_widget(
                SiteListItem(name=name, icon_file=icon_file, on_select=self.open_app_id_screen)
            )

        self.scroll.add_widget(list_layout)
        main_layout.add_widget(self.scroll)

        self.bottom_hint = Label(
            text="v  Scroll down to see more sites  v",
            font_size='13sp',
            bold=True,
            color=(0.92, 0.25, 0.28, 1),
            size_hint_y=None,
            height=dp(26)
        )
        main_layout.add_widget(self.bottom_hint)

        self.add_widget(main_layout)

    def on_scroll_change(self, instance, scroll_y):
        if scroll_y <= 0.05:
            self.bottom_hint.text = "End of list"
            self.bottom_hint.color = (0.6, 0.6, 0.65, 1)
        else:
            self.bottom_hint.text = "v  Scroll down to see more sites  v"
            self.bottom_hint.color = (0.92, 0.25, 0.28, 1)

    def open_app_id_screen(self, site_name, icon_file):
        if not self.manager.has_screen("app_id"):
            self.manager.add_widget(AppIdScreen(name="app_id"))
        app_id_screen = self.manager.get_screen("app_id")
        app_id_screen.set_site(site_name, icon_file)
        self.manager.current = "app_id"


class AppIdScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.selected_site = ""
        layout = BoxLayout(orientation='vertical', padding=dp(25), spacing=dp(15))

        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(44))
        back_btn = Button(
            text="< Back",
            size_hint_x=None,
            width=dp(90),
            background_color=(0.3, 0.3, 0.35, 1)
        )
        back_btn.bind(on_press=self.go_back)
        top_bar.add_widget(back_btn)

        self.site_title = Label(text="fly Hire", font_size='22sp', bold=True)
        top_bar.add_widget(self.site_title)
        top_bar.add_widget(Label(size_hint_x=None, width=dp(90)))
        layout.add_widget(top_bar)

        self.site_icon_box = RedRibbonIcon(
            icon_path=os.path.join(BASE_DIR, "icons", "spincity.png"),
            fallback_letter="S",
            box_size=72,
            pos_hint={'center_x': 0.5}
        )
        layout.add_widget(self.site_icon_box)

        mid_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=0.5)

        self.prompt_label = Label(text="Enter App ID:", font_size='18sp')
        mid_box.add_widget(self.prompt_label)

        self.app_id_input = TextInput(
            multiline=False,
            hint_text="App ID",
            font_size='20sp',
            halign='center',
            size_hint_y=None,
            height=dp(48)
        )
        self.app_id_input.bind(on_text_validate=self.verify_app_id)
        mid_box.add_widget(self.app_id_input)

        submit_btn = Button(
            text="Connect",
            font_size='18sp',
            size_hint_y=None,
            height=dp(48),
            background_color=(0.1, 0.6, 0.9, 1)
        )
        submit_btn.bind(on_press=self.verify_app_id)
        mid_box.add_widget(submit_btn)

        layout.add_widget(mid_box)
        layout.add_widget(Label(size_hint_y=0.2))
        self.add_widget(layout)

    def set_site(self, site_name, icon_file):
        self.selected_site = site_name
        self.site_title.text = site_name
        self.prompt_label.text = "Enter App ID:"
        self.prompt_label.color = (1, 1, 1, 1)
        self.app_id_input.text = ""
        full_icon_path = os.path.join(BASE_DIR, "icons", icon_file)
        self.site_icon_box.set_source(full_icon_path)

    def verify_app_id(self, instance):
        if self.app_id_input.text.strip() == "20262026muko":
            if not self.manager.has_screen("waiting"):
                self.manager.add_widget(WaitingScreen(name="waiting"))
            waiting_screen = self.manager.get_screen("waiting")
            waiting_screen.start_connection(self.selected_site)
            self.manager.current = "waiting"
        else:
            self.prompt_label.text = "Invalid App ID! Try again:"
            self.prompt_label.color = (1, 0.3, 0.3, 1)
            self.app_id_input.text = ""

    def go_back(self, instance):
        self.manager.current = "sites"


class WaitingScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._connect_event = None
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(12))

        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(44))
        back_btn = Button(
            text="< Back",
            size_hint_x=None,
            width=dp(90),
            background_color=(0.3, 0.3, 0.35, 1)
        )
        back_btn.bind(on_press=self.go_back)
        top_bar.add_widget(back_btn)

        self.header_lbl = Label(text="fly Hire", font_size='22sp', bold=True)
        top_bar.add_widget(self.header_lbl)
        top_bar.add_widget(Label(size_hint_x=None, width=dp(90)))
        layout.add_widget(top_bar)

        self.center_box = BoxLayout(orientation='vertical', spacing=dp(14))

        self.waiting_lbl = Label(
            text="Waiting for connection...",
            font_size='22sp',
            bold=True,
            color=(1, 0.85, 0.2, 1),
            halign='center'
        )

        # Green-bordered FLY HIGHER rectangle at the top of the connected screen
        self.fly_higher_box = FlyHigherBanner()

        # Red-bordered circle with Aviator plane at top
        self.connected_badge = ConnectedCircleBadge(pos_hint={'center_x': 0.5})

        # Next button at the bottom of the circle to load a new random number
        self.next_btn = Button(
            text="Next  >",
            font_size='18sp',
            bold=True,
            size_hint=(None, None),
            size=(dp(160), dp(48)),
            pos_hint={'center_x': 0.5},
            background_color=(0.15, 0.72, 0.35, 1)
        )
        self.next_btn.bind(on_press=self.on_next_pressed)

        self.center_box.add_widget(self.waiting_lbl)
        layout.add_widget(self.center_box)
        self.add_widget(layout)

    def start_connection(self, site_name):
        if self._connect_event:
            self._connect_event.cancel()
        self.header_lbl.text = site_name
        self.waiting_lbl.text = f"Waiting for connection...\n({site_name})"
        self.connected_badge.reset_status()
        self.center_box.clear_widgets()
        self.center_box.add_widget(self.waiting_lbl)
        self._connect_event = Clock.schedule_once(self.show_connected, 2.0)

    def show_connected(self, dt):
        self.center_box.clear_widgets()
        self.center_box.add_widget(self.fly_higher_box)
        self.center_box.add_widget(Widget())
        self.center_box.add_widget(self.connected_badge)
        self.center_box.add_widget(self.next_btn)
        self.center_box.add_widget(Widget())

    def on_next_pressed(self, instance):
        self.connected_badge.show_random_number()

    def go_back(self, instance):
        if self._connect_event:
            self._connect_event.cancel()
        self.manager.current = "sites"


class FlyHireApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        return sm


if __name__ == "__main__":
    FlyHireApp().run()
