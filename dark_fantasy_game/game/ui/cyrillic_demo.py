"""
Cyrillic Font Demo
A demonstration of the procedural Cyrillic character generation system.
"""

from panda3d.core import (
    TextNode, Vec3, Vec4, Point3,
    CardMaker, TextureStage, TransparencyAttrib,
    PNMImage, Texture
)
from direct.gui.OnscreenText import OnscreenText
from direct.showbase import DirectObject
import math

class CyrillicDemo(DirectObject.DirectObject):
    """
    A demonstration of the procedural Cyrillic character generation system.
    """
    
    def __init__(self, game_app, font=None):
        DirectObject.DirectObject.__init__(self)
        
        self.game_app = game_app
        self.font = font
        self.is_active = False
        
        # Demo state
        self.demo_texts = []
        self.background = None
        self.font_texture = None
        self.animation_time = 0
        
    def show_demo(self):
        """Show the Cyrillic font demo"""
        if self.is_active:
            return
            
        self.is_active = True
        print("Showing Cyrillic font demo...")
        
        # Create background
        self.create_background()
        
        # Create demo texts
        self.create_demo_texts()
        
        # Accept input to return to menu
        self.accept("enter", self.hide_demo)
        self.accept("escape", self.hide_demo)
        self.accept("space", self.hide_demo)
        
        # Start animation
        self.start_animation()
        
    def hide_demo(self):
        """Hide the demo and return to main menu"""
        if not self.is_active:
            return
            
        self.is_active = False
        print("Hiding Cyrillic font demo...")
        
        # Remove UI elements
        self.cleanup()
        
        # Ignore inputs
        self.ignore("enter")
        self.ignore("escape")
        self.ignore("space")
        
        # Show main menu again
        if hasattr(self.game_app, 'main_menu'):
            self.game_app.main_menu.show_menu()
            
    def create_background(self):
        """Create dark gothic background"""
        # Create a dark gradient background
        cm = CardMaker("demo_bg")
        cm.setFrame(-2, 2, -1.5, 1.5)
        
        self.background = self.game_app.render2d.attachNewNode(cm.generate())
        self.background.setPos(0, 0, 0)
        
        # Apply dark color
        self.background.setColor(0.05, 0.02, 0.08, 1)  # Very dark purple fallback
        
    def create_demo_texts(self):
        """Create demo texts showcasing Cyrillic characters"""
        # Load the font
        cyrillic_font = self.font or self.game_app.loader.loadFont('assets/fonts/atari.ttf')

        # Title
        title_text = OnscreenText(
            text="CYRILLIC FONT DEMO",
            pos=(0, 0.8),
            scale=0.12,
            fg=(1.0, 0.9, 0.3, 1),  # Golden yellow
            align=TextNode.ACenter,
            shadow=(0.02, 0.02, 0.05, 1),
            shadowOffset=(0.003, 0.003),
            font=cyrillic_font
        )
        self.demo_texts.append(title_text)
        
        # Russian welcome text
        welcome_text = OnscreenText(
            text="ДОБРО ПОЖАЛОВАТЬ",
            pos=(0, 0.6),
            scale=0.08,
            fg=(0.85, 0.85, 0.9, 1),  # Light gray-blue
            align=TextNode.ACenter,
            shadow=(0.02, 0.02, 0.05, 1),
            shadowOffset=(0.002, 0.002),
            font=cyrillic_font
        )
        welcome_text.setEncoding(TextNode.E_utf8)
        self.demo_texts.append(welcome_text)
        
        # Sample Cyrillic characters
        sample_chars = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
        sample_text = OnscreenText(
            text=sample_chars,
            pos=(0, 0.4),
            scale=0.06,
            fg=(0.9, 0.9, 1.0, 1),  # Light blue-white
            align=TextNode.ACenter,
            shadow=(0.02, 0.02, 0.05, 1),
            shadowOffset=(0.002, 0.002),
            font=cyrillic_font
        )
        sample_text.setEncoding(TextNode.E_utf8)
        self.demo_texts.append(sample_text)
        
        # Lowercase sample
        lowercase_chars = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        lowercase_text = OnscreenText(
            text=lowercase_chars,
            pos=(0, 0.25),
            scale=0.05,
            fg=(0.8, 0.8, 0.85, 1),  # Light gray
            align=TextNode.ACenter,
            shadow=(0.02, 0.02, 0.05, 1),
            shadowOffset=(0.002, 0.002),
            font=cyrillic_font
        )
        lowercase_text.setEncoding(TextNode.E_utf8)
        self.demo_texts.append(lowercase_text)
        
        # Instructions
        instructions = OnscreenText(
            text="Press ENTER, ESC, or SPACE to return to main menu",
            pos=(0, -0.7),
            scale=0.04,
            fg=(0.7, 0.7, 0.75, 1),  # Medium gray
            align=TextNode.ACenter
        )
        self.demo_texts.append(instructions)
        
        # Feature descriptions
        features = [
            "Procedural Generation: Each character is algorithmically created",
            "Decorative Elements: Gothic flourishes and embellishments",
            "Dark Fantasy Styling: Sharp spikes, shadows, and blood drops",
            "8x12 Pixel Grid: Consistent sizing for pixel art aesthetic"
        ]
        
        start_y = 0.05
        spacing = -0.08
        
        for i, feature in enumerate(features):
            y_pos = start_y + (i * spacing)
            feature_text = OnscreenText(
                text=f"• {feature}",
                pos=(-1.5, y_pos),
                scale=0.035,
                fg=(0.85, 0.85, 0.9, 1),
                align=TextNode.ALeft
            )
            self.demo_texts.append(feature_text)
            
    def start_animation(self):
        """Start demo animations"""
        if hasattr(self.game_app, 'taskMgr'):
            self.game_app.taskMgr.add(self.animate_demo, "demo_animation")
            
    def animate_demo(self, task):
        """Animate demo elements"""
        if not self.is_active:
            return task.done
            
        dt = globalClock.getDt()
        self.animation_time += dt
        
        # Animate title glow
        glow_intensity = 0.8 + 0.2 * math.sin(self.animation_time * 2)
        if self.demo_texts:
            self.demo_texts[0].setFg(Vec4(glow_intensity, glow_intensity * 0.8, glow_intensity * 0.4, 1))
            
        return task.cont
        
    def cleanup(self):
        """Clean up demo elements"""
        # Remove background
        if self.background:
            self.background.removeNode()
            self.background = None
            
        # Remove demo texts
        for text in self.demo_texts:
            text.destroy()
        self.demo_texts.clear()
        
        # Stop animation
        if hasattr(self.game_app, 'taskMgr'):
            self.game_app.taskMgr.remove("demo_animation")