"""
Loading Screen System
Displays animated gothic loading screen with runes and particle effects during game initialization.
"""

from panda3d.core import (
    Vec3, Vec4, Point3, TransparencyAttrib,
    CardMaker, Texture, PNMImage, TextNode
)
from direct.gui.OnscreenText import OnscreenText
from direct.gui.OnscreenImage import OnscreenImage
from direct.showbase import DirectObject
import math
import random

class LoadingScreen(DirectObject.DirectObject):
    """
    Gothic-themed loading screen with animated runes and particle effects.
    Displays during dungeon generation and asset loading.
    """

    def __init__(self, game_app, render_node, loader, font=None):
        DirectObject.DirectObject.__init__(self)

        self.game_app = game_app
        self.render = render_node
        self.loader = loader
        self.font = font

        # Loading state
        self.is_active = False
        self.progress = 0.0
        self.loading_text = "ENTERING THE DARK REALM..."

        # Animation state
        self.animation_time = 0.0
        self.rune_rotation = 0.0
        self.particle_time = 0.0

        # UI elements
        self.title_text = None
        self.progress_text = None
        self.progress_bar = None
        self.rune_symbols = []
        self.particles = []

        # Gothic runes/symbols for animation
        self.gothic_runes = [
            "ᚠ", "ᚡ", "ᚢ", "ᚣ", "ᚤ", "ᚥ", "ᚦ", "ᚧ", "ᚨ", "ᚩ", "ᚪ", "ᚫ", "ᚬ", "ᚭ", "ᚮ", "ᚯ",
            "ᚰ", "ᚱ", "ᚲ", "ᚳ", "ᚴ", "ᚵ", "ᚶ", "ᚷ", "ᚸ", "ᚹ", "ᚺ", "ᚻ", "ᚼ", "ᚽ", "ᚾ", "ᚿ",
            "ᛀ", "ᛁ", "ᛂ", "ᛃ", "ᛄ", "ᛅ", "ᛆ", "ᛇ", "ᛈ", "ᛉ", "ᛊ", "ᛋ", "ᛌ", "ᛍ", "ᛎ", "ᛏ",
            "ᛐ", "ᛑ", "ᛒ", "ᛓ", "ᛔ", "ᛕ", "ᛖ", "ᛗ", "ᛘ", "ᛙ", "ᛚ", "ᛛ", "ᛜ", "ᛝ", "ᛞ", "ᛟ",
            "ᛠ", "ᛡ", "ᛢ", "ᛣ", "ᛤ", "ᛥ", "ᛦ", "ᛧ", "ᛨ", "ᛩ", "ᛪ", "᛫", "᛬", "᛭", "ᛮ", "ᛯ"
        ]

        # Initialize UI
        self.create_ui()

    def create_ui(self):
        """Create the loading screen UI elements"""
        # Background - dark gothic atmosphere
        self.set_background_color(Vec4(0.02, 0.02, 0.05, 1))  # Very dark blue

        # Title text
        self.title_text = OnscreenText(
            text=self.game_app.translate("title"),
            pos=(0, 0.6),
            scale=0.15,
            fg=(0.8, 0.1, 0.2, 1),  # Dark red
            align=TextNode.ACenter,
            font=self.font
        )

        # Loading text
        self.loading_text_display = OnscreenText(
            text=self.loading_text,
            pos=(0, 0.3),
            scale=0.08,
            fg=(0.6, 0.6, 0.8, 1),  # Light blue
            align=TextNode.ACenter,
            font=self.font
        )

        # Progress text
        self.progress_text = OnscreenText(
            text="0" + self.game_app.translate("loading_percent"),
            pos=(0, -0.1),
            scale=0.06,
            fg=(0.7, 0.7, 0.7, 1),  # Light gray
            align=TextNode.ACenter,
            font=self.font
        )

        # Progress bar background
        cm = CardMaker("progress_bg")
        cm.setFrame(-0.5, 0.5, -0.02, 0.02)
        self.progress_bg = self.render.attachNewNode(cm.generate())
        self.progress_bg.setPos(0, 0, -0.2)
        self.progress_bg.setColor(0.2, 0.1, 0.1, 0.8)  # Dark red background

        # Progress bar fill
        cm = CardMaker("progress_fill")
        cm.setFrame(-0.5, 0.5, -0.02, 0.02)
        self.progress_bar = self.render.attachNewNode(cm.generate())
        self.progress_bar.setPos(0, 0, -0.2)
        self.progress_bar.setColor(0.8, 0.1, 0.2, 1)  # Bright red fill
        self.progress_bar.setScale(0, 1, 1)  # Start at 0 width

        # Create animated rune symbols
        self.create_rune_symbols()

        # Create particle effects
        self.create_particles()

    def create_rune_symbols(self):
        """Create animated gothic rune symbols around the screen"""
        for i in range(8):
            angle = (i / 8.0) * 2 * math.pi
            x = math.cos(angle) * 0.7
            y = math.sin(angle) * 0.7

            rune = random.choice(self.gothic_runes)
            rune_text = OnscreenText(
                text=rune,
                pos=(x, y),
                scale=0.1,
                fg=(0.5, 0.2, 0.8, 0.8),  # Purple
                align=TextNode.ACenter,
                font=self.font
            )

            self.rune_symbols.append({
                'text': rune_text,
                'angle': angle,
                'radius': 0.7,
                'speed': 0.5 + random.random() * 0.5,
                'phase': random.random() * 2 * math.pi
            })

    def create_particles(self):
        """Create floating particle effects"""
        for i in range(20):
            cm = CardMaker(f"particle_{i}")
            cm.setFrame(-0.01, 0.01, -0.01, 0.01)
            particle = self.render.attachNewNode(cm.generate())

            # Random position
            x = (random.random() - 0.5) * 2
            y = (random.random() - 0.5) * 2
            z = (random.random() - 0.5) * 0.5
            particle.setPos(x, y, z)

            # Random color (dark blues and purples)
            r = 0.1 + random.random() * 0.3
            g = 0.05 + random.random() * 0.2
            b = 0.2 + random.random() * 0.4
            particle.setColor(r, g, b, 0.6)

            self.particles.append({
                'node': particle,
                'velocity': Vec3(
                    (random.random() - 0.5) * 0.02,
                    (random.random() - 0.5) * 0.02,
                    (random.random() - 0.5) * 0.01
                ),
                'life': random.random() * 10
            })

    def show_loading_screen(self, loading_text_key="loading_screen_text"):
        """Show the loading screen"""
        self.loading_text = self.game_app.translate(loading_text_key)
        if self.loading_text_display:
            self.loading_text_display.setText(self.loading_text)

        self.is_active = True
        self.progress = 0.0
        self.animation_time = 0.0

        # Show all UI elements
        if self.title_text:
            self.title_text.show()
        if self.loading_text_display:
            self.loading_text_display.show()
        if self.progress_text:
            self.progress_text.show()
        if self.progress_bg:
            self.progress_bg.show()
        if self.progress_bar:
            self.progress_bar.show()

        for rune in self.rune_symbols:
            if rune['text']:
                rune['text'].show()

        for particle in self.particles:
            if particle['node']:
                particle['node'].show()

        print("Loading screen activated")

    def hide_loading_screen(self):
        """Hide the loading screen"""
        self.is_active = False

        # Hide all UI elements
        if self.title_text:
            self.title_text.hide()
        if self.loading_text_display:
            self.loading_text_display.hide()
        if self.progress_text:
            self.progress_text.hide()
        if self.progress_bg:
            self.progress_bg.hide()
        if self.progress_bar:
            self.progress_bar.hide()

        for rune in self.rune_symbols:
            if rune['text']:
                rune['text'].hide()

        for particle in self.particles:
            if particle['node']:
                particle['node'].hide()

        print("Loading screen deactivated")

    def update_progress(self, progress):
        """Update loading progress (0.0 to 1.0)"""
        self.progress = max(0.0, min(1.0, progress))

        # Update progress text
        if self.progress_text:
            self.progress_text.setText(f"{int(self.progress * 100)}{self.game_app.translate('loading_percent')}")

        # Update progress bar
        if self.progress_bar:
            self.progress_bar.setScale(self.progress, 1, 1)

    def update(self, dt):
        """Update loading screen animations"""
        if not self.is_active:
            return

        self.animation_time += dt
        self.particle_time += dt

        # Animate rune symbols
        for rune in self.rune_symbols:
            if rune['text']:
                # Rotate around center
                angle = rune['angle'] + self.animation_time * rune['speed'] + rune['phase']
                x = math.cos(angle) * rune['radius']
                y = math.sin(angle) * rune['radius']
                rune['text'].setPos(x, y)

                # Pulse effect
                pulse = 0.8 + 0.4 * math.sin(self.animation_time * 2 + rune['phase'])
                rune['text'].setScale(0.1 * pulse)

                # Color shift
                hue = (self.animation_time * 0.5 + rune['phase']) % (2 * math.pi)
                r = 0.5 + 0.3 * math.sin(hue)
                g = 0.2 + 0.2 * math.sin(hue + 2)
                b = 0.8 + 0.2 * math.sin(hue + 4)
                rune['text'].setFg((r, g, b, 0.8))

        # Animate particles
        for particle in self.particles:
            if particle['node']:
                # Move particle
                current_pos = particle['node'].getPos()
                new_pos = current_pos + particle['velocity']
                particle['node'].setPos(new_pos)

                # Wrap around screen edges
                if abs(new_pos.x) > 1.5:
                    new_pos.x = -new_pos.x * 0.9
                if abs(new_pos.y) > 1.5:
                    new_pos.y = -new_pos.y * 0.9
                if abs(new_pos.z) > 1:
                    new_pos.z = -new_pos.z * 0.9

                particle['node'].setPos(new_pos)

                # Fade in/out effect
                alpha = 0.3 + 0.4 * math.sin(self.particle_time + particle['life'])
                color = particle['node'].getColor()
                particle['node'].setColor(color.x, color.y, color.z, alpha)

        # Animate title text
        if self.title_text:
            glow = 0.8 + 0.2 * math.sin(self.animation_time * 3)
            self.title_text.setFg((0.8 * glow, 0.1 * glow, 0.2 * glow, 1))

        # Animate loading text
        if self.loading_text_display:
            flicker = 0.7 + 0.3 * math.sin(self.animation_time * 5)
            self.loading_text_display.setFg((0.6 * flicker, 0.6 * flicker, 0.8 * flicker, 1))

    def set_background_color(self, color):
        """Set the background color for the loading screen"""
        # This would typically be handled by the main application
        # For now, we'll just store it
        self.bg_color = color

    def cleanup(self):
        """Cleanup loading screen resources"""
        self.hide_loading_screen()

        # Remove UI elements
        if self.title_text:
            self.title_text.destroy()
        if self.loading_text_display:
            self.loading_text_display.destroy()
        if self.progress_text:
            self.progress_text.destroy()
        if self.progress_bg:
            self.progress_bg.removeNode()
        if self.progress_bar:
            self.progress_bar.removeNode()

        for rune in self.rune_symbols:
            if rune['text']:
                rune['text'].destroy()

        for particle in self.particles:
            if particle['node']:
                particle['node'].removeNode()

        self.rune_symbols.clear()
        self.particles.clear()