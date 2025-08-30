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

class MainMenu(DirectObject.DirectObject):
    """
    Main menu system for the Dark Fantasy Game.
    Provides navigation between different game states.
    """

    def __init__(self, game_app):
        DirectObject.DirectObject.__init__(self)

        self.game_app = game_app
        self.is_active = False

        # Menu state
        self.selected_option = 0
        self.menu_options = [
            "New Game",
            "Load Game",
            "Settings",
            "Exit"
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

        # Settings
        self.title_scale = 0.15
        self.option_scale = 0.08
        self.selected_color = Vec4(1, 0.8, 0.2, 1)  # Gold
        self.normal_color = Vec4(0.8, 0.8, 0.8, 1)   # Light gray
        self.shadow_color = Vec4(0.2, 0.1, 0.3, 1)   # Dark purple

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
        """Create dark gothic background"""
        # Create a dark gradient background
        cm = CardMaker("menu_bg")
        cm.setFrame(-2, 2, -1.5, 1.5)

        self.background = self.game_app.render2d.attachNewNode(cm.generate())
        self.background.setPos(0, 0, 0)

        # Apply dark gradient texture
        if hasattr(self.game_app, 'asset_manager'):
            # Try to use shadow texture as background
            self.game_app.asset_manager.apply_texture_to_node(self.background, 'shadow')
        else:
            self.background.setColor(0.05, 0.02, 0.08, 1)  # Very dark purple

    def create_title(self):
        """Create the game title"""
        self.title_text = OnscreenText(
            text="DARK FANTASY",
            pos=(0, 0.6),
            scale=self.title_scale,
            fg=self.selected_color,
            align=TextNode.ACenter,
            font=None,
            shadow=(0.1, 0.05, 0.15, 1)
        )

        # Add subtitle
        self.subtitle_text = OnscreenText(
            text="The Gothic Realm",
            pos=(0, 0.45),
            scale=self.option_scale * 0.8,
            fg=self.normal_color,
            align=TextNode.ACenter,
            shadow=(0.05, 0.02, 0.08, 1)
        )

    def create_menu_options(self):
        """Create menu option texts"""
        start_y = 0.2
        spacing = -0.15

        for i, option in enumerate(self.menu_options):
            y_pos = start_y + (i * spacing)

            menu_text = OnscreenText(
                text=option,
                pos=(0, y_pos),
                scale=self.option_scale,
                fg=self.normal_color if i != self.selected_option else self.selected_color,
                align=TextNode.ACenter,
                shadow=(0.05, 0.02, 0.08, 1)
            )

            self.menu_texts.append(menu_text)

    def create_particles(self):
        """Create atmospheric particles for gothic atmosphere"""
        for i in range(20):
            # Create particle
            cm = CardMaker(f"particle_{i}")
            cm.setFrame(-0.01, 0.01, -0.01, 0.01)

            particle = self.game_app.render2d.attachNewNode(cm.generate())

            # Random position
            x = random.uniform(-1.8, 1.8)
            y = random.uniform(-1.2, 1.2)
            particle.setPos(x, 0, y)

            # Random color (subtle purple/blue particles)
            r = random.uniform(0.3, 0.6)
            g = random.uniform(0.1, 0.4)
            b = random.uniform(0.5, 0.9)
            particle.setColor(r, g, b, random.uniform(0.1, 0.3))

            # Store particle with animation data
            self.particles.append({
                'node': particle,
                'speed': random.uniform(0.5, 2.0),
                'amplitude': random.uniform(0.02, 0.08),
                'phase': random.uniform(0, 2 * math.pi)
            })

    def accept_inputs(self):
        """Accept user input for menu navigation"""
        print("DEBUG: Setting up main menu input handling")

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
        print("DEBUG: Mouse input handlers added to main menu")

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
        """Update visual selection of menu options"""
        for i, text in enumerate(self.menu_texts):
            if i == self.selected_option or i == self.hovered_option:
                text.setFg(self.selected_color)
                text.setScale(self.option_scale * 1.2)  # Slightly larger
            else:
                text.setFg(self.normal_color)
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
        elif selected == 2:  # Settings
            self.show_settings()
        elif selected == 3:  # Exit
            self.exit_game()

    def start_new_game(self):
        """Start a new game"""
        print("Starting new game...")
        self.hide_menu()
        # Start actual gameplay
        self.game_app.start_gameplay()

    def load_game(self):
        """Load a saved game"""
        print("Loading game... (not implemented)")
        # TODO: Implement save/load system
        # For now, just start new game
        self.start_new_game()

    def show_settings(self):
        """Show settings menu"""
        print("Showing settings... (not implemented)")
        # TODO: Implement settings menu
        # For now, just return to main menu
        # In a real implementation, this would show a settings submenu
        # For now, we'll just print a message and stay in main menu
        print("Settings menu not implemented yet. Press ESC to return to main menu.")

    def exit_game(self):
        """Exit the game"""
        print("Exiting game...")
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
        """Animate atmospheric particles"""
        self.particle_timer += dt

        for particle_data in self.particles:
            particle = particle_data['node']
            speed = particle_data['speed']
            amplitude = particle_data['amplitude']
            phase = particle_data['phase']

            # Floating motion
            x_offset = amplitude * math.sin(self.particle_timer * speed + phase)
            y_offset = amplitude * math.cos(self.particle_timer * speed * 0.7 + phase)

            # Get current position
            current_pos = particle.getPos()
            particle.setPos(current_pos.x + x_offset * dt, 0, current_pos.z + y_offset * dt)

            # Wrap around screen edges
            if current_pos.x > 2:
                particle.setX(-2)
            elif current_pos.x < -2:
                particle.setX(2)

            if current_pos.z > 1.5:
                particle.setZ(-1.5)
            elif current_pos.z < -1.5:
                particle.setZ(1.5)

    def cleanup(self):
        """Clean up menu elements"""
        # Remove title
        if self.title_text:
            self.title_text.destroy()
            self.title_text = None

        if hasattr(self, 'subtitle_text'):
            self.subtitle_text.destroy()

        # Remove menu options
        for text in self.menu_texts:
            text.destroy()
        self.menu_texts.clear()

        # Remove background
        if self.background:
            self.background.removeNode()
            self.background = None

        # Remove particles
        for particle_data in self.particles:
            particle_data['node'].removeNode()
        self.particles.clear()

        # Stop animation
        if hasattr(self.game_app, 'taskMgr'):
            self.game_app.taskMgr.remove("menu_animation")

    def handle_mouse_click(self):
        """Handle mouse click events in menu"""
        print("DEBUG: Mouse click detected in main menu")
        if hasattr(self.game_app, 'mouseWatcherNode') and self.game_app.mouseWatcherNode.hasMouse():
            mouse_pos = self.game_app.mouseWatcherNode.getMouse()
            print(f"DEBUG: Mouse position: {mouse_pos}")

            # Check if click is on a menu option
            self.check_menu_click(mouse_pos)
        else:
            print("DEBUG: Mouse watcher node not available or no mouse detected")

    def handle_mouse_release(self):
        """Handle mouse release events in menu"""
        print("DEBUG: Mouse release detected in main menu")

    def check_menu_click(self, mouse_pos):
        """Check if mouse click is on a menu option"""
        # Convert mouse coordinates to menu coordinates
        # Menu options are positioned around y = 0.2 to -0.4
        mouse_y = mouse_pos.getY()

        print(f"DEBUG: Checking menu click at y={mouse_y}")

        # More accurate y positions based on create_menu_options spacing
        start_y = 0.2
        spacing = -0.15
        option_positions = []
        for i in range(len(self.menu_options)):
            pos = start_y + (i * spacing)
            option_positions.append(pos)

        print(f"DEBUG: Menu option positions: {option_positions}")

        for i, pos in enumerate(option_positions):
            # Larger tolerance for easier clicking
            if abs(mouse_y - pos) < 0.1:  # Increased tolerance
                print(f"DEBUG: Menu option {i} ({self.menu_options[i]}) clicked")
                self.select_option(i)
                return

        print("DEBUG: Mouse click not on any menu option")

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
                if self.hovered_option >= 0:
                    print(f"DEBUG: Mouse hovering over option {self.hovered_option} ({self.menu_options[self.hovered_option]})")