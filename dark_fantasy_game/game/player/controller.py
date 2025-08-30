"""
Player Controller System
Handles player movement, input processing, physics integration, and player stats for the dark fantasy game.
"""

from panda3d.core import (
    Vec3, Point3, CollisionNode, CollisionSphere, CollisionRay,
    CollisionHandlerPusher, CollisionHandlerQueue, BitMask32
)
from direct.showbase import DirectObject
import math

class PlayerController(DirectObject.DirectObject):
    """
    Player controller that handles movement, input, physics, and player stats.
    Integrates with the first-person camera system for immersive gameplay.
    """
    
    def __init__(self, camera_system, collision_traverser, render_node):
        DirectObject.DirectObject.__init__(self)
        
        self.camera_system = camera_system
        self.collision_traverser = collision_traverser
        self.render = render_node
        
        # Player stats
        self.max_health = 100
        self.health = self.max_health
        self.max_mana = 100
        self.mana = self.max_mana
        self.mana_regen_rate = 10  # Mana per second
        
        # Movement settings
        self.movement_speed = 5.0  # Units per second
        self.sprint_multiplier = 1.5
        self.is_sprinting = False
        
        # Position and physics
        self.position = Point3(0, 0, 0)
        self.velocity = Vec3(0, 0, 0)
        self.is_on_ground = True
        self.gravity = -20.0  # Units per second squared
        
        # Input state
        self.key_map = {
            "forward": False,
            "backward": False,
            "left": False,
            "right": False,
            "sprint": False,
            "jump": False
        }
        
        # Create player collision geometry
        self.setup_collision()
        
        # Setup input handling
        self.setup_input()
        
        # Player state
        self.enabled = False
        
    def setup_collision(self):
        """Setup collision detection for the player"""
        print("DEBUG: Setting up player collision detection")

        # Create player collision node with smaller radius to prevent clipping
        self.collision_node = CollisionNode('player')
        self.collision_node.addSolid(CollisionSphere(0, 0, 1, 0.15))  # Reduced radius from 0.3 to 0.15
        self.collision_node_path = self.render.attachNewNode(self.collision_node)
        self.collision_node_path.setPos(self.position)

        # Set collision mask - player body collision
        self.collision_node.setFromCollideMask(BitMask32.bit(0))  # Player body layer
        self.collision_node.setIntoCollideMask(BitMask32.allOff())
        print(f"DEBUG: Player collision node created with from_mask={self.collision_node.getFromCollideMask()}, into_mask={self.collision_node.getIntoCollideMask()}")

        # Create collision handler for pushing (prevents walking through walls)
        self.collision_handler_pusher = CollisionHandlerPusher()
        self.collision_handler_pusher.addCollider(
            self.collision_node_path,
            self.collision_node_path
        )
        self.collision_traverser.addCollider(
            self.collision_node_path,
            self.collision_handler_pusher
        )
        print("DEBUG: Player collision handler pusher added to traverser")

        # Create ground detection sphere at the bottom of the player
        self.ground_sphere = CollisionSphere(0, 0, -0.3, 0.1)  # Smaller, closer to player feet

        self.ground_col_node = CollisionNode('ground_sphere')
        self.ground_col_node.addSolid(self.ground_sphere)
        self.ground_col_node.setFromCollideMask(BitMask32.bit(1))  # Player feet layer
        self.ground_col_node.setIntoCollideMask(BitMask32.allOff())

        self.ground_col_node_path = self.collision_node_path.attachNewNode(self.ground_col_node)

        # Ground collision handler
        self.ground_handler = CollisionHandlerQueue()
        self.collision_traverser.addCollider(
            self.ground_col_node_path,
            self.ground_handler
        )
        print("DEBUG: Ground collision ray and handler set up")
        
    def setup_input(self):
        """Setup input handling for player movement and actions"""
        # Movement keys
        self.accept("w", self.set_key, ["forward", True])
        self.accept("w-up", self.set_key, ["forward", False])
        self.accept("s", self.set_key, ["backward", True])
        self.accept("s-up", self.set_key, ["backward", False])
        self.accept("a", self.set_key, ["left", True])
        self.accept("a-up", self.set_key, ["left", False])
        self.accept("d", self.set_key, ["right", True])
        self.accept("d-up", self.set_key, ["right", False])
        
        # Sprint
        self.accept("lshift", self.set_key, ["sprint", True])
        self.accept("lshift-up", self.set_key, ["sprint", False])
        
        # Jump (if needed)
        self.accept("space", self.set_key, ["jump", True])
        self.accept("space-up", self.set_key, ["jump", False])
        
        # Magic casting
        self.accept("mouse1", self.cast_primary_spell)
        self.accept("mouse3", self.cast_secondary_spell)
        
        # Weapon switching
        self.accept("1", self.switch_weapon, [0])
        self.accept("2", self.switch_weapon, [1])
        self.accept("3", self.switch_weapon, [2])
        
        # Interaction
        self.accept("e", self.interact)
        
    def set_key(self, key, value):
        """Update the key state"""
        if key in self.key_map:
            self.key_map[key] = value
            
    def enable(self):
        """Enable player controller"""
        self.enabled = True
        self.camera_system.enable_mouse_look()
        print("Player controller enabled - use WASD to move, mouse to look")
        
    def disable(self):
        """Disable player controller"""
        self.enabled = False
        self.camera_system.disable_mouse_look()
        
        # Reset all keys
        for key in self.key_map:
            self.key_map[key] = False
            
    def update(self, dt):
        """Update player controller every frame"""
        if not self.enabled:
            return
            
        # Update movement
        self.update_movement(dt)
        
        # Update physics
        self.update_physics(dt)
        
        # Update position
        self.update_position(dt)
        
        # Update camera
        self.camera_system.set_position(self.position)
        
        # Update stats
        self.update_stats(dt)
        
        # Check ground collision
        self.check_ground_collision()
        
    def update_movement(self, dt):
        """Update movement based on input"""
        # Calculate movement direction
        move_direction = Vec3(0, 0, 0)
        
        # Get camera direction vectors
        forward = self.camera_system.get_forward_vector()
        right = self.camera_system.get_right_vector()
        
        # Remove vertical component for ground movement
        forward.z = 0
        forward.normalize()
        right.z = 0
        right.normalize()
        
        # Apply input
        if self.key_map["forward"]:
            move_direction += forward
        if self.key_map["backward"]:
            move_direction -= forward
        if self.key_map["right"]:
            move_direction += right
        if self.key_map["left"]:
            move_direction -= right
            
        # Normalize movement direction
        if move_direction.length() > 0:
            move_direction.normalize()
            
        # Apply speed
        speed = self.movement_speed
        self.is_sprinting = self.key_map["sprint"]
        if self.is_sprinting:
            speed *= self.sprint_multiplier
            
        # Set horizontal velocity
        self.velocity.x = move_direction.x * speed
        self.velocity.y = move_direction.y * speed
        
    def update_physics(self, dt):
        """Update physics (gravity, etc.)"""
        # Apply gravity if not on ground
        if not self.is_on_ground:
            self.velocity.z += self.gravity * dt
        else:
            # Reset vertical velocity when on ground
            if self.velocity.z < 0:
                self.velocity.z = 0
                
        # Handle jumping
        if self.key_map["jump"] and self.is_on_ground:
            self.velocity.z = 8.0  # Jump velocity
            self.is_on_ground = False
            
    def update_position(self, dt):
        """Update player position based on velocity with improved collision handling"""
        # Store previous position for collision recovery
        previous_position = Point3(self.position)
        
        # Calculate new position
        new_position = self.position + self.velocity * dt
        
        # Update collision node position BEFORE physics step
        self.collision_node_path.setPos(new_position)
        
        # Get actual position after collision handling
        actual_position = Point3(self.collision_node_path.getPos())
        
        # Clamp velocity to prevent high-speed clipping
        max_velocity = 15.0  # Maximum velocity to prevent tunneling
        velocity_length = self.velocity.length()
        if velocity_length > max_velocity:
            self.velocity *= (max_velocity / velocity_length)
        
        # Store position
        self.position = actual_position
        
    def update_stats(self, dt):
        """Update player stats like mana regeneration"""
        # Regenerate mana
        if self.mana < self.max_mana:
            self.mana = min(self.max_mana, self.mana + self.mana_regen_rate * dt)
            
        # Ensure stats stay within bounds
        self.health = max(0, min(self.max_health, self.health))
        self.mana = max(0, min(self.max_mana, self.mana))
        
    def check_ground_collision(self):
        """Check if player is on the ground"""
        self.ground_handler.sortEntries()

        print(f"DEBUG: Ground collision entries: {self.ground_handler.getNumEntries()}")
        print(f"DEBUG: Player position: {self.position}")
        print(f"DEBUG: Ground sphere center: {self.ground_sphere.getCenter()}")
        print(f"DEBUG: Ground sphere radius: {self.ground_sphere.getRadius()}")

        if self.ground_handler.getNumEntries() > 0:
            entry = self.ground_handler.getEntry(0)
            ground_height = entry.getSurfacePoint(self.render).z

            print(f"DEBUG: Ground height detected: {ground_height}, player z: {self.position.z}")
            print(f"DEBUG: Collision entry from: {entry.getFromNodePath()}, into: {entry.getIntoNodePath()}")

            # Check if we're close enough to the ground with tighter tolerance
            ground_tolerance = 0.05  # Tighter tolerance for ground detection
            if abs(self.position.z - ground_height) < ground_tolerance:
                self.is_on_ground = True
                # Smoothly adjust position to be on ground
                self.position.z = ground_height + 0.01  # Slightly above ground to prevent sinking
                # Update collision node position after ground adjustment
                self.collision_node_path.setPos(self.position)
            else:
                self.is_on_ground = False
        else:
            self.is_on_ground = False
            
    def cast_primary_spell(self):
        """Cast primary spell (left mouse button)"""
        if self.mana >= 10:  # Basic spell cost
            print("Casting primary spell...")
            self.consume_mana(10)
            # TODO: Implement spell casting through magic system
            
    def cast_secondary_spell(self):
        """Cast secondary spell (right mouse button)"""
        if self.mana >= 15:  # Secondary spell cost
            print("Casting secondary spell...")
            self.consume_mana(15)
            # TODO: Implement spell casting through magic system
            
    def switch_weapon(self, weapon_index):
        """Switch to specified weapon"""
        print(f"Switching to weapon {weapon_index}")
        # TODO: Implement weapon switching through combat system
        
    def interact(self):
        """Interact with objects in the world"""
        print("Attempting to interact...")
        # TODO: Implement interaction system
        
    def on_mouse_click(self):
        """Handle mouse click events"""
        # This can be used for melee attacks or other actions
        pass
        
    def on_mouse_release(self):
        """Handle mouse release events"""
        pass
        
    def take_damage(self, damage):
        """Take damage and update health"""
        self.health = max(0, self.health - damage)
        if self.health <= 0:
            self.on_death()
            
    def heal(self, amount):
        """Heal player by specified amount"""
        self.health = min(self.max_health, self.health + amount)
        
    def consume_mana(self, amount):
        """Consume mana for spell casting"""
        self.mana = max(0, self.mana - amount)
        return self.mana >= 0
        
    def restore_mana(self, amount):
        """Restore mana by specified amount"""
        self.mana = min(self.max_mana, self.mana + amount)
        
    def on_death(self):
        """Handle player death"""
        print("Player has died in the dark fantasy realm...")
        self.disable()
        # TODO: Implement death screen and respawn
        
    def get_position(self):
        """Get current player position"""
        return Point3(self.position)
        
    def set_position(self, position):
        """Set player position"""
        self.position = Point3(position)
        self.collision_node_path.setPos(self.position)
        
    def get_health_percentage(self):
        """Get health as percentage (0-100)"""
        return (self.health / self.max_health) * 100
        
    def get_mana_percentage(self):
        """Get mana as percentage (0-100)"""
        return (self.mana / self.max_mana) * 100
        
    def cleanup(self):
        """Cleanup player controller"""
        self.disable()
        self.ignoreAll()
        
        # Remove collision nodes
        if hasattr(self, 'collision_node_path'):
            self.collision_node_path.removeNode()
        if hasattr(self, 'ground_col_node_path'):
            self.ground_col_node_path.removeNode()