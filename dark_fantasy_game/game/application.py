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
    BitMask32, CardMaker, Fog
)
from direct.gui.OnscreenText import OnscreenText
from panda3d.core import WindowProperties, TextNode
import sys
import math

# Import game systems
from player.controller import PlayerController
from player.camera import FirstPersonCamera
from level.dungeon import DungeonManager
from level.atmosphere import AtmosphereSystem
from ui.gothic_hud import GothicHUD
from ui.main_menu import MainMenu
from magic.spells import MagicSystem
from combat.weapons import CombatSystem
from creatures.ai import CreatureManager
from audio.system import AudioSystem
from assets.manager import AssetManager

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
        
        # Game state
        self.game_running = True
        self.debug_mode = False
        self.game_state = "menu"  # "menu" or "playing"
        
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
        # self.disableMouse()  # Commented out to allow mouse input
        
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
        print("DEBUG: Initializing collision detection system")

        # Create collision traverser
        self.collision_traverser = CollisionTraverser()
        self.collision_traverser.setRespectPrevTransform(False)

        # Enable collision traverser
        base.cTrav = self.collision_traverser
        print(f"DEBUG: Collision traverser created and assigned to base.cTrav: {base.cTrav}")

        # Enable collision debug visualization (for development)
        if self.debug_mode:
            self.collision_traverser.showCollisions(render)
            print("DEBUG: Collision visualization enabled")
            
    def init_game_systems(self):
        """Initialize all game systems"""
        print("Initializing game systems...")
        
        # Initialize player systems
        self.camera_system = FirstPersonCamera(self.camera, self.render)
        self.player_controller = PlayerController(
            self.camera_system, 
            self.collision_traverser,
            self.render
        )
        
        # Initialize asset manager first
        self.asset_manager = AssetManager(self.loader, self.render)

        # Initialize level management with asset manager and collision traverser
        self.dungeon_manager = DungeonManager(self.render, self.loader, self.asset_manager, self.collision_traverser)
        self.atmosphere_system = AtmosphereSystem(self.render)
        
        # Initialize audio system first
        self.audio_system = AudioSystem(self.render, self.loader)
        
        # Initialize combat and magic systems with audio
        self.magic_system = MagicSystem(self.render, self.collision_traverser, self.audio_system)
        self.combat_system = CombatSystem(self.render, self.collision_traverser, self.audio_system)
        
        # Initialize creature AI system with audio
        self.creature_manager = CreatureManager(
            self.render, 
            self.collision_traverser,
            self.player_controller,
            self.audio_system
        )
        
    def init_ui(self):
        """Initialize user interface systems"""
        print("Initializing gothic UI...")

        # Initialize main menu
        self.main_menu = MainMenu(self)

        # Initialize HUD
        self.hud = GothicHUD()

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
        
        # Accept mouse events for camera control
        self.accept("mouse1", self.player_controller.on_mouse_click)
        self.accept("mouse1-up", self.player_controller.on_mouse_release)
        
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
        """Start the actual gameplay"""
        print("Entering the dark fantasy realm...")

        # Load the initial dungeon level
        self.dungeon_manager.load_dungeon("starter_crypt")

        # Start the main game loop task
        self.taskMgr.add(self.game_loop_task, "main_game_loop")

        # Enable game systems
        self.player_controller.enable()
        self.atmosphere_system.start_effects()
        self.audio_system.start_ambient_atmosphere()

        # Change state to playing
        self.game_state = "playing"

        print("Game initialization complete. Use WASD to move, mouse to look around.")
        print("Press ESC to exit, F1 for debug mode, F11 for fullscreen.")
        
    def game_loop_task(self, task):
        """Main game loop task that runs every frame"""
        dt = globalClock.getDt()

        if not self.game_running:
            return task.done

        # Perform collision detection
        self.collision_traverser.traverse(self.render)

        # Update game systems based on current state
        if self.game_state == "playing":
            # Update all game systems
            self.player_controller.update(dt)
            self.magic_system.update(dt)
            self.combat_system.update(dt)
            self.creature_manager.update(dt)
            self.atmosphere_system.update(dt)
            self.hud.update(dt)
        elif self.game_state == "menu":
            # Update menu
            if hasattr(self, 'main_menu'):
                self.main_menu.update(dt)

        # Audio system doesn't need regular updates for placeholder implementation
        # In a real implementation, it would update 3D audio positions

        # Update HUD with player stats
        self.update_hud_data()

        return task.cont
        
    def update_hud_data(self):
        """Update HUD with current game data"""
        if hasattr(self, 'hud') and hasattr(self, 'player_controller'):
            # Update health and mana from player controller
            self.hud.update_health(self.player_controller.health)
            self.hud.update_mana(self.player_controller.mana)
            
            # Update active weapon info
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
        self.game_running = False

        # Hide menu if active
        if hasattr(self, 'main_menu') and self.main_menu.is_active:
            self.main_menu.hide_menu()

        # Cleanup systems if they exist
        if hasattr(self, 'player_controller'):
            self.player_controller.disable()
        if hasattr(self, 'atmosphere_system'):
            self.atmosphere_system.stop_effects()
        if hasattr(self, 'audio_system'):
            self.audio_system.stop_ambient_sounds()

        # Exit application
        sys.exit(0)
        
    def cleanup(self):
        """Cleanup resources before shutting down"""
        print("Cleaning up dark fantasy resources...")
        
        # Cleanup game systems
        if hasattr(self, 'player_controller'):
            self.player_controller.cleanup()
        if hasattr(self, 'creature_manager'):
            self.creature_manager.cleanup()
        if hasattr(self, 'atmosphere_system'):
            self.atmosphere_system.cleanup()
        if hasattr(self, 'audio_system'):
            self.audio_system.cleanup()
        if hasattr(self, 'asset_manager'):
            self.asset_manager.cleanup()
            
        # Call parent cleanup
        ShowBase.destroy(self)