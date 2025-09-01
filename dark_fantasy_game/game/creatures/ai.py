"""
Creature AI System
Handles dark fantasy creature behavior, AI states, and creature management for the dark fantasy game.
"""

from panda3d.core import (
    Vec3, Point3, CollisionNode, CollisionSphere,
    BitMask32, CardMaker
)
from direct.showbase import DirectObject
from direct.task import Task
import math
import random
from enum import Enum

class AIState(Enum):
    """AI behavior states for creatures"""
    LURKING = "lurking"           # Hidden, waiting
    STALKING = "stalking"         # Following player quietly
    AGGRESSIVE = "aggressive"     # Attacking player
    RETREATING = "retreating"     # Fleeing when wounded
    SUMMONING = "summoning"       # Boss creatures summoning allies
    PATROLLING = "patrolling"     # Moving along set path
    DEAD = "dead"                 # Creature is defeated

class CreatureType(Enum):
    """Types of dark fantasy creatures"""
    SKELETON = "skeleton"
    GHOUL = "ghoul"
    SHADOW_WRAITH = "shadow_wraith"
    UNDEAD_KNIGHT = "undead_knight"
    DARK_SORCERER = "dark_sorcerer"

class Creature:
    """Base class for all dark fantasy creatures"""
    
    def __init__(self, creature_type, position, health=50):
        self.creature_type = creature_type
        self.position = Point3(position)
        self.health = health
        self.max_health = health
        
        # AI state
        self.ai_state = AIState.LURKING
        self.state_time = 0.0
        self.last_state_change = 0.0
        
        # Behavior parameters
        self.detection_range = 15.0
        self.attack_range = 2.5
        self.retreat_threshold = 0.25  # Retreat when health < 25%
        self.movement_speed = 3.0
        self.damage = 15
        
        # Movement
        self.target_position = Point3(position)
        self.last_known_player_position = None
        self.patrol_points = []
        self.current_patrol_index = 0
        
        # Visual representation
        self.visual_node = None
        
        # Special abilities
        self.can_teleport = False
        self.magic_resistance = 0.0  # 0.0 = no resistance, 1.0 = immune
        self.pack_behavior = False
        
        # Combat state
        self.last_attack_time = 0.0
        self.attack_cooldown = 2.0
        
    def take_damage(self, damage):
        """Take damage and check for state changes"""
        # Apply magic resistance if applicable
        actual_damage = damage * (1.0 - self.magic_resistance)
        self.health = max(0, self.health - actual_damage)
        
        # Check for retreat condition
        health_percentage = self.health / self.max_health
        if health_percentage < self.retreat_threshold and self.ai_state != AIState.RETREATING:
            self.change_state(AIState.RETREATING)
            
        return actual_damage
        
    def is_alive(self):
        """Check if creature is alive"""
        return self.health > 0
        
    def change_state(self, new_state):
        """Change AI state"""
        self.ai_state = new_state
        self.state_time = 0.0
        self.last_state_change = 0.0

class SkeletonWarrior(Creature):
    """Skeleton warrior - basic undead fighter"""
    
    def __init__(self, position):
        super().__init__(CreatureType.SKELETON, position, health=40)
        self.damage = 12
        self.movement_speed = 2.5
        self.detection_range = 12.0
        self.attack_cooldown = 1.8

class Ghoul(Creature):
    """Ghoul - fast, aggressive undead"""
    
    def __init__(self, position):
        super().__init__(CreatureType.GHOUL, position, health=35)
        self.damage = 18
        self.movement_speed = 4.5
        self.detection_range = 18.0
        self.attack_cooldown = 1.2
        self.pack_behavior = True  # Ghouls work in packs

class ShadowWraith(Creature):
    """Shadow wraith - magical creature with teleportation"""
    
    def __init__(self, position):
        super().__init__(CreatureType.SHADOW_WRAITH, position, health=60)
        self.damage = 25
        self.movement_speed = 3.5
        self.detection_range = 20.0
        self.attack_cooldown = 2.5
        self.can_teleport = True
        self.magic_resistance = 0.3  # 30% magic resistance

class UndeadKnight(Creature):
    """Undead knight - heavily armored boss creature"""
    
    def __init__(self, position):
        super().__init__(CreatureType.UNDEAD_KNIGHT, position, health=120)
        self.damage = 35
        self.movement_speed = 2.0
        self.detection_range = 15.0
        self.attack_cooldown = 2.8
        self.magic_resistance = 0.2  # 20% magic resistance
        self.retreat_threshold = 0.1  # Very low retreat threshold

