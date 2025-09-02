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
import os
from config.manager import ConfigManager

class PlayerController(DirectObject.DirectObject):
    """
    Player controller that handles movement, input, physics, and player stats.
    Integrates with the first-person camera system for immersive gameplay.
    """
    
    def __init__(self, camera_system, collision_traverser, render_node, magic_system=None, combat_system=None):
        DirectObject.DirectObject.__init__(self)

        self.camera_system = camera_system
        self.collision_traverser = collision_traverser
        self.render = render_node
        self.magic_system = magic_system
        self.combat_system = combat_system
        
        # Load controls from config
        config_path = os.path.join('dark_fantasy_game', 'game', 'config', 'controls.json')
        self.config_manager = ConfigManager(config_path)
        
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
        # Create player collision node with smaller radius to prevent clipping
        self.collision_node = CollisionNode('player')
        self.collision_node.addSolid(CollisionSphere(0, 0, 1, 0.15))  # Reduced radius from 0.3 to 0.15
        self.collision_node_path = self.render.attachNewNode(self.collision_node)
        self.collision_node_path.setPos(self.position)

        # Set collision mask - player body collision
        self.collision_node.setFromCollideMask(BitMask32.bit(0))  # Only walls, not floor
        self.collision_node.setIntoCollideMask(BitMask32.allOff())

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

        # Create ground detection using a ray shooting downward
        self.ground_ray = CollisionRay(0, 0, 0, 0, 0, -1)  # Ray pointing down
        
        self.ground_col_node = CollisionNode('ground_ray')
        self.ground_col_node.addSolid(self.ground_ray)
        self.ground_col_node.setFromCollideMask(BitMask32.bit(1))  # Only floors
        self.ground_col_node.setIntoCollideMask(BitMask32.allOff())

        self.ground_col_node_path = self.collision_node_path.attachNewNode(self.ground_col_node)

        # Ground collision handler
        self.ground_handler = CollisionHandlerQueue()
        self.collision_traverser.addCollider(
            self.ground_col_node_path,
            self.ground_handler
        )
        
        print(f"DEBUG: Player collision setup complete")
        print(f"DEBUG: Player body mask: {self.collision_node.getFromCollideMask()}")
        print(f"DEBUG: Ground ray mask: {self.ground_col_node.getFromCollideMask()}")
        
    def setup_input(self):
        """Setup input handling for player movement and actions"""
        # Movement keys
        # Movement keys
        forward_key = self.config_manager.get_setting("movement", "forward")
        if forward_key:
            self.accept(forward_key, self.set_key, ["forward", True])
            self.accept(forward_key + "-up", self.set_key, ["forward", False])

        backward_key = self.config_manager.get_setting("movement", "backward")
        if backward_key:
            self.accept(backward_key, self.set_key, ["backward", True])
            self.accept(backward_key + "-up", self.set_key, ["backward", False])

        left_key = self.config_manager.get_setting("movement", "left")
        if left_key:
            self.accept(left_key, self.set_key, ["left", True])
            self.accept(left_key + "-up", self.set_key, ["left", False])

        right_key = self.config_manager.get_setting("movement", "right")
        if right_key:
            self.accept(right_key, self.set_key, ["right", True])
            self.accept(right_key + "-up", self.set_key, ["right", False])

        # Sprint
        sprint_key = self.config_manager.get_setting("movement", "sprint")
        if sprint_key:
            self.accept(sprint_key, self.set_key, ["sprint", True])
            self.accept(sprint_key + "-up", self.set_key, ["sprint", False])

        # Jump (if needed)
        jump_key = self.config_manager.get_setting("movement", "jump")
        if jump_key:
            self.accept(jump_key, self.set_key, ["jump", True])
            self.accept(jump_key + "-up", self.set_key, ["jump", False])

    def set_key(self, key, value):
        """Update the key state"""
        if key in self.key_map:
            self.key_map[key] = value
            
    def enable(self):
        """Enable player controller"""
        self.enabled = True
        self.camera_system.enable_mouse_look()

        # Accept actions only when controller is enabled
        self.accept(self.config_manager.get_setting("actions", "primary_action"), self.handle_primary_action)
        self.accept(self.config_manager.get_setting("actions", "secondary_action"), self.handle_secondary_action)
        self.accept(self.config_manager.get_setting("actions", "interact"), self.interact)

        # Weapon switching
        self.accept(self.config_manager.get_setting("weapons", "weapon_1"), self.switch_weapon, [0])
        self.accept(self.config_manager.get_setting("weapons", "weapon_2"), self.switch_weapon, [1])
        self.accept(self.config_manager.get_setting("weapons", "weapon_3"), self.switch_weapon, [2])

        print("Player controller enabled - use WASD to move, mouse to look")

    def disable(self):
        """Disable player controller"""
        self.enabled = False
        self.camera_system.disable_mouse_look()

        # Ignore actions when controller is disabled
        self.ignore(self.config_manager.get_setting("actions", "primary_action"))
        self.ignore(self.config_manager.get_setting("actions", "secondary_action"))
        self.ignore(self.config_manager.get_setting("actions", "interact"))
        self.ignore(self.config_manager.get_setting("weapons", "weapon_1"))
        self.ignore(self.config_manager.get_setting("weapons", "weapon_2"))
        self.ignore(self.config_manager.get_setting("weapons", "weapon_3"))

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
        """Check if player is on the ground using ray casting"""
        self.ground_handler.sortEntries()

        if self.ground_handler.getNumEntries() > 0:
            # Get the closest ground collision
            entry = self.ground_handler.getEntry(0)
            ground_height = entry.getSurfacePoint(self.render).z
            
            # Calculate distance to ground
            distance_to_ground = self.position.z - ground_height
            
            print(f"DEBUG: Ground ray hit! Ground height: {ground_height}, Player Z: {self.position.z}, Distance: {distance_to_ground}")

            # If we're close to the ground, snap to it
            ground_tolerance = 1.5  # Allow for reasonable ground detection distance
            if distance_to_ground <= ground_tolerance and distance_to_ground >= -0.1:
                self.is_on_ground = True
                # Adjust position to be slightly above ground
                target_height = ground_height + 1.0  # Player height adjustment
                if abs(self.position.z - target_height) > 0.1:
                    self.position.z = target_height
                    self.collision_node_path.setPos(self.position)
                print(f"DEBUG: Player grounded at Z: {self.position.z}")
            else:
                self.is_on_ground = False
                print(f"DEBUG: Player too far from ground (distance: {distance_to_ground})")
        else:
            self.is_on_ground = False
            # Only print this occasionally to avoid spam
            if hasattr(self, '_debug_counter'):
                self._debug_counter += 1
            else:
                self._debug_counter = 0
            
            if self._debug_counter % 60 == 0:  # Print every 60 frames (about once per second)
                print(f"DEBUG: No ground ray hits - Player Z: {self.position.z}")
            
    def handle_primary_action(self):
        """Handle primary action based on equipped weapon."""
        if not self.enabled:
            return

        if self.combat_system:
            active_weapon = self.combat_system.get_active_weapon()
            if active_weapon:
                if active_weapon.weapon_type == 'magic':
                    self.cast_primary_spell()
                else:
                    self.combat_system.attack(self.position, self.camera_system.get_forward_vector())
        else:
            print("No weapon equipped for primary action.")

    def handle_secondary_action(self):
        """Handle secondary action based on equipped weapon."""
        if not self.enabled:
            return
            
        if self.combat_system:
            active_weapon = self.combat_system.get_active_weapon()
            if active_weapon:
                if active_weapon.weapon_type == 'magic':
                    self.cast_secondary_spell()
                else:
                    # block is not a function in combat_system
                    pass
        else:
            print("No weapon equipped for secondary action.")

    def cast_primary_spell(self):
        """Cast primary spell (left mouse button)"""
        if self.magic_system:
            success, message = self.magic_system.cast_spell(
                0,  # Primary spell slot
                self.position,
                self.camera_system.get_forward_vector(),
                self.mana,
                self
            )
            if success:
                self.consume_mana(self.magic_system.get_spell_info(0)['mana_cost'])
                print(f"Primary spell: {message}")
            else:
                print(f"Primary spell failed: {message}")
        else:
            print("Magic system not available")
            
    def cast_secondary_spell(self):
        """Cast secondary spell (right mouse button)"""
        if self.magic_system:
            success, message = self.magic_system.cast_spell(
                1,  # Secondary spell slot
                self.position,
                self.camera_system.get_forward_vector(),
                self.mana,
                self
            )
            if success:
                self.consume_mana(self.magic_system.get_spell_info(1)['mana_cost'])
                print(f"Secondary spell: {message}")
            else:
                print(f"Secondary spell failed: {message}")
        else:
            print("Magic system not available")
            
    def switch_weapon(self, weapon_index):
        """Switch to specified weapon"""
        if self.combat_system:
            weapon_names = ['sword', 'crossbow', 'staff']
            if 0 <= weapon_index < len(weapon_names):
                weapon_name = weapon_names[weapon_index]
                success = self.combat_system.switch_weapon(weapon_name)
                if success:
                    print(f"Switched to {weapon_name}")
                else:
                    print(f"Failed to switch to {weapon_name}")
            else:
                print(f"Invalid weapon index: {weapon_index}")
        else:
            print("Combat system not available")
        
    def interact(self):
        """Interact with objects in the world"""
        print("Attempting to interact...")
        # Interaction system placeholder - could be expanded for chests, doors, NPCs
        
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
        old_health = self.health
        self.health = min(self.max_health, self.health + amount)
        healed = self.health - old_health
        print(f"Player healed for {healed} health")
        return healed
        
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
        # Death screen and respawn could be implemented here
        print("Game Over - Press ESC to exit")
        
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
        if self.collision_node_path:
            self.collision_node_path.removeNode()
        if self.ground_col_node_path:
            self.ground_col_node_path.removeNode()