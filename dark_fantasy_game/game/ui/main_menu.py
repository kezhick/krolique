"""
Main Menu System
Handles the main menu interface with options for New Game, Load Game, Settings, and Exit.
"""

from panda3d.core import (
    TextNode, Vec3, Vec4, Point3,
    CardMaker, TextureStage, TransparencyAttrib
)
from direct.gui.OnscreenText import OnscreenText
from direct.gui.OnscreenImage import OnscreenImage
from direct.showbase import DirectObject
import random
import math
import os

class MainMenu(DirectObject.DirectObject):
    """
    Main menu system for the Dark Fantasy Game.
    Provides navigation between different game states.
    """

    def __init__(self, game_app, font=None):
        DirectObject.DirectObject.__init__(self)

        self.game_app = game_app
        self.font = self.game_app.asset_manager.get_font("atari")
        self.is_active = False

        # Menu state
        self.selected_option = 0
        self.menu_options = [
            "new_game",
            "load_game",
            "cyrillic_demo",
            "settings",
            "exit"
        ]

        # UI elements
        self.title_text = None
        self.menu_texts = []
        self.background = None
        self.particles = []

        # Animation
        self.animation_time = 0
        self.particle_timer = 0

        # Mouse hover
        self.hovered_option = -1

        # Enhanced color scheme for pixel art feel
        self.title_scale = 0.15
        self.option_scale = 0.08
        self.selected_color = Vec4(1.0, 0.9, 0.3, 1)      # Bright golden yellow
        self.normal_color = Vec4(0.85, 0.85, 0.9, 1)      # Light gray-blue
        self.shadow_color = Vec4(0.1, 0.05, 0.2, 1)       # Dark purple shadow

    def show_menu(self):
        """Show the main menu"""
        if self.is_active:
            return

        self.is_active = True
        print("Showing main menu...")

        # Create background
        self.create_background()

        # Create title
        self.create_title()

        # Create menu options
        self.create_menu_options()

        # Create atmospheric particles
        self.create_particles()

        # Accept input
        self.accept_inputs()

        # Start animation
        self.start_animation()

    def hide_menu(self):
        """Hide the main menu"""
        if not self.is_active:
            return

        self.is_active = False
        print("Hiding main menu...")

        # Remove UI elements
        self.cleanup()

        # Ignore inputs
        self.ignore_inputs()

    def create_background(self):
        """Create dark gothic background with procedural textures"""
        # Create a dark gradient background
        cm = CardMaker("menu_bg")
        cm.setFrame(-2, 2, -1.5, 1.5)

        self.background = self.game_app.render2d.attachNewNode(cm.generate())
        self.background.setPos(0, 0, 0)

        # Apply gothic background texture if available
        if hasattr(self.game_app, 'asset_manager') and 'gothic_background' in self.game_app.asset_manager.textures:
            self.background.setTexture(self.game_app.asset_manager.textures['gothic_background'])
            print("Applied gothic background texture")
        else:
            self.background.setColor(0.05, 0.02, 0.08, 1)  # Very dark purple fallback
            
        # Add gothic panel overlay for menu area
        panel_cm = CardMaker("menu_panel")
        panel_cm.setFrame(-1.5, 1.5, -1.2, 1.2)
        
        self.menu_panel = self.game_app.render2d.attachNewNode(panel_cm.generate())
        self.menu_panel.setPos(0, 0.01, 0)  # Slightly in front
        
        if hasattr(self.game_app, 'asset_manager') and 'gothic_panel' in self.game_app.asset_manager.textures:
            self.menu_panel.setTexture(self.game_app.asset_manager.textures['gothic_panel'])
            print("Applied gothic panel texture")
        else:
            self.menu_panel.setColor(0.15, 0.12, 0.18, 0.8)  # Semi-transparent panel

    def create_title(self):
        """Create the game title with pixel art styling"""
        # Enhanced title with pixel art feel
        self.title_text = OnscreenText(
            text="title",
            pos=(0, 0.6),
            scale=self.title_scale,
            fg=self.selected_color,
            align=TextNode.ACenter,
            font=self.font,  # Use default but styled
            shadow=(0.02, 0.02, 0.05, 1),  # Sharper shadow for pixel effect
            shadowOffset=(0.003, 0.003)
        )
        
        # Apply pixel art color and styling if asset manager available
        if hasattr(self.game_app, 'asset_manager'):
            # Enhanced golden color for pixel art feel
            pixel_color = (1.0, 0.9, 0.3, 1.0)  # Bright golden yellow
            self.title_text.setColor(*pixel_color)

        # Add subtitle with pixel styling
        self.subtitle_text = OnscreenText(
            text="subtitle",
            pos=(0, 0.45),
            scale=self.option_scale * 0.8,
            fg=(0.9, 0.9, 1.0, 1.0),  # Light blue-white for pixel contrast
            align=TextNode.ACenter,
            shadow=(0.02, 0.02, 0.05, 1),
            shadowOffset=(0.002, 0.002),
            font=self.font
        )
        
        # Add Russian text to demonstrate Cyrillic font support
        self.russian_text = OnscreenText(
            text="welcome",
            pos=(0, 0.35),
            scale=self.option_scale * 0.7,
            fg=(1.0, 0.9, 0.3, 1.0),  # Golden color for visibility
            align=TextNode.ACenter,
            shadow=(0.02, 0.02, 0.05, 1),
            shadowOffset=(0.002, 0.002),
            font=self.font
        )

    def create_menu_options(self):
        """Create menu option texts with pixel art styling"""
        start_y = 0.2
        spacing = -0.15

        # Enhanced pixel art colors
        pixel_normal_color = (0.85, 0.85, 0.9, 1.0)   # Light gray-blue
        pixel_selected_color = (1.0, 0.9, 0.3, 1.0)   # Bright golden
        pixel_shadow_color = (0.1, 0.05, 0.2, 1.0)    # Dark purple shadow

        for i, option in enumerate(self.menu_options):
            y_pos = start_y + (i * spacing)
            
            # Determine colors based on selection
            text_color = pixel_selected_color if i == self.selected_option else pixel_normal_color

            menu_text = OnscreenText(
                text=option,
                pos=(0, y_pos),
                scale=self.option_scale,
                fg=text_color,
                align=TextNode.ACenter,
                shadow=pixel_shadow_color,
                shadowOffset=(0.002, 0.002),  # Sharper shadow for pixel effect
                font=self.font
            )
            
            # Apply pixel art styling if asset manager available
            if hasattr(self.game_app, 'asset_manager'):
                # Additional pixel art styling could go here
                pass

            self.menu_texts.append(menu_text)

    def create_particles(self):
        """Create atmospheric particles for gothic atmosphere with enhanced visuals"""
        for i in range(30):  # Increased particle count
            # Create particle
            cm = CardMaker(f"particle_{i}")
            cm.setFrame(-0.015, 0.015, -0.015, 0.015)  # Slightly larger particles

            particle = self.game_app.render2d.attachNewNode(cm.generate())

            # Random position
            x = random.uniform(-1.8, 1.8)
            y = random.uniform(-1.2, 1.2)
            particle.setPos(x, 0, y)

            # Enhanced particle colors (gothic mystical theme)
            color_types = [
                (0.5, 0.2, 0.8, random.uniform(0.1, 0.4)),  # Purple mystical
                (0.2, 0.4, 0.9, random.uniform(0.1, 0.3)),  # Blue ethereal
                (0.8, 0.6, 0.2, random.uniform(0.05, 0.2)), # Golden magical
                (0.3, 0.7, 0.4, random.uniform(0.1, 0.25))  # Green arcane
            ]
            
            color = random.choice(color_types)
            particle.setColor(*color)
            
            # Apply particle texture if available
            if hasattr(self.game_app, 'asset_manager'):
                if 'magic_glow' in self.game_app.asset_manager.textures:
                    particle.setTexture(self.game_app.asset_manager.textures['magic_glow'])

            # Store particle with enhanced animation data
            self.particles.append({
                'node': particle,
                'speed': random.uniform(0.3, 1.5),
                'amplitude': random.uniform(0.02, 0.12),
                'phase': random.uniform(0, 2 * math.pi),
                'pulse_speed': random.uniform(0.8, 2.0),
                'color_type': color
            })

    def accept_inputs(self):
        """Accept user input for menu navigation"""
        # Keyboard inputs
        self.accept("arrow_up", self.navigate_up)
        self.accept("arrow_down", self.navigate_down)
        self.accept("enter", self.select_option)
        self.accept("escape", self.select_option, [3])  # Exit on escape
        self.accept("w", self.navigate_up)
        self.accept("s", self.navigate_down)
        self.accept("space", self.select_option)

        # Mouse inputs
        self.accept("mouse1", self.handle_mouse_click)
        self.accept("mouse1-up", self.handle_mouse_release)

    def ignore_inputs(self):
        """Ignore menu input"""
        self.ignore("arrow_up")
        self.ignore("arrow_down")
        self.ignore("enter")
        self.ignore("escape")
        self.ignore("w")
        self.ignore("s")
        self.ignore("space")

    def navigate_up(self):
        """Navigate to previous menu option"""
        self.selected_option = (self.selected_option - 1) % len(self.menu_options)
        self.update_selection()

    def navigate_down(self):
        """Navigate to next menu option"""
        self.selected_option = (self.selected_option + 1) % len(self.menu_options)
        self.update_selection()

    def update_selection(self):
        """Update visual selection of menu options with pixel art styling"""
        # Enhanced pixel art colors
        pixel_normal_color = Vec4(0.85, 0.85, 0.9, 1.0)   # Light gray-blue
        pixel_selected_color = Vec4(1.0, 0.9, 0.3, 1.0)   # Bright golden
        pixel_hover_color = Vec4(0.9, 0.95, 1.0, 1.0)     # Bright white-blue
        
        for i, text in enumerate(self.menu_texts):
            if i == self.selected_option:
                # Selected option - bright golden with scale increase
                text.setFg(pixel_selected_color)
                text.setScale(self.option_scale * 1.2)
            elif i == self.hovered_option:
                # Hovered option - bright white-blue
                text.setFg(pixel_hover_color)
                text.setScale(self.option_scale * 1.1)
            else:
                # Normal option - light gray-blue
                text.setFg(pixel_normal_color)
                text.setScale(self.option_scale)

    def select_option(self, option_index=None):
        """Select the current menu option"""
        if option_index is not None:
            selected = option_index
        else:
            selected = self.selected_option

        print(f"Selected menu option: {self.menu_options[selected]}")

        if selected == 0:  # New Game
            self.start_new_game()
        elif selected == 1:  # Load Game
            self.load_game()
        elif selected == 2:  # Cyrillic Demo
            self.show_cyrillic_demo()
        elif selected == 3:  # Settings
            self.show_settings()
        elif selected == 4:  # Exit
            self.exit_game()
            
    def show_cyrillic_demo(self):
        """Show the Cyrillic font demo"""
        print("Showing Cyrillic font demo...")
        # Import and create demo here to avoid circular imports
        try:
            from game.ui.cyrillic_demo import CyrillicDemo
            # Hide current menu
            self.hide_menu()
            # Create and show demo
            self.cyrillic_demo = CyrillicDemo(self.game_app)
            self.cyrillic_demo.show_demo()
        except Exception as e:
            print(f"Error showing Cyrillic demo: {e}")
            # Return to menu if demo fails
            self.show_menu()

    def start_new_game(self):
        """Start a new game"""
        print("starting_new_game")
        self.hide_menu()
        # Start actual gameplay
        self.game_app.start_gameplay()

    def load_game(self):
        """Load a saved game"""
        print("loading_game")
        try:
            # Try to load game data from a simple text file
            save_file = "save_game.txt"
            if os.path.exists(save_file):
                with open(save_file, 'r') as f:
                    save_data = f.read().strip()
                    if save_data == "game_saved":
                        print("game_loaded")
                        self.start_new_game()
                    else:
                        print("invalid_save")
                        self.start_new_game()
            else:
                print("no_save_found")
                self.start_new_game()
        except Exception as e:
            print(f"error_loading_game: {e}")
            self.start_new_game()

    def show_settings(self):
        """Show settings menu"""
        print("showing_settings")
        # Simple settings display
        print("settings_title")
        print("volume_high")
        print("difficulty_normal")
        print("graphics_medium")
        print("controls_default")
        print("return_to_main_menu")
        print("settings_not_implemented")
        # For now, just show a message and stay in main menu
        self.show_menu()

    def exit_game(self):
        """Exit the game"""
        print("exiting_game")
        self.game_app.exit_game()

    def start_animation(self):
        """Start menu animations"""
        if hasattr(self.game_app, 'taskMgr'):
            self.game_app.taskMgr.add(self.animate_menu, "menu_animation")

    def animate_menu(self, task):
        """Animate menu elements"""
        if not self.is_active:
            return task.done

        # Use globalClock directly (it's available globally in Panda3D)
        dt = 0.016  # Approximate 60 FPS delta time
        self.animation_time += dt

        # Animate title (subtle glow effect)
        glow_intensity = 0.8 + 0.2 * math.sin(self.animation_time * 2)
        if self.title_text:
            self.title_text.setFg(Vec4(glow_intensity, glow_intensity * 0.8, glow_intensity * 0.4, 1))

        # Animate particles
        self.animate_particles(dt)

        return task.cont

    def animate_particles(self, dt):
        """Animate atmospheric particles with enhanced gothic effects"""
        self.particle_timer += dt

        for particle_data in self.particles:
            particle = particle_data['node']
            speed = particle_data['speed']
            amplitude = particle_data['amplitude']
            phase = particle_data['phase']
            pulse_speed = particle_data['pulse_speed']
            color_type = particle_data['color_type']

            # Floating motion
            x_offset = amplitude * math.sin(self.particle_timer * speed + phase)
            y_offset = amplitude * math.cos(self.particle_timer * speed * 0.7 + phase)

            # Get current position
            current_pos = particle.getPos()
            new_x = current_pos.x + x_offset * dt
            new_z = current_pos.z + y_offset * dt
            
            # Pulsing alpha effect
            pulse_alpha = 0.5 + 0.3 * math.sin(self.particle_timer * pulse_speed + phase)
            
            # Update particle color with pulsing effect
            r, g, b, base_alpha = color_type
            particle.setColor(r, g, b, base_alpha * pulse_alpha)
            
            particle.setPos(new_x, 0, new_z)

            # Wrap around screen edges with smooth transition
            if new_x > 2:
                particle.setX(-2)
            elif new_x < -2:
                particle.setX(2)

            if new_z > 1.5:
                particle.setZ(-1.5)
            elif new_z < -1.5:
                particle.setZ(1.5)

    def cleanup(self):
        """Clean up menu elements"""
        # Remove title
        if self.title_text:
            self.title_text.destroy()
            self.title_text = None

        if hasattr(self, 'subtitle_text'):
            self.subtitle_text.destroy()
            
        if hasattr(self, 'russian_text'):
            self.russian_text.destroy()
            
        # Clean up Cyrillic demo if it exists
        if hasattr(self, 'cyrillic_demo') and self.cyrillic_demo:
            self.cyrillic_demo.cleanup()
            self.cyrillic_demo = None

        # Remove menu options
        for text in self.menu_texts:
            text.destroy()
        self.menu_texts.clear()

        # Remove background and panel
        if self.background:
            self.background.removeNode()
            self.background = None
            
        if hasattr(self, 'menu_panel') and self.menu_panel:
            self.menu_panel.removeNode()
            self.menu_panel = None

        # Remove particles
        for particle_data in self.particles:
            particle_data['node'].removeNode()
        self.particles.clear()

        # Stop animation
        if hasattr(self.game_app, 'taskMgr'):
            self.game_app.taskMgr.remove("menu_animation")

    def handle_mouse_click(self):
        """Handle mouse click events in menu"""
        if hasattr(self.game_app, 'mouseWatcherNode') and self.game_app.mouseWatcherNode.hasMouse():
            mouse_pos = self.game_app.mouseWatcherNode.getMouse()

            # Check if click is on a menu option
            self.check_menu_click(mouse_pos)

            # Prevent multiple rapid clicks
            import time
            self.last_click_time = getattr(self, 'last_click_time', 0)
            current_time = time.time()
            if current_time - self.last_click_time < 0.2:  # 200ms cooldown
                return
            self.last_click_time = current_time

    def handle_mouse_release(self):
        """Handle mouse release events in menu"""
        print("DEBUG: Mouse release detected in main menu")

    def check_menu_click(self, mouse_pos):
        """Check if mouse click is on a menu option"""
        # Convert mouse coordinates to menu coordinates
        # Menu options are positioned around y = 0.2 to -0.4
        mouse_y = mouse_pos.getY()

        # More accurate y positions based on create_menu_options spacing
        start_y = 0.2
        spacing = -0.15
        option_positions = []
        for i in range(len(self.menu_options)):
            pos = start_y + (i * spacing)
            option_positions.append(pos)

        # Debug: print mouse position and option positions
        print(f"DEBUG: Mouse Y: {mouse_y}")
        for i, pos in enumerate(option_positions):
            print(f"DEBUG: Option {i} ({self.menu_options[i]}) at Y: {pos}")

        for i, pos in enumerate(option_positions):
            # Reduced tolerance for more precise clicking
            if abs(mouse_y - pos) < 0.08:  # More precise tolerance
                print(f"DEBUG: Clicked on option {i}: {self.menu_options[i]}")
                self.select_option(i)
                return

        print("DEBUG: No menu option clicked")

    def update(self, dt):
        """Update menu (called from main game loop)"""
        if not self.is_active:
            return

        # Check for mouse hover
        self.check_mouse_hover()

        # Handle any continuous updates here
        pass

    def check_mouse_hover(self):
        """Check if mouse is hovering over menu options"""
        if hasattr(self.game_app, 'mouseWatcherNode') and self.game_app.mouseWatcherNode.hasMouse():
            mouse_pos = self.game_app.mouseWatcherNode.getMouse()
            mouse_y = mouse_pos.getY()

            # Calculate menu option positions
            start_y = 0.2
            spacing = -0.15
            option_positions = []
            for i in range(len(self.menu_options)):
                pos = start_y + (i * spacing)
                option_positions.append(pos)

            # Check which option is being hovered
            new_hovered = -1
            for i, pos in enumerate(option_positions):
                if abs(mouse_y - pos) < 0.1:
                    new_hovered = i
                    break

            # Update hover state if changed
            if new_hovered != self.hovered_option:
                self.hovered_option = new_hovered
                self.update_selection()