class DarkSorcerer(Creature):
    """Dark sorcerer - magical boss with summoning abilities"""
    
    def __init__(self, position):
        super().__init__(CreatureType.DARK_SORCERER, position, health=80)
        self.damage = 30
        self.movement_speed = 2.5
        self.detection_range = 25.0
        self.attack_cooldown = 3.0
        self.magic_resistance = 0.5  # High magic resistance
        self.can_summon = True
        self.summon_cooldown = 10.0
        self.last_summon_time = 0.0

class CreatureManager(DirectObject.DirectObject):
    """
    Manages all creatures in the game, their AI behavior, and interactions.
    Handles spawning, updating, and creature interactions with the player.
    """
    
    def __init__(self, render_node, collision_traverser, player_controller, audio_system=None, asset_manager=None):
        DirectObject.DirectObject.__init__(self)
        
        self.render = render_node
        self.collision_traverser = collision_traverser
        self.player_controller = player_controller
        self.audio_system = audio_system
        self.asset_manager = asset_manager  # Optional: provides models/textures for creatures
        
        # Active creatures
        self.creatures = []
        
        # System state
        self.time = 0.0
        
        # Spawn settings
        self.max_creatures = 10
        self.spawn_distance = 20.0
        
        print("Creature AI system initialized")
        
        # Spawn some initial creatures for testing
        # self.spawn_initial_creatures()
        
    def spawn_initial_creatures(self):
        """Spawn initial creatures for testing - reduced for better balance"""
        # Spawn just a couple creatures around the starting area for better balance
        spawn_positions = [
            Point3(12, 8, 0),
            Point3(-8, -12, 0)
        ]

        creature_types = [SkeletonWarrior, Ghoul]

        for i, pos in enumerate(spawn_positions):
            creature_class = creature_types[i % len(creature_types)]
            creature = self.spawn_creature(creature_class, pos)
            if creature:
                print(f"Spawned {creature.creature_type.value} at {pos}")
                
    def spawn_creature(self, creature_class, position):
        """Spawn a new creature"""
        if len(self.creatures) >= self.max_creatures:
            return None
            
        creature = creature_class(position)
        creature.visual_node = self.create_creature_visual(creature)
        
        self.creatures.append(creature)
        return creature
        
    def create_creature_visual(self, creature):
        """Create visual representation for a creature"""
        # Prefer models/textures from AssetManager if available
        if self.asset_manager:
            model_key_by_type = {
                CreatureType.SKELETON: 'skeleton',
                CreatureType.GHOUL: 'ghoul',
                CreatureType.SHADOW_WRAITH: 'wraith',
                CreatureType.UNDEAD_KNIGHT: 'knight',
                CreatureType.DARK_SORCERER: 'sorcerer',
            }
            key = model_key_by_type.get(creature.creature_type)
            model = self.asset_manager.get_model(key) if key else None
            if model:
                # The get_model returns a detached copy; attach and configure
                model.reparentTo(self.render)
                model.setPos(creature.position)
                model.setBillboardPointEye()
                return model
        
        # Fallback: simple colored quad if AssetManager not available
        cm = CardMaker(f"creature_{creature.creature_type.value}")
        if creature.creature_type == CreatureType.SKELETON:
            cm.setFrame(-0.5, 0.5, -1.0, 1.0)
            color = (0.9, 0.9, 0.8, 1)  # Bone white
        elif creature.creature_type == CreatureType.GHOUL:
            cm.setFrame(-0.6, 0.6, -1.2, 1.2)
            color = (0.6, 0.4, 0.3, 1)  # Decayed flesh
        elif creature.creature_type == CreatureType.SHADOW_WRAITH:
            cm.setFrame(-0.8, 0.8, -1.5, 1.5)
            color = (0.2, 0.1, 0.3, 0.7)  # Dark shadow
        elif creature.creature_type == CreatureType.UNDEAD_KNIGHT:
            cm.setFrame(-0.7, 0.7, -1.8, 1.8)
            color = (0.3, 0.3, 0.4, 1)  # Dark armor
        elif creature.creature_type == CreatureType.DARK_SORCERER:
            cm.setFrame(-0.6, 0.6, -1.6, 1.6)
            color = (0.4, 0.1, 0.6, 1)  # Dark robes
        else:
            cm.setFrame(-0.5, 0.5, -1.0, 1.0)
            color = (0.5, 0.5, 0.5, 1)  # Default gray
        
        creature_node = self.render.attachNewNode(cm.generate())
        creature_node.setPos(creature.position)
        creature_node.setColor(color)
        creature_node.setBillboardPointEye()
        return creature_node
        
    def update(self, dt):
        """Update all creatures"""
        self.time += dt
        
        player_pos = self.player_controller.get_position()
        
        # Update each creature
        creatures_to_remove = []
        for creature in self.creatures:
            if creature.is_alive():
                self.update_creature(creature, dt, player_pos)
            else:
                # Mark dead creatures for removal
                creatures_to_remove.append(creature)
                
        # Remove dead creatures
        for creature in creatures_to_remove:
            self.remove_creature(creature)
            
    def update_creature(self, creature, dt, player_position):
        """Update a single creature's AI"""
        creature.state_time += dt
        
        # Calculate distance to player
        distance_to_player = (player_position - creature.position).length()
        
        # Update AI based on current state
        if creature.ai_state == AIState.LURKING:
            self.update_lurking_state(creature, distance_to_player, player_position)
        elif creature.ai_state == AIState.STALKING:
            self.update_stalking_state(creature, distance_to_player, player_position, dt)
        elif creature.ai_state == AIState.AGGRESSIVE:
            self.update_aggressive_state(creature, distance_to_player, player_position, dt)
        elif creature.ai_state == AIState.RETREATING:
            self.update_retreating_state(creature, distance_to_player, player_position, dt)
        elif creature.ai_state == AIState.SUMMONING:
            self.update_summoning_state(creature, dt)
        elif creature.ai_state == AIState.PATROLLING:
            self.update_patrolling_state(creature, distance_to_player, player_position, dt)
            
        # Update visual position
        if creature.visual_node and not creature.visual_node.isEmpty():
            creature.visual_node.setPos(creature.position)
            
    def update_lurking_state(self, creature, distance_to_player, player_position):
        """Update creature in lurking state"""
        if distance_to_player < creature.detection_range:
            # Player detected, start stalking
            creature.last_known_player_position = Point3(player_position)
            creature.change_state(AIState.STALKING)
            
    def update_stalking_state(self, creature, distance_to_player, player_position, dt):
        """Update creature in stalking state"""
        if distance_to_player < creature.attack_range:
            # Close enough to attack
            creature.change_state(AIState.AGGRESSIVE)
        elif distance_to_player > creature.detection_range * 1.5:
            # Lost player, return to lurking
            creature.change_state(AIState.LURKING)
        else:
            # Move towards player stealthily
            self.move_creature_towards_target(creature, player_position, dt, speed_modifier=0.7)
            creature.last_known_player_position = Point3(player_position)
            
    def update_aggressive_state(self, creature, distance_to_player, player_position, dt):
        """Update creature in aggressive state"""
        if distance_to_player > creature.attack_range * 2:
            # Player moved away, return to stalking
            creature.change_state(AIState.STALKING)
        else:
            # Attack or move to attack
            if distance_to_player <= creature.attack_range:
                self.attempt_creature_attack(creature)
            else:
                # Move aggressively towards player
                self.move_creature_towards_target(creature, player_position, dt, speed_modifier=1.2)
                
        creature.last_known_player_position = Point3(player_position)
        
    def update_retreating_state(self, creature, distance_to_player, player_position, dt):
        """Update creature in retreating state"""
        # Move away from player
        retreat_direction = creature.position - player_position
        if retreat_direction.length() > 0:
            retreat_direction.normalize()
            retreat_target = creature.position + retreat_direction * 10
            self.move_creature_towards_target(creature, retreat_target, dt, speed_modifier=1.5)
            
        # If far enough away, consider returning to lurking
        if distance_to_player > creature.detection_range * 2:
            creature.change_state(AIState.LURKING)
            
    def update_summoning_state(self, creature, dt):
        """Update creature in summoning state (for bosses)"""
        if hasattr(creature, 'can_summon') and creature.can_summon:
            if creature.state_time > 2.0:  # Summoning takes 2 seconds
                # Summon a minion
                summon_pos = creature.position + Vec3(
                    random.uniform(-3, 3),
                    random.uniform(-3, 3),
                    0
                )
                minion = self.spawn_creature(SkeletonWarrior, summon_pos)
                if minion:
                    print(f"Dark sorcerer summoned a skeleton at {summon_pos}")
                    
                creature.last_summon_time = self.time
                creature.change_state(AIState.AGGRESSIVE)
                
    def update_patrolling_state(self, creature, distance_to_player, player_position, dt):
        """Update creature in patrolling state"""
        # Check for player detection
        if distance_to_player < creature.detection_range:
            creature.last_known_player_position = Point3(player_position)
            creature.change_state(AIState.STALKING)
        else:
            # Continue patrol
            if creature.patrol_points:
                target = creature.patrol_points[creature.current_patrol_index]
                distance_to_target = (target - creature.position).length()
                
                if distance_to_target < 1.0:
                    # Reached patrol point, move to next
                    creature.current_patrol_index = (creature.current_patrol_index + 1) % len(creature.patrol_points)
                else:
                    # Move towards current patrol point
                    self.move_creature_towards_target(creature, target, dt)
                    
    def move_creature_towards_target(self, creature, target_position, dt, speed_modifier=1.0):
        """Move creature towards a target position"""
        direction = target_position - creature.position
        if direction.length() > 0:
            direction.normalize()
            
            # Apply special movement abilities
            if creature.can_teleport and random.random() < 0.01:  # 1% chance per frame
                # Teleport closer to target
                teleport_distance = min(5.0, (target_position - creature.position).length() * 0.5)
                creature.position = creature.position + direction * teleport_distance
                
                # Play teleportation sound
                if self.audio_system:
                    self.audio_system.play_creature_sound(
                        creature.creature_type.value, 'teleport', creature.position
                    )
                    
                print(f"{creature.creature_type.value} teleported!")
            else:
                # Normal movement
                move_speed = creature.movement_speed * speed_modifier
                creature.position = creature.position + direction * move_speed * dt
                
    def attempt_creature_attack(self, creature):
        """Attempt to attack with a creature"""
        if self.time - creature.last_attack_time >= creature.attack_cooldown:
            # Perform attack
            damage_dealt = creature.damage + random.randint(-3, 3)  # Some variance
            self.player_controller.take_damage(damage_dealt)
            creature.last_attack_time = self.time
            
            # Play creature attack sound
            if self.audio_system:
                creature_type = creature.creature_type.value
                self.audio_system.play_creature_sound(
                    creature_type, 'attack', creature.position
                )
            
            print(f"{creature.creature_type.value} attacks for {damage_dealt} damage!")
            
            # Special attack abilities
            if isinstance(creature, DarkSorcerer):
                # Dark sorcerer might summon instead of attacking
                if (self.time - creature.last_summon_time >= creature.summon_cooldown and 
                    random.random() < 0.3):  # 30% chance to summon
                    creature.change_state(AIState.SUMMONING)
                    
    def remove_creature(self, creature):
        """Remove a creature from the game"""
        if creature.visual_node and not creature.visual_node.isEmpty():
            creature.visual_node.removeNode()
            
        if creature in self.creatures:
            self.creatures.remove(creature)
            print(f"{creature.creature_type.value} has been defeated!")
            
    def damage_creatures_in_area(self, position, radius, damage):
        """Damage all creatures in a specific area (for area spells)"""
        damaged_creatures = []
        
        for creature in self.creatures:
            if creature.is_alive():
                distance = (creature.position - position).length()
                if distance <= radius:
                    actual_damage = creature.take_damage(damage)
                    damaged_creatures.append((creature, actual_damage))
                    
        return damaged_creatures
        
    def get_nearest_creature(self, position, max_distance=None):
        """Get the nearest creature to a position"""
        nearest_creature = None
        nearest_distance = float('inf')
        
        for creature in self.creatures:
            if creature.is_alive():
                distance = (creature.position - position).length()
                if (max_distance is None or distance <= max_distance) and distance < nearest_distance:
                    nearest_distance = distance
                    nearest_creature = creature
                    
        return nearest_creature
        
    def cleanup(self):
        """Cleanup creature manager"""
        # Remove all creatures
        for creature in self.creatures[:]:
            self.remove_creature(creature)
            
        self.ignoreAll()