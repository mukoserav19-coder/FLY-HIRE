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

import tempfile
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RUNTIME_ICONS_DIR = os.path.join(tempfile.gettempdir(), "aviator_v15_icons")
os.makedirs(RUNTIME_ICONS_DIR, exist_ok=True)
for _fn in os.listdir(os.path.join(BASE_DIR, "icons")) if os.path.exists(os.path.join(BASE_DIR, "icons")) else []:
    _src = os.path.join(RUNTIME_ICONS_DIR, _fn)
    _dst = os.path.join(RUNTIME_ICONS_DIR, _fn)
    if os.path.isfile(_src) and not os.path.exists(_dst):
        with open(_src, "rb") as _fs, open(_dst, "wb") as _fd:
            _fd.write(_fs.read())

import base64 as _b64
with open(os.path.join(RUNTIME_ICONS_DIR, "aviator_bg.png"), "wb") as _f:
    _f.write(_b64.b64decode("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"))
with open(os.path.join(RUNTIME_ICONS_DIR, "spribe_splash.png"), "wb") as _f:
    _f.write(_b64.b64decode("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"))
with open(os.path.join(RUNTIME_ICONS_DIR, "moors.png"), "wb") as _f:
    _f.write(_b64.b64decode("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"))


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

        full_icon_path = os.path.join(RUNTIME_ICONS_DIR, icon_file)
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

        spribe_path = os.path.join(RUNTIME_ICONS_DIR, "spribe_splash.png")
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

        aviator_logo_path = os.path.join(RUNTIME_ICONS_DIR, "aviator_bg.png")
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

        bg_plane_path = os.path.join(RUNTIME_ICONS_DIR, "aviator_bg.png")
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
            icon_path=os.path.join(RUNTIME_ICONS_DIR, "spincity.png"),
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
        full_icon_path = os.path.join(RUNTIME_ICONS_DIR, icon_file)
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
