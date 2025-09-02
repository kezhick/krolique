"""
Dark Fantasy Game Application
Main game application class that handles initialization, game loop, and system management.
"""

from direct.showbase.ShowBase import ShowBase
from direct.task import Task
from panda3d.core import (
    WindowProperties, loadPrcFileData,
    AmbientLight, DirectionalLight,
    Vec4, Vec3, CollisionTraverser,
    CollisionNode, CollisionSphere,
    BitMask32, CardMaker, Fog, TextNode
)
from direct.gui.OnscreenText import OnscreenText
import sys
import math

# Import game systems
from player.controller import PlayerController
from player.camera import FirstPersonCamera
from level.dungeon import DungeonManager
from level.atmosphere import AtmosphereSystem
from ui.gothic_hud import GothicHUD
from ui.main_menu import MainMenu
from ui.cyrillic_demo import CyrillicDemo
from ui.loading_screen import LoadingScreen
from magic.spells import MagicSystem
from combat.weapons import CombatSystem
from creatures.ai import CreatureManager
from audio.system import AudioSystem
from assets.manager import AssetManager
from locales.manager import LocalizationManager

class DarkFantasyGame(ShowBase):
    """
    Main game application class for the Dark Fantasy Game.
    Manages all game systems, initialization, and the main game loop.
    """
    
    def __init__(self):
        # Configure Panda3D settings before initialization
        self.configure_panda3d()
        
        # Initialize ShowBase
        ShowBase.__init__(self)
        
        # Initialize localization system
        self.localization_manager = LocalizationManager()

        # Game state
        self.game_running = True
        self.debug_mode = False
        self.game_state = "menu"  # "menu", "loading", or "playing"
        
        # Initialize core systems
        self.init_graphics()
        self.init_collision_system()
        self.init_game_systems()
        self.init_ui()
        self.init_controls()
        
        # Start the game
        self.start_game()
        
    def configure_panda3d(self):
        """Configure Panda3D settings before initialization"""
        # Window settings
        loadPrcFileData("", "window-title Dark Fantasy Game")
        loadPrcFileData("", "win-size 1280 720")
        loadPrcFileData("", "fullscreen false")
        loadPrcFileData("", "show-frame-rate-meter true")
        
        # Rendering settings
        loadPrcFileData("", "basic-shaders-only false")
        loadPrcFileData("", "hardware-animated-vertices true")
        
        # Audio settings
        loadPrcFileData("", "audio-library-name p3openal_audio")
        
    def init_graphics(self):
        """Initialize graphics settings and lighting"""
        print("Initializing dark gothic graphics...")
        
        # Keep mouse enabled for our custom camera system
        # Mouse control is handled by the camera system
        
        # Set background color to dark
        self.setBackgroundColor(0.02, 0.02, 0.05, 1)  # Very dark blue
        
        # Initialize lighting system
        self.setup_lighting()
        
        # Initialize atmospheric effects
        self.setup_atmosphere()
        
    def setup_lighting(self):
        """Setup gothic lighting system"""
        # Ambient light (very low for dark atmosphere)
        ambient_light = AmbientLight('ambient_light')
        ambient_light.setColor(Vec4(0.1, 0.05, 0.15, 1))  # Dark purple ambient
        self.ambient_light_np = self.render.attachNewNode(ambient_light)
        self.render.setLight(self.ambient_light_np)
        
        # Directional light (simulating moonlight)
        directional_light = DirectionalLight('moon_light')
        directional_light.setColor(Vec4(0.3, 0.35, 0.4, 1))  # Cool moonlight
        directional_light.setDirection(Vec3(-1, -1, -1))
        self.directional_light_np = self.render.attachNewNode(directional_light)
        self.render.setLight(self.directional_light_np)
        
    def setup_atmosphere(self):
        """Setup atmospheric effects like fog"""
        # Gothic fog for atmosphere
        fog = Fog('dungeon_fog')
        fog.setColor(0.02, 0.02, 0.05)  # Dark blue fog
        fog.setExpDensity(0.01)  # Light fog density
        self.render.setFog(fog)
        
    def init_collision_system(self):
        """Initialize collision detection system"""
        # Create collision traverser
        self.collision_traverser = CollisionTraverser()
        self.collision_traverser.setRespectPrevTransform(False)

        # Enable collision traverser
        base.cTrav = self.collision_traverser

        # Enable collision debug visualization (for development)
        if self.debug_mode:
            self.collision_traverser.showCollisions(render)
            
    def init_game_systems(self):
        """Initialize all game systems"""
        print("Initializing game systems...")

        try:
            # Initialize asset manager first
            self.asset_manager = AssetManager(self.loader, self.render)

            # Initialize audio system
            self.audio_system = AudioSystem(self.render, self.loader)

            # Initialize level management with asset manager and collision traverser
            self.dungeon_manager = DungeonManager(self.render, self.loader, self.asset_manager, self.collision_traverser)
            self.atmosphere_system = AtmosphereSystem(self.render)

            # Initialize player systems first
            self.camera_system = FirstPersonCamera(self.camera, self.render)
            self.player_controller = PlayerController(
                self.camera_system,
                self.collision_traverser,
                self.render
            )

            # Initialize creature AI system first (needed by magic and combat systems)
            self.creature_manager = CreatureManager(
                self.render,
                self.collision_traverser,
                self.player_controller,
                self.audio_system,
                self.asset_manager
            )

            # Initialize combat and magic systems with audio and references
            self.magic_system = MagicSystem(self.render, self.collision_traverser, self.audio_system, self.creature_manager)
            self.combat_system = CombatSystem(self.render, self.collision_traverser, self.audio_system, self.creature_manager, self.player_controller)

            # Update player controller with system references
            self.player_controller.magic_system = self.magic_system
            self.player_controller.combat_system = self.combat_system
        except Exception as e:
            print(f"Error initializing game systems: {e}")
            raise
        
    def init_ui(self):
        """Initialize user interface systems"""
        print("Initializing gothic UI...")

        # Initialize main menu
        self.main_menu = MainMenu(self)

        # Initialize loading screen
        self.loading_screen = LoadingScreen(self, self.render, self.loader)

        # Initialize HUD
        self.hud = GothicHUD(self, self.combat_system, self.magic_system)

        # Debug text (if debug mode enabled)
        if self.debug_mode:
            self.debug_text = OnscreenText(
                text="Debug Mode Active",
                pos=(-1.3, 0.9),
                scale=0.05,
                fg=(1, 1, 0, 1),  # Yellow text
                align=TextNode.ALeft
            )
            
    def init_controls(self):
        """Initialize input controls"""
        print("Initializing dark arts controls...")
        
        # Accept key events
        self.accept("escape", self.exit_game)
        self.accept("f1", self.toggle_debug)
        self.accept("f11", self.toggle_fullscreen)
        
        # Mouse events are handled by player controller when enabled
        # No need to accept mouse1 here to avoid conflicts
        
    def start_game(self):
        """Start the game - show menu first"""
        print("Starting Dark Fantasy Game...")

        if self.game_state == "menu":
            # Show main menu
            self.main_menu.show_menu()
            print("Main menu displayed. Use arrow keys or WASD to navigate, ENTER to select.")
        else:
            # Start actual gameplay
            self.start_gameplay()

    def start_gameplay(self):
        """Start the actual gameplay with loading screen"""
        print("Entering the dark fantasy realm...")

        # Reset systems for new game
        if hasattr(self, 'creature_manager') and self.creature_manager:
            self.creature_manager.cleanup()

        # Change to loading state
        self.game_state = "loading"

        # Show loading screen
        self.loading_screen.show_loading_screen("GENERATING DUNGEON...")

        # Start the main game loop task
        self.taskMgr.add(self.game_loop_task, "main_game_loop")

        # Start dungeon loading process
        self.taskMgr.add(self.load_dungeon_task, "dungeon_loading")

    def load_dungeon_task(self, task):
        """Task to load dungeon with progress updates"""
        # Load the initial dungeon level
        self.dungeon_manager.load_dungeon("starter_crypt")

        # Update loading progress
        self.loading_screen.update_progress(1.0)

        # Complete loading
        self.finish_loading()

        return task.done

    def finish_loading(self):
        """Complete the loading process and start gameplay"""
        # Update loading progress to complete
        self.loading_screen.update_progress(1.0)

        # Hide loading screen after a brief delay
        self.taskMgr.doMethodLater(1.0, self._complete_loading, "complete_loading")

    def _complete_loading(self, task):
        """Internal method to complete loading"""
        # Hide loading screen
        self.loading_screen.hide_loading_screen()

        # Force collision traversal to ensure all collision geometry is processed
        print("Processing collision geometry...")
        self.collision_traverser.traverse(self.render)
        
        # Add delay task to spawn player after collision system is ready
        self.taskMgr.doMethodLater(0.5, self._spawn_player, "spawn_player")

        return task.done
        
    def _spawn_player(self, task):
        """Spawn player after collision system is ready"""
        # Set player to spawn position
        if self.dungeon_manager and self.player_controller:
            spawn_pos = self.dungeon_manager.get_spawn_position()
            print(f"Setting player spawn position: {spawn_pos}")
            
            # Ensure collision traversal is complete before positioning
            self.collision_traverser.traverse(self.render)
            
            self.player_controller.set_position(spawn_pos)
            print(f"Player spawned at position: {spawn_pos}")

        # Enable game systems
        self.player_controller.enable()
        self.atmosphere_system.start_effects()
        self.audio_system.start_ambient_atmosphere()

        # Change state to playing
        self.game_state = "playing"

        print("Game initialization complete. Use WASD to move, mouse to look around.")
        print("Press ESC to exit, F1 for debug mode, F11 for fullscreen.")

        return task.done
        
    def game_loop_task(self, task):
        """Main game loop task that runs every frame"""
        try:
            dt = globalClock.getDt()

            if not self.game_running:
                return task.done

            # Perform collision detection
            self.collision_traverser.traverse(self.render)

            # Update game systems based on current state
            if self.game_state == "playing":
                # Update all game systems
                if self.player_controller:
                    self.player_controller.update(dt)
                if self.magic_system:
                    self.magic_system.update(dt)
                if self.combat_system:
                    self.combat_system.update(dt)
                if self.creature_manager:
                    self.creature_manager.update(dt)
                if self.atmosphere_system:
                    self.atmosphere_system.update(dt)
                if self.hud:
                    self.hud.update(dt)
                    # Update HUD with current weapon info
                    if self.combat_system:
                        weapon = self.combat_system.get_active_weapon()
                        if weapon:
                            self.hud.update_weapon_info(weapon.name)
            elif self.game_state == "loading":
                # Update loading screen
                if self.loading_screen:
                    self.loading_screen.update(dt)
            elif self.game_state == "menu":
                # Update menu
                if self.main_menu:
                    self.main_menu.update(dt)

            # Audio system doesn't need regular updates for placeholder implementation
            # In a real implementation, it would update 3D audio positions

            # Update HUD with player stats
            self.update_hud_data()

            return task.cont
        except Exception as e:
            print(f"Error in game loop: {e}")
            # Continue running despite errors to prevent crashes
            return task.cont
        
    def update_hud_data(self):
        """Update HUD with current game data"""
        if self.hud and self.player_controller:
            # Update health and mana from player controller
            self.hud.update_health(self.player_controller.health)
            self.hud.update_mana(self.player_controller.mana)

            # Update active weapon info
            if self.combat_system:
                active_weapon = self.combat_system.get_active_weapon()
                if active_weapon:
                    self.hud.update_weapon_info(active_weapon.name)
                
    def toggle_debug(self):
        """Toggle debug mode"""
        self.debug_mode = not self.debug_mode
        
        if self.debug_mode:
            print("Debug mode enabled")
            # Show collision geometry
            self.collision_traverser.showCollisions(self.render)
        else:
            print("Debug mode disabled")
            # Hide collision geometry
            self.collision_traverser.hideCollisions()
            
    def toggle_fullscreen(self):
        """Toggle fullscreen mode"""
        props = WindowProperties()
        props.setFullscreen(not self.win.isFullscreen())
        self.win.requestProperties(props)
        
    def exit_game(self):
        """Exit the game gracefully"""
        print("Exiting the dark fantasy realm...")

        # Save game state
        self.save_game()

        self.game_running = False

        # Hide menu if active
        if self.main_menu and self.main_menu.is_active:
            self.main_menu.hide_menu()

        # Cleanup systems if they exist
        if self.player_controller:
            self.player_controller.disable()
        if self.atmosphere_system:
            self.atmosphere_system.stop_effects()
        if self.audio_system:
            self.audio_system.stop_ambient_sounds()
        if self.loading_screen:
            self.loading_screen.hide_loading_screen()

        # Exit application
        sys.exit(0)

    def save_game(self):
        """Save current game state"""
        try:
            save_file = "save_game.txt"
            with open(save_file, 'w') as f:
                f.write("game_saved\n")
                if self.player_controller:
                    f.write(f"health:{self.player_controller.health}\n")
                    f.write(f"mana:{self.player_controller.mana}\n")
                f.write("timestamp:" + str(__import__('time').time()) + "\n")
            print("Game saved successfully!")
        except Exception as e:
            print(f"Error saving game: {e}")

    def translate(self, key):
        """Translate a key using the localization manager."""
        return self.localization_manager.translate(key)

    def set_language(self, lang):
        """Set the current language for localization."""
        self.localization_manager.set_language(lang)
        
    def cleanup(self):
        """Cleanup resources before shutting down"""
        print("Cleaning up dark fantasy resources...")

        # Cleanup game systems
        if self.player_controller:
            self.player_controller.cleanup()
        if self.creature_manager:
            self.creature_manager.cleanup()
        if self.atmosphere_system:
            self.atmosphere_system.cleanup()
        if self.audio_system:
            self.audio_system.cleanup()
        if self.asset_manager:
            self.asset_manager.cleanup()
        if self.loading_screen:
            self.loading_screen.cleanup()

        # Call parent cleanup
        ShowBase.destroy(self)