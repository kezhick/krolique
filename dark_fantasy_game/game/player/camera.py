"""
First-Person Camera System
Handles camera movement, mouse look, and first-person perspective for the dark fantasy game.
"""

from panda3d.core import Vec3, Point3, BitMask32, WindowProperties
from direct.showbase import DirectObject
import math
from config.manager import ConfigManager

class FirstPersonCamera(DirectObject.DirectObject):
    """
    First-person camera system with mouse look functionality.
    Provides smooth camera rotation and movement for dark fantasy exploration.
    """
    
    def __init__(self, camera_node, render_node):
        DirectObject.DirectObject.__init__(self)
        
        self.camera = camera_node
        self.render = render_node
        
        # Load controls from config
        self.config_manager = ConfigManager('dark_fantasy_game/game/config/controls.json')
        
        # Camera settings
        self.mouse_sensitivity = 0.2
        self.pitch_limit = 89.0  # Maximum vertical look angle (degrees)
        
        # Camera state
        self.pitch = 0.0  # Vertical rotation (up/down)
        self.yaw = 0.0    # Horizontal rotation (left/right)
        
        # Camera position offset from player
        self.eye_height = 1.7  # Height above ground
        self.camera_offset = Vec3(0, 0, self.eye_height)
        
        # Mouse state
        self.mouse_enabled = False
        self.last_mouse_x = 0
        self.last_mouse_y = 0
        self.center_x = 0
        self.center_y = 0
        
        # Setup camera
        self.setup_camera()
        
        # Setup input
        self.setup_input()
        
    def setup_camera(self):
        """Initialize camera settings and properties"""
        # Set camera field of view for immersive feel
        if hasattr(base, 'camLens'):
            lens = base.camLens
            lens.setFov(75)  # 75 degree field of view
            lens.setNear(0.1)  # Near clipping plane
            lens.setFar(500.0)  # Far clipping plane
        
        # Get window center for mouse movement
        if hasattr(base, 'win') and base.win:
            props = base.win.getProperties()
            self.center_x = props.getXSize() // 2
            self.center_y = props.getYSize() // 2
            
    def setup_input(self):
        """Setup input handling for camera controls"""
        toggle_mouse_look_key = self.config_manager.get_setting("camera", "toggle_mouse_look")
        if toggle_mouse_look_key:
            self.accept(toggle_mouse_look_key, self.toggle_mouse_look)
            
    def toggle_mouse_look(self):
        """Toggle mouse look functionality"""
        self.mouse_enabled = not self.mouse_enabled
        
        props = WindowProperties()
        if self.mouse_enabled:
            props.setCursorHidden(True)
            props.setMouseMode(WindowProperties.M_confined)
            self.accept("mouse-move", self.on_mouse_move)
            if base.mouseWatcherNode.hasMouse():
                base.win.movePointer(0, self.center_x, self.center_y)
        else:
            props.setCursorHidden(False)
            props.setMouseMode(WindowProperties.M_absolute)
            self.ignore("mouse-move")
            
        base.win.requestProperties(props)

    def enable_mouse_look(self):
        """Enable mouse look functionality"""
        if not self.mouse_enabled:
            self.toggle_mouse_look()
        
    def disable_mouse_look(self):
        """Disable mouse look functionality"""
        if self.mouse_enabled:
            self.toggle_mouse_look()
        
    def on_mouse_move(self):
        """Handle mouse movement for camera rotation"""
        if not self.mouse_enabled:
            return
            
        # Get mouse position
        if base.mouseWatcherNode.hasMouse():
            mouse_x = base.mouseWatcherNode.getMouseX()
            mouse_y = base.mouseWatcherNode.getMouseY()
            
            # Convert normalized coordinates to pixel coordinates
            if hasattr(base, 'win') and base.win:
                props = base.win.getProperties()
                pixel_x = int((mouse_x + 1) * props.getXSize() / 2)
                pixel_y = int((mouse_y + 1) * props.getYSize() / 2)
                
                # Calculate delta from center
                delta_x = pixel_x - self.center_x
                delta_y = pixel_y - self.center_y
                
                # Apply mouse sensitivity
                self.yaw -= delta_x * self.mouse_sensitivity
                self.pitch += delta_y * self.mouse_sensitivity
                
                # Clamp pitch to prevent over-rotation
                self.pitch = max(-self.pitch_limit, min(self.pitch_limit, self.pitch))
                
                # Wrap yaw to keep it in 0-360 range
                if self.yaw < 0:
                    self.yaw += 360
                elif self.yaw >= 360:
                    self.yaw -= 360
                    
                # Recenter mouse
                base.win.movePointer(0, self.center_x, self.center_y)
                
                # Update camera rotation
                self.update_camera_rotation()
                
    def update_camera_rotation(self):
        """Update camera rotation based on pitch and yaw"""
        # Apply rotation to camera
        self.camera.setHpr(self.yaw, self.pitch, 0)
        
    def set_position(self, position):
        """Set the camera position in world space"""
        # Add eye height offset
        camera_pos = position + self.camera_offset
        self.camera.setPos(camera_pos)
        
    def get_position(self):
        """Get the current camera position"""
        return self.camera.getPos()
        
    def get_forward_vector(self):
        """Get the camera's forward direction vector"""
        # Convert camera rotation to forward vector
        yaw_rad = math.radians(self.yaw)
        pitch_rad = math.radians(self.pitch)
        
        # Calculate forward vector from spherical coordinates
        forward_x = math.sin(yaw_rad) * math.cos(pitch_rad)
        forward_y = math.cos(yaw_rad) * math.cos(pitch_rad)
        forward_z = -math.sin(pitch_rad)
        
        return Vec3(forward_x, forward_y, forward_z)
        
    def get_right_vector(self):
        """Get the camera's right direction vector"""
        # Right vector is perpendicular to forward on the horizontal plane
        yaw_rad = math.radians(self.yaw + 90)  # Add 90 degrees for right
        
        right_x = math.sin(yaw_rad)
        right_y = math.cos(yaw_rad)
        right_z = 0  # No vertical component for strafe
        
        return Vec3(right_x, right_y, right_z)
        
    def get_up_vector(self):
        """Get the camera's up direction vector"""
        return Vec3(0, 0, 1)  # World up vector
        
    def look_at(self, target_pos):
        """Make camera look at a specific position"""
        current_pos = self.get_position()
        
        # Calculate direction to target
        direction = target_pos - current_pos
        direction.normalize()
        
        # Calculate yaw (horizontal rotation)
        self.yaw = math.degrees(math.atan2(direction.x, direction.y))
        
        # Calculate pitch (vertical rotation)
        horizontal_distance = math.sqrt(direction.x**2 + direction.y**2)
        self.pitch = -math.degrees(math.atan2(direction.z, horizontal_distance))
        
        # Clamp pitch
        self.pitch = max(-self.pitch_limit, min(self.pitch_limit, self.pitch))
        
        # Update camera rotation
        self.update_camera_rotation()
        
    def set_sensitivity(self, sensitivity):
        """Set mouse sensitivity"""
        self.mouse_sensitivity = max(0.01, min(2.0, sensitivity))
        
    def set_pitch_limit(self, limit):
        """Set the maximum pitch angle (vertical look limit)"""
        self.pitch_limit = max(45.0, min(89.0, limit))
        
    def set_eye_height(self, height):
        """Set the camera height above the ground"""
        self.eye_height = max(0.5, min(3.0, height))
        self.camera_offset = Vec3(0, 0, self.eye_height)
        
    def reset_rotation(self):
        """Reset camera rotation to default (looking forward)"""
        self.pitch = 0.0
        self.yaw = 0.0
        self.update_camera_rotation()
        
    def get_yaw(self):
        """Get current yaw (horizontal rotation) in degrees"""
        return self.yaw
        
    def get_pitch(self):
        """Get current pitch (vertical rotation) in degrees"""
        return self.pitch
        
    def set_yaw(self, yaw):
        """Set yaw (horizontal rotation) in degrees"""
        self.yaw = yaw % 360
        self.update_camera_rotation()
        
    def set_pitch(self, pitch):
        """Set pitch (vertical rotation) in degrees"""
        self.pitch = max(-self.pitch_limit, min(self.pitch_limit, pitch))
        self.update_camera_rotation()
        
    def add_yaw(self, delta_yaw):
        """Add to current yaw rotation"""
        self.yaw = (self.yaw + delta_yaw) % 360
        self.update_camera_rotation()
        
    def add_pitch(self, delta_pitch):
        """Add to current pitch rotation"""
        new_pitch = self.pitch + delta_pitch
        self.pitch = max(-self.pitch_limit, min(self.pitch_limit, new_pitch))
        self.update_camera_rotation()
        
    def cleanup(self):
        """Cleanup camera system"""
        self.disable_mouse_look()
        self.ignoreAll()