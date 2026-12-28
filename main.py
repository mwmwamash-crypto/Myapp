import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.slider import Slider
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.clock import Clock
import json

class ProPanelApp(App):
    def build(self):
        # تهيئة التصميم
        self.theme_bg = get_color_from_hex('#0a0a0a')
        self.theme_red = get_color_from_hex('#ff003c')
        Window.size = (400, 700)  # حجم النافذة العائمة
        
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # الشريط العلوي
        header = BoxLayout(size_hint_y=0.15)
        logo = Label(text='🔥 PRO PANEL', font_size=24, color=self.theme_red, bold=True)
        ver = Label(text='v2.6', font_size=12, color='#ffffff')
        close_btn = Button(text='✖', size_hint_x=0.2, background_color=(0.8, 0, 0, 1))
        close_btn.bind(on_press=lambda x: App.stop())
        header.add_widget(logo)
        header.add_widget(ver)
        header.add_widget(close_btn)
        layout.add_widget(header)

        # منطقة المحتوى القابلة للتمرير
        scroll = ScrollView()
        content = BoxLayout(orientation='vertical', size_hint_y=None, height=1000, spacing=15, padding=[10, 0])

        # قسم Aim Settings
        aim_section = self.create_section('AIMBOT & LOCK', 'Aim Settings')
        aim_lock = ToggleButton(text='AIMLOCK [ON]', size_hint_y=0.15, state='down', background_color=self.theme_red)
        aim_type = Label(text='Target: Head | Accuracy: 99%', color='#fff', size_hint_y=0.1)
        aim_section.add_widget(aim_lock)
        aim_section.add_widget(aim_type)
        content.add_widget(aim_section)

        # قسم Visuals
        vis_section = self.create_section('ESP & VISUALS', 'Visual Settings')
        esp_toggle = ToggleButton(text='ESP BOX [OFF]', size_hint_y=0.15)
        dist_label = Label(text='Distance: 150m', color='#fff', size_hint_y=0.1)
        vis_section.add_widget(esp_toggle)
        vis_section.add_widget(dist_label)
        content.add_widget(vis_section)

        # إعدادات الحساسية
        sens_section = self.create_section('SENSITIVITY', 'Configuration')
        sens_slider = Slider(min=0, max=100, value=75, size_hint_y=0.15)
        sens_label = Label(text='General: 75', color='#fff', size_hint_y=0.05)
        sens_section.add_widget(sens_slider)
        sens_section.add_widget(sens_label)
        content.add_widget(sens_section)

        scroll.add_widget(content)
        layout.add_widget(scroll)
        
        return layout

    def create_section(self, title, subtitle):
        section = BoxLayout(orientation='vertical', size_hint_y=0.3, spacing=5)
        title_lbl = Label(text=title, color=self.theme_red, font_size=18, bold=True)
        sub_lbl = Label(text=subtitle, color='#888', font_size=12)
        section.add_widget(title_lbl)
        section.add_widget(sub_lbl)
        return section

if __name__ == '__main__':
    ProPanelApp().run()
import time
import random

class AimBotEngine:
    def __init__(self):
        self.is_active = False
        self.target = None
        self.accuracy = 0.0
    
    def scan_memory(self):
        """محاكاة مسح ذاكرة اللعبة للبحث عن اللاعب"""
        # في التطبيق الحقيقي، هنا نستخدم مكتبة لقراءة الذاكرة
        pass

    def lock_target(self):
        if not self.is_active:
            return False
            
        # محاكاة العثور على الهدف
        self.target = {'x': random.uniform(0.4, 0.6), 'y': random.uniform(0.2, 0.4)}
        self.accuracy = 99.5
        return True

    def update_aim(self):
        """تحديث موقع التصويب بناءً على الهدف"""
        if self.target:
            # إضافة بعض العشوائية لجعل الحركة تبدو طبيعية (Humanized)
            jitter_x = random.uniform(-0.02, 0.02)
            jitter_y = random.uniform(-0.02, 0.02)
            return {
                'x': self.target['x'] + jitter_x,
                'y': self.target['y'] + jitter_y
            }
        return None
import hashlib

class SecurityManager:
    def __init__(self):
        self.protection_level = "HIGH"
        self.is_rooted = False # يجب أن تكون False للعمل بدون حظر
        
    def check_integrity(self):
        # التحقق من سلامة ملفات البانل
        return True

    def encrypt_data(self, data):
        # تشفير إعدادات المستخدم
        return hashlib.sha256(data.encode()).hexdigest()
from aimbot_engine import AimBotEngine
from security_manager import SecurityManager

class GameController:
    def __init__(self):
        self.aimbot = AimBotEngine()
        self.security = SecurityManager()
        
    def start_hack(self):
        print("Starting PRO PANEL...")
        if self.security.check_integrity():
            self.aimbot.is_active = True
            while self.aimbot.is_active:
                target = self.aimbot.lock_target()
                if target:
                    coords = self.aimbot.update_aim()
                    print(f"Locking on: {coords}")
                else:
                    print("Scanning for targets...")
                    time.sleep(0.1)

if __name__ == "__main__":
    controller = GameController()
    controller.start_hack()
