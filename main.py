import os
import sys
import random
import webbrowser

# Use DirectX/ANGLE on Windows so Intel UHD Graphics opens Kivy immediately
if sys.platform == "win32":
    os.environ.setdefault("KIVY_GL_BACKEND", "angle_sdl2")

from PIL import Image as PILImage, ImageDraw, ImageFont, ImageEnhance, ImageChops
from kivy.app import App
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.widget import Widget
from kivy.graphics import Color, Line, Rectangle, RoundedRectangle, Ellipse
from kivy.metrics import dp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Bold vivid crimson red for all AVIATOR V15 PRO headers
AVIATOR_BOLD_RED = (1.0, 0.08, 0.14, 1.0)

def generate_crisp_moors_icon(file_path):
    """Create a pure, dark clear royal-blue MWOS (Moors) icon with crisp white lettering."""
    try:
        size = 192
        img = PILImage.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        draw.rounded_rectangle(
            [6, 6, size - 6, size - 6],
            radius=34,
            fill=(6, 36, 138, 255)
        )

        font_lg = None
        font_sm = None
        for font_path in [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
        ]:
            if os.path.exists(font_path):
                font_lg = ImageFont.truetype(font_path, 52)
                font_sm = ImageFont.truetype(font_path, 22)
                break

        draw.text((size // 2, 76), "MWOS", fill=(255, 255, 255, 255), font=font_lg, anchor="mm")
        draw.text((size // 2, 136), "MOORS", fill=(255, 255, 255, 255), font=font_sm, anchor="mm")
        img.save(file_path, "PNG")
    except Exception:
        pass

def prepare_spribe_splash(file_path):
    """Crop away the entire white canvas around the top-left black SPRIBE box and boost contrast."""
    if not os.path.exists(file_path):
        return
    try:
        with PILImage.open(file_path) as im:
            im = im.convert("RGB")
            white_bg = PILImage.new("RGB", im.size, (255, 255, 255))
            diff = ImageChops.difference(im, white_bg)
            diff = diff.point(lambda p: 255 if p > 25 else 0)
            bbox = diff.getbbox()
            if bbox:
                im = im.crop(bbox)
            im = ImageEnhance.Contrast(im).enhance(1.5)
            im = ImageEnhance.Sharpness(im).enhance(2.0)
            im.save(file_path, "PNG")
    except Exception:
        pass

def enhance_plane_image(file_path):
    """Boost red color saturation, contrast, and sharpness on the Aviator plane image."""
    if not os.path.exists(file_path):
        return
    try:
        with PILImage.open(file_path) as im:
            im = im.convert("RGBA")
            im = ImageEnhance.Color(im).enhance(1.55)
            im = ImageEnhance.Contrast(im).enhance(1.3)
            im = ImageEnhance.Brightness(im).enhance(1.12)
            im = ImageEnhance.Sharpness(im).enhance(1.8)
            im.save(file_path, "PNG")
    except Exception:
        pass

def optimize_icon_png(file_path):
    """Crop empty margins and boost boldness/clarity of each betting site icon."""
    if not os.path.exists(file_path):
        return
    if os.path.basename(file_path).lower() == "moors.png":
        generate_crisp_moors_icon(file_path)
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
                im = square.resize((192, 192), PILImage.Resampling.LANCZOS)

                pixels = im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()
                bold_pixels = []
                for r, g, b, a in pixels:
                    if a > 35:
                        new_a = min(255, int(a * 1.45))
                        bold_pixels.append((r, g, b, new_a))
                    else:
                        bold_pixels.append((r, g, b, 0))
                im.putdata(bold_pixels)

                im = ImageEnhance.Sharpness(im).enhance(2.2)
                im = ImageEnhance.Contrast(im).enhance(1.45)
                im = ImageEnhance.Color(im).enhance(1.45)
                im.save(file_path, "PNG")
    except Exception:
        pass

class TelegramFooter(ButtonBehavior, BoxLayout):
    """Clickable Telegram link bar placed at the bottom of every page."""
    def __init__(self, **kwargs):
        super().__init__(
            size_hint_y=None,
            height=dp(30),
            padding=[dp(8), dp(2)],
            **kwargs
        )
        lbl = Label(
            text="[b][u]t.me/ghanaleak20261[/u][/b]",
            markup=True,
            font_size='14sp',
            bold=True,
            color=(0.25, 0.72, 1.0, 1),
            halign='center',
            valign='middle'
        )
        self.add_widget(lbl)

    def on_press(self):
        webbrowser.open("https://t.me")

class CleanSiteIcon(BoxLayout):
    """Clear borderless icon container displaying each logo at bold, sharp resolution."""
    def __init__(self, icon_path, fallback_letter, box_size=60, **kwargs):
        super().__init__(
            size_hint=(None, None),
            size=(dp(box_size), dp(box_size)),
            padding=0,
            **kwargs
        )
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
                Label(text=fallback_letter, bold=True, font_size='22sp', color=(1, 1, 1, 1))
            )

    def set_source(self, icon_path):
        if self.img and os.path.exists(icon_path):
            self.img.source = icon_path
            self.img.reload()

class SiteListItem(ButtonBehavior, BoxLayout):
    """Vertical list row with a clear, bold site icon on the left and bold site name beside it."""
    def __init__(self, name, icon_file, on_select, **kwargs):
        super().__init__(
            orientation='horizontal',
            padding=[dp(10), dp(6)],
            spacing=dp(16),
            size_hint_y=None,
            height=dp(72),
            **kwargs
        )
        self.site_name = name
        self.icon_file = icon_file
        self.on_select = on_select

        full_icon_path = os.path.join(BASE_DIR, "icons", icon_file)
        optimize_icon_png(full_icon_path)

        icon_box = CleanSiteIcon(
            icon_path=full_icon_path,
            fallback_letter=name[0],
            box_size=60,
            pos_hint={'center_y': 0.5}
        )
        self.add_widget(icon_box)

        name_lbl = Label(
            text=f"[b]{name}[/b]",
            markup=True,
            font_size='19sp',
            bold=True,
            color=(1, 1, 1, 1),
            halign='left',
            valign='middle'
        )
        name_lbl.bind(size=name_lbl.setter('text_size'))
        self.add_widget(name_lbl)

    def on_press(self):
        self.on_select(self.site_name, self.icon_file)

class RopeRedDots(Widget):
    """Sequential bold red dots: one pops in big, shrinks big -> medium -> small, and hides as the next appears."""
    def __init__(self, **kwargs):
        super().__init__(
            size_hint=(None, None),
            size=(dp(120), dp(28)),
            **kwargs
        )
        self._head = 0
        self._event = None
        self.bind(pos=self._redraw, size=self._redraw)
        self._redraw()

    def start(self):
        self.stop()
        self._head = 0
        self._redraw()
        self._event = Clock.schedule_interval(self._tick, 0.90)

    def stop(self):
        if self._event:
            self._event.cancel()
            self._event = None

    def _tick(self, dt):
        self._head = (self._head + 1) % 5
        self._redraw()

    def _redraw(self, *args):
        self.canvas.clear()
        num_slots = 5
        spacing = dp(18)
        start_x = self.center_x - ((num_slots - 1) * spacing) / 2.0
        base_y = self.center_y

        with self.canvas:
            for i in range(num_slots):
                # Distance behind the leading dot (0 = newest big dot, 1 = medium, 2 = small, 3..4 = hidden)
                age = (self._head - i) % num_slots
                if age == 0:
                    dot_d = dp(11.5)   # Big bold red leading dot popping in
                    lift_y = dp(4.0)
                    alpha = 1.0
                elif age == 1:
                    dot_d = dp(7.6)    # Shrinking to medium
                    lift_y = dp(1.5)
                    alpha = 0.85
                elif age == 2:
                    dot_d = dp(4.2)    # Shrinking to small right before hiding
                    lift_y = 0.0
                    alpha = 0.65
                else:
                    # Hidden behind the scene while the new dot pops up ahead
                    continue

                Color(1.0, 0.06, 0.14, alpha)
                cx = start_x + (i * spacing)
                cy = base_y + lift_y
                Ellipse(
                    pos=(cx - dot_d / 2.0, cy - dot_d / 2.0),
                    size=(dot_d, dot_d)
                )

class SpribeLoadingScreen(Screen):
    """Full-screen pitch-black Spribe loading screen with 'powered by spribe', S SPRIBE, and sequential red dots."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.next_site = ""
        self.next_icon = ""
        self._timer = None
        self._bar_anim = None

        root = FloatLayout()

        with root.canvas.before:
            Color(0, 0, 0, 1)
            self.bg_rect = Rectangle(pos=root.pos, size=root.size)
        root.bind(pos=self._update_bg, size=self._update_bg)

        spribe_path = os.path.join(BASE_DIR, "icons", "spribe_splash.png")
        prepare_spribe_splash(spribe_path)

        center_stack = BoxLayout(
            orientation='vertical',
            spacing=dp(6),
            size_hint=(0.68, None),
            height=dp(135),
            pos_hint={'center_x': 0.5, 'center_y': 0.52}
        )

        # Smaller 'powered by spribe' caption directly above S SPRIBE
        powered_lbl = Label(
            text="powered by spribe",
            font_size='13sp',
            bold=True,
            color=(0.75, 0.78, 0.84, 1),
            size_hint_y=None,
            height=dp(22),
            halign='center',
            valign='middle'
        )
        center_stack.add_widget(powered_lbl)

        self.spribe_img = Image(
            source=spribe_path if os.path.exists(spribe_path) else "",
            size_hint=(0.54, None),
            height=dp(54),
            pos_hint={'center_x': 0.5},
            fit_mode="contain",
            color=(1, 1, 1, 1)
        )
        self.spribe_img.reload()
        center_stack.add_widget(self.spribe_img)

        self.red_dots = RopeRedDots(pos_hint={'center_x': 0.5})
        center_stack.add_widget(self.red_dots)

        root.add_widget(center_stack)

        overlay = BoxLayout(
            orientation='vertical',
            padding=[dp(25), dp(18), dp(25), dp(10)],
            spacing=dp(12),
            size_hint=(1, 1),
            pos_hint={'x': 0, 'y': 0}
        )

        brand_lbl = Label(
            text="[b]AVIATOR V15 PRO[/b]",
            markup=True,
            font_size='22sp',
            bold=True,
            color=AVIATOR_BOLD_RED,
            size_hint_y=None,
            height=dp(36)
        )
        overlay.add_widget(brand_lbl)
        overlay.add_widget(Widget())

        bar_track = FloatLayout(
            size_hint=(None, None),
            size=(dp(260), dp(10)),
            pos_hint={'center_x': 0.5}
        )
        with bar_track.canvas.before:
            Color(0.16, 0.16, 0.18, 1)
            self.track_bg = RoundedRectangle(pos=bar_track.pos, size=bar_track.size, radius=[dp(5)])

        self.progress_fill = Widget(size_hint=(None, 1), width=dp(12), pos_hint={'x': 0, 'y': 0})
        with self.progress_fill.canvas:
            Color(0.95, 0.12, 0.18, 1)
            self.fill_rect = RoundedRectangle(pos=self.progress_fill.pos, size=self.progress_fill.size, radius=[dp(5)])

        bar_track.bind(pos=self._update_track, size=self._update_track)
        self.progress_fill.bind(pos=self._update_fill, size=self._update_fill)
        bar_track.add_widget(self.progress_fill)
        overlay.add_widget(bar_track)

        self.loading_lbl = Label(
            text="[b]Loading game engine...[/b]",
            markup=True,
            font_size='16sp',
            bold=True,
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height=dp(30)
        )
        overlay.add_widget(self.loading_lbl)
        overlay.add_widget(TelegramFooter())

        root.add_widget(overlay)
        self.add_widget(root)

    def _update_bg(self, instance, value):
        self.bg_rect.pos = instance.pos
        self.bg_rect.size = instance.size

    def _update_track(self, instance, value):
        self.track_bg.pos = instance.pos
        self.track_bg.size = instance.size

    def _update_fill(self, instance, value):
        self.fill_rect.pos = instance.pos
        self.fill_rect.size = instance.size

    def start_loading(self, site_name, icon_file):
        self.next_site = site_name
        self.next_icon = icon_file
        self.loading_lbl.text = f"[b]Initializing {site_name}...[/b]"

        if self._timer:
            self._timer.cancel()
        if self._bar_anim:
            self._bar_anim.cancel(self.progress_fill)

        self.progress_fill.width = dp(12)
        self._bar_anim = Animation(width=dp(260), duration=4.0, t='out_quad')
        self._bar_anim.start(self.progress_fill)

        self.red_dots.start()
        self._timer = Clock.schedule_once(self._go_to_app_id, 7.7)

    def _go_to_app_id(self, dt):
        self.red_dots.stop()
        if not self.manager.has_screen("app_id"):
            self.manager.add_widget(AppIdScreen(name="app_id"))
        app_id_screen = self.manager.get_screen("app_id")
        app_id_screen.set_site(self.next_site, self.next_icon)
        self.manager.current = "app_id"

class ConnectedCircleBadge(BoxLayout):
    """Big clean red box with Spribe Aviator icon (no pink outline) + compact blue circle below."""
    def __init__(self, **kwargs):
        super().__init__(
            orientation='vertical',
            spacing=dp(18),
            size_hint=(None, None),
            size=(dp(280), dp(295)),
            **kwargs
        )

        self.red_plane_box = BoxLayout(
            size_hint=(None, None),
            size=(dp(264), dp(116)),
            padding=dp(2),
            pos_hint={'center_x': 0.5}
        )
        with self.red_plane_box.canvas.before:
            Color(0.86, 0.04, 0.10, 1)
            self.red_box_bg = RoundedRectangle(
                pos=self.red_plane_box.pos,
                size=self.red_plane_box.size,
                radius=[dp(14)]
            )
        self.red_plane_box.bind(pos=self._update_red_box, size=self._update_red_box)

        aviator_logo_path = os.path.join(BASE_DIR, "icons", "aviator_bg.png")
        enhance_plane_image(aviator_logo_path)
        if os.path.exists(aviator_logo_path):
            self.aviator_img = Image(
                source=aviator_logo_path,
                fit_mode="contain",
                color=(1, 1, 1, 1)
            )
            self.aviator_img.reload()
            self.red_plane_box.add_widget(self.aviator_img)
        else:
            self.red_plane_box.add_widget(
                Label(text="[b][i]Aviator[/i][/b]", markup=True, font_size='32sp', color=(1, 1, 1, 1))
            )

        self.add_widget(self.red_plane_box)

        self.circle_box = BoxLayout(
            size_hint=(None, None),
            size=(dp(150), dp(150)),
            pos_hint={'center_x': 0.5}
        )

        with self.circle_box.canvas.before:
            Color(0.08, 0.48, 1.0, 1)
            self.circle_line = Line(
                circle=(self.circle_box.center_x, self.circle_box.center_y, dp(69)),
                width=dp(4.0)
            )

        self.circle_box.bind(pos=self._update_circle, size=self._update_circle)

        self.status_lbl = Label(
            text="[b]Server\nConnected[/b]",
            markup=True,
            font_size='18sp',
            bold=True,
            color=(0.15, 0.92, 0.40, 1),
            halign='center',
            valign='middle'
        )
        self.circle_box.add_widget(self.status_lbl)
        self.add_widget(self.circle_box)

    def _update_red_box(self, instance, value):
        self.red_box_bg.pos = instance.pos
        self.red_box_bg.size = instance.size

    def _update_circle(self, instance, value):
        self.circle_line.circle = (instance.center_x, instance.center_y, dp(69))

    def reset_status(self):
        self.status_lbl.text = "[b]Server\nConnected[/b]"
        self.status_lbl.font_size = '18sp'
        self.status_lbl.color = (0.15, 0.92, 0.40, 1)

    def show_random_number(self):
        if random.random() < 0.72:
            val = round(random.uniform(1.12, 4.95), 2)
        else:
            val = round(random.uniform(5.00, 35.00), 2)
        self.status_lbl.text = f"[b]{val:.2f}x[/b]"
        self.status_lbl.font_size = '30sp'
        self.status_lbl.color = (0.15, 0.92, 0.40, 1)

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=[dp(25), dp(20), dp(25), dp(10)], spacing=dp(15))

        title = Label(
            text="[b]AVIATOR V15 PRO[/b]",
            markup=True,
            font_size='30sp',
            bold=True,
            color=AVIATOR_BOLD_RED,
            size_hint_y=0.22
        )
        layout.add_widget(title)

        mid_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=0.48)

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
        layout.add_widget(Widget(size_hint_y=0.25))
        layout.add_widget(TelegramFooter())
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
        main_layout = BoxLayout(orientation='vertical', padding=[dp(15), dp(12), dp(15), dp(8)], spacing=dp(6))

        header = Label(
            text="[b]AVIATOR V15 PRO[/b]",
            markup=True,
            font_size='24sp',
            bold=True,
            color=AVIATOR_BOLD_RED,
            size_hint_y=None,
            height=dp(38)
        )
        main_layout.add_widget(header)

        self.scroll = ScrollView(
            do_scroll_x=False,
            do_scroll_y=True,
            scroll_type=['bars', 'content'],
            bar_width=dp(5),
            bar_color=(0.08, 0.48, 1.0, 0.9),
            bar_inactive_color=(0.08, 0.48, 1.0, 0.4)
        )
        self.scroll.bind(scroll_y=self.on_scroll_change)

        list_layout = GridLayout(
            cols=1,
            spacing=dp(10),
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
                SiteListItem(name=name, icon_file=icon_file, on_select=self.open_loading_screen)
            )

        self.scroll.add_widget(list_layout)
        main_layout.add_widget(self.scroll)

        self.bottom_hint = Label(
            text="v  Scroll down to see more sites  v",
            font_size='12sp',
            bold=True,
            color=(0.92, 0.25, 0.28, 1),
            size_hint_y=None,
            height=dp(22)
        )
        main_layout.add_widget(self.bottom_hint)
        main_layout.add_widget(TelegramFooter())

        self.add_widget(main_layout)

    def on_scroll_change(self, instance, scroll_y):
        if scroll_y <= 0.05:
            self.bottom_hint.text = "End of list"
            self.bottom_hint.color = (0.6, 0.6, 0.65, 1)
        else:
            self.bottom_hint.text = "v  Scroll down to see more sites  v"
            self.bottom_hint.color = (0.92, 0.25, 0.28, 1)

    def open_loading_screen(self, site_name, icon_file):
        if not self.manager.has_screen("spribe_loading"):
            self.manager.add_widget(SpribeLoadingScreen(name="spribe_loading"))
        loading_screen = self.manager.get_screen("spribe_loading")
        loading_screen.start_loading(site_name, icon_file)
        self.manager.current = "spribe_loading"

class AppIdScreen(Screen):
    """App ID verification page with a vivid red Aviator plane full-screen background."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.selected_site = ""

        root = FloatLayout()

        bg_plane_path = os.path.join(BASE_DIR, "icons", "aviator_bg.png")
        enhance_plane_image(bg_plane_path)
        if os.path.exists(bg_plane_path):
            bg_img = Image(
                source=bg_plane_path,
                fit_mode="cover",
                size_hint=(1, 1),
                pos_hint={'x': 0, 'y': 0},
                color=(1, 1, 1, 0.85)
            )
            bg_img.reload()
            root.add_widget(bg_img)

        layout = BoxLayout(
            orientation='vertical',
            padding=[dp(25), dp(15), dp(25), dp(10)],
            spacing=dp(12),
            size_hint=(1, 1),
            pos_hint={'x': 0, 'y': 0}
        )

        brand_lbl = Label(
            text="[b]AVIATOR V15 PRO[/b]",
            markup=True,
            font_size='22sp',
            bold=True,
            color=AVIATOR_BOLD_RED,
            size_hint_y=None,
            height=dp(34)
        )
        layout.add_widget(brand_lbl)

        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(42))
        back_btn = Button(
            text="< Back",
            size_hint_x=None,
            width=dp(90),
            background_color=(0.2, 0.22, 0.28, 0.92)
        )
        back_btn.bind(on_press=self.go_back)
        top_bar.add_widget(back_btn)

        self.site_title = Label(text="Platform", font_size='20sp', bold=True)
        top_bar.add_widget(self.site_title)
        top_bar.add_widget(Label(size_hint_x=None, width=dp(90)))
        layout.add_widget(top_bar)

        self.site_icon_box = CleanSiteIcon(
            icon_path=os.path.join(BASE_DIR, "icons", "spincity.png"),
            fallback_letter="S",
            box_size=76,
            pos_hint={'center_x': 0.5}
        )
        layout.add_widget(self.site_icon_box)

        mid_box = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=0.5)

        self.prompt_label = Label(text="[b]Enter App ID:[/b]", markup=True, font_size='19sp')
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
            bold=True,
            size_hint_y=None,
            height=dp(48),
            background_color=(0.1, 0.6, 0.9, 1)
        )
        submit_btn.bind(on_press=self.verify_app_id)
        mid_box.add_widget(submit_btn)

        layout.add_widget(mid_box)
        layout.add_widget(Widget(size_hint_y=0.15))
        layout.add_widget(TelegramFooter())

        root.add_widget(layout)
        self.add_widget(root)

    def set_site(self, site_name, icon_file):
        self.selected_site = site_name
        self.site_title.text = site_name
        self.prompt_label.text = "[b]Enter App ID:[/b]"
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
            self.prompt_label.text = "[b]Invalid App ID! Try again:[/b]"
            self.prompt_label.color = (1, 0.3, 0.3, 1)
            self.app_id_input.text = ""

    def go_back(self, instance):
        self.manager.current = "sites"

class WaitingScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._connect_event = None
        layout = BoxLayout(orientation='vertical', padding=[dp(20), dp(15), dp(20), dp(10)], spacing=dp(10))

        brand_lbl = Label(
            text="[b]AVIATOR V15 PRO[/b]",
            markup=True,
            font_size='22sp',
            bold=True,
            color=AVIATOR_BOLD_RED,
            size_hint_y=None,
            height=dp(34)
        )
        layout.add_widget(brand_lbl)

        top_bar = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(42))
        back_btn = Button(
            text="< Back",
            size_hint_x=None,
            width=dp(90),
            background_color=(0.3, 0.3, 0.35, 1)
        )
        back_btn.bind(on_press=self.go_back)
        top_bar.add_widget(back_btn)

        self.header_lbl = Label(text="Platform", font_size='20sp', bold=True)
        top_bar.add_widget(self.header_lbl)
        top_bar.add_widget(Label(size_hint_x=None, width=dp(90)))
        layout.add_widget(top_bar)

        self.center_box = BoxLayout(orientation='vertical', spacing=dp(12))

        self.waiting_lbl = Label(
            text="Waiting for connection...",
            font_size='22sp',
            bold=True,
            color=(1, 0.85, 0.2, 1),
            halign='center'
        )

        self.connected_badge = ConnectedCircleBadge(pos_hint={'center_x': 0.5})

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
        layout.add_widget(TelegramFooter())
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
        self.center_box.add_widget(Widget())
        self.center_box.add_widget(self.connected_badge)
        self.center_box.add_widget(Widget())
        self.center_box.add_widget(self.next_btn)
        self.center_box.add_widget(Widget())

    def on_next_pressed(self, instance):
        self.connected_badge.show_random_number()

    def go_back(self, instance):
        if self._connect_event:
            self._connect_event.cancel()
        self.manager.current = "sites"

class AviatorV15ProApp(App):
    def build(self):
        self.title = "AVIATOR V15 PRO"
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        return sm

if __name__ == "__main__":
    AviatorV15ProApp().run()
