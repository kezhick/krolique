"""
Combat System
Handles medieval weapons, combat mechanics, and damage calculation for the dark fantasy game.
"""

from panda3d.core import (
    Vec3, Point3, CollisionRay, CollisionNode, CollisionSphere,
    BitMask32, CardMaker
)
from direct.showbase import DirectObject
from direct.task import Task
import math
import random

class Weapon:
    """Base class for all weapons"""
    
    def __init__(self, name, damage, attack_speed, range_distance, weapon_type):
        self.name = name
        self.damage = damage
        self.attack_speed = attack_speed  # Attacks per second
        self.range_distance = range_distance
        self.weapon_type = weapon_type  # "melee", "ranged", "magic"
        self.last_attack_time = 0
        self.durability = 100
        self.max_durability = 100
        
    def can_attack(self, current_time):
        """Check if weapon can attack"""
        cooldown = 1.0 / self.attack_speed
        return (current_time - self.last_attack_time) >= cooldown
        
    def get_attack_cooldown(self, current_time):
        """Get remaining attack cooldown"""
        cooldown = 1.0 / self.attack_speed
        elapsed = current_time - self.last_attack_time
        return max(0, cooldown - elapsed)
        
    def use_durability(self, amount=1):
        """Reduce weapon durability"""
        self.durability = max(0, self.durability - amount)
        
    def repair(self, amount):
        """Repair weapon durability"""
        self.durability = min(self.max_durability, self.durability + amount)

class Sword(Weapon):
    """Medieval sword - melee weapon"""
    
    def __init__(self):
        super().__init__(
            name="Iron Sword",
            damage=30,
            attack_speed=1.5,  # 1.5 attacks per second
            range_distance=2.0,  # Melee range
            weapon_type="melee"
        )

class Crossbow(Weapon):
    """Medieval crossbow - ranged weapon"""
    
    def __init__(self):
        super().__init__(
            name="Heavy Crossbow",
            damage=45,
            attack_speed=0.8,  # Slower but powerful
            range_distance=30.0,  # Long range
            weapon_type="ranged"
        )
        self.ammo = 20
        self.max_ammo = 20
        
    def can_attack(self, current_time):
        """Crossbow needs ammo to attack"""
        return super().can_attack(current_time) and self.ammo > 0
        
    def use_ammo(self):
        """Use one bolt"""
        if self.ammo > 0:
            self.ammo -= 1
            return True
        return False

class MagicStaff(Weapon):
    """Magic staff - enhances spell casting"""
    
    def __init__(self):
        super().__init__(
            name="Mystic Staff",
            damage=20,  # Base damage for staff melee
            attack_speed=1.0,
            range_distance=1.5,
            weapon_type="magic"
        )
        self.spell_power_bonus = 1.3  # 30% spell damage bonus
        self.mana_efficiency = 0.9  # 10% mana cost reduction

class CombatSystem(DirectObject.DirectObject):
    """
    Combat system that handles weapon mechanics, damage calculation, and combat interactions.
    Supports medieval weapons for the dark fantasy setting.
    """
    
    def __init__(self, render_node, collision_traverser, audio_system=None, creature_manager=None, player_controller=None):
        DirectObject.DirectObject.__init__(self)

        self.render = render_node
        self.collision_traverser = collision_traverser
        self.audio_system = audio_system
        self.creature_manager = creature_manager
        self.player_controller = player_controller
        
        # Available weapons
        self.available_weapons = {
            'sword': Sword(),
            'crossbow': Crossbow(),
            'staff': MagicStaff()
        }
        
        # Current equipped weapon
        self.active_weapon = self.available_weapons['sword']  # Start with sword
        
        # Combat state
        self.time = 0.0
        self.is_attacking = False
        self.attack_animation_time = 0.0
        
        # Visual effects
        self.weapon_visual = None
        self.create_weapon_visual()
        
        print("Combat system initialized with medieval weapons")
        
    def create_weapon_visual(self):
        """Create visual representation of the current weapon with procedural textures"""
        if self.weapon_visual and not self.weapon_visual.isEmpty():
            self.weapon_visual.removeNode()
            
        # Create weapon representation with procedural textures
        if self.active_weapon.name == "Iron Sword":
            self.weapon_visual = self.create_sword_visual()
        elif self.active_weapon.name == "Heavy Crossbow":
            self.weapon_visual = self.create_crossbow_visual()
        elif self.active_weapon.name == "Mystic Staff":
            self.weapon_visual = self.create_staff_visual()
            
    def create_sword_visual(self):
        """Create sword visual with procedural metal texture"""
        cm = CardMaker("sword")
        cm.setFrame(-0.1, 0.1, -1.0, 0.2)
        sword_node = self.render.attachNewNode(cm.generate())
        
        # Apply procedural sword texture if available
        if hasattr(base, 'asset_manager') and 'sword_iron' in base.asset_manager.textures:
            sword_node.setTexture(base.asset_manager.textures['sword_iron'])
        else:
            sword_node.setColor(0.7, 0.7, 0.8, 1)  # Fallback metallic color
            
        sword_node.setPos(0.3, 1.0, -0.5)
        sword_node.reparentTo(base.camera)
        return sword_node
        
    def create_crossbow_visual(self):
        """Create crossbow visual with procedural wood texture"""
        cm = CardMaker("crossbow")
        cm.setFrame(-0.3, 0.3, -0.2, 0.2)
        crossbow_node = self.render.attachNewNode(cm.generate())
        
        # Apply procedural crossbow texture if available
        if hasattr(base, 'asset_manager') and 'crossbow_oak' in base.asset_manager.textures:
            crossbow_node.setTexture(base.asset_manager.textures['crossbow_oak'])
        else:
            crossbow_node.setColor(0.4, 0.3, 0.2, 1)  # Fallback wood color
            
        crossbow_node.setPos(0.2, 1.2, -0.3)
        crossbow_node.reparentTo(base.camera)
        return crossbow_node
        
    def create_staff_visual(self):
        """Create staff visual with procedural magical wood texture"""
        cm = CardMaker("staff")
        cm.setFrame(-0.05, 0.05, -1.5, 0.5)
        staff_node = self.render.attachNewNode(cm.generate())
        
        # Apply procedural staff texture if available
        if hasattr(base, 'asset_manager') and 'staff_elder' in base.asset_manager.textures:
            staff_node.setTexture(base.asset_manager.textures['staff_elder'])
        else:
            staff_node.setColor(0.3, 0.2, 0.1, 1)  # Fallback dark wood
            
        staff_node.setPos(0.4, 1.0, -0.8)
        staff_node.reparentTo(base.camera)
        
        # Add magic crystal at the top with procedural crystal texture
        crystal_cm = CardMaker("crystal")
        crystal_cm.setFrame(-0.1, 0.1, -0.1, 0.1)
        crystal_node = staff_node.attachNewNode(crystal_cm.generate())
        crystal_node.setPos(0, 1.8, 0)
        
        # Apply procedural crystal texture if available
        if hasattr(base, 'asset_manager') and 'crystal' in base.asset_manager.textures:
            crystal_node.setTexture(base.asset_manager.textures['crystal'])
        else:
            crystal_node.setColor(0.5, 0.2, 1, 0.8)  # Fallback purple crystal
        
        return staff_node
        
    def attack(self, attacker_position, attack_direction, player_controller=None):
        """Perform an attack with the current weapon"""
        if not self.active_weapon.can_attack(self.time):
            cooldown = self.active_weapon.get_attack_cooldown(self.time)
            return False, f"Weapon on cooldown ({cooldown:.1f}s)"
            
        # Check weapon durability
        if self.active_weapon.durability <= 0:
            return False, "Weapon is broken"
            
        # Perform attack based on weapon type
        success = False
        message = ""
        
        if self.active_weapon.weapon_type == "melee":
            success, message = self.perform_melee_attack(attacker_position, attack_direction)
        elif self.active_weapon.weapon_type == "ranged":
            success, message = self.perform_ranged_attack(attacker_position, attack_direction)
        elif self.active_weapon.weapon_type == "magic":
            success, message = self.perform_magic_attack(attacker_position, attack_direction)
            
        if success:
            self.active_weapon.last_attack_time = self.time
            self.active_weapon.use_durability()
            self.start_attack_animation()
            
            # Play weapon sound
            if self.audio_system:
                action = "swing"
                self.audio_system.play_combat_sound(
                    self.active_weapon.name, 
                    action, 
                    attacker_position
                )
                
            print(f"Attack with {self.active_weapon.name}: {message}")
            
        return success, message
        
    def perform_melee_attack(self, position, direction):
        """Perform melee attack (sword)"""
        # Cast a short ray for melee range
        hit_target = self.cast_attack_ray(position, direction, self.active_weapon.range_distance)
        
        if hit_target:
            damage = self.calculate_damage(self.active_weapon.damage)
            # Apply damage to nearest creature
            if self.creature_manager and self.player_controller:
                nearest_creature = self.creature_manager.get_nearest_creature(
                    self.player_controller.get_position(), max_distance=3.0
                )
                if nearest_creature:
                    actual_damage = nearest_creature.take_damage(damage)
                    return True, f"Hit for {actual_damage} damage"
            return True, f"Hit for {damage} damage (no target)"
        else:
            return True, "Missed"
            
    def perform_ranged_attack(self, position, direction):
        """Perform ranged attack (crossbow)"""
        if isinstance(self.active_weapon, Crossbow):
            if not self.active_weapon.use_ammo():
                return False, "No ammo"
                
        # Create projectile
        projectile = self.create_projectile(position, direction, self.active_weapon)
        
        # Store projectile for updating
        if not hasattr(self, 'active_projectiles'):
            self.active_projectiles = []
        self.active_projectiles.append(projectile)

        return True, f"Fired {self.active_weapon.name}"
        
    def perform_magic_attack(self, position, direction):
        """Perform magic-enhanced attack (staff)"""
        # Staff can be used for melee or enhance spells
        hit_target = self.cast_attack_ray(position, direction, self.active_weapon.range_distance)
        
        if hit_target:
            damage = self.calculate_damage(self.active_weapon.damage)
            return True, f"Staff strike for {damage} damage"
        else:
            return True, "Staff strike missed"
            
    def cast_attack_ray(self, origin, direction, max_distance):
        """Cast a ray to detect attack hits"""
        # Create collision ray
        ray = CollisionRay()
        ray.setOrigin(origin)
        ray.setDirection(direction)
        
        # For now, simulate hit detection
        # In a real implementation, this would use collision detection
        hit_chance = random.uniform(0, 1)
        if hit_chance > 0.3:  # 70% hit chance
            return True
        return False
        
    def create_projectile(self, position, direction, weapon):
        """Create a projectile (crossbow bolt, etc.)"""
        projectile = {
            'position': Point3(position),
            'direction': Vec3(direction).normalized(),
            'speed': 25.0 if weapon.name == "Heavy Crossbow" else 15.0,
            'damage': weapon.damage,
            'max_distance': weapon.range_distance,
            'distance_traveled': 0.0,
            'visual_node': None
        }
        
        # Create visual representation
        if weapon.name == "Heavy Crossbow":
            visual = self.create_bolt_visual(position)
            projectile['visual_node'] = visual
            
        return projectile
        
    def create_bolt_visual(self, position):
        """Create crossbow bolt visual"""
        cm = CardMaker("bolt")
        cm.setFrame(-0.02, 0.02, -0.3, 0.3)
        bolt_node = self.render.attachNewNode(cm.generate())
        bolt_node.setPos(position)
        bolt_node.setColor(0.6, 0.4, 0.2, 1)  # Wood shaft
        
        return bolt_node
        
    def calculate_damage(self, base_damage):
        """Calculate final damage with modifiers"""
        # Add some randomness
        damage_variance = random.uniform(0.8, 1.2)
        final_damage = int(base_damage * damage_variance)
        
        # Apply weapon-specific modifiers
        if isinstance(self.active_weapon, MagicStaff):
            # Magic staff might have different damage calculation
            final_damage = int(final_damage * 0.9)  # Staff is weaker for direct attacks
            
        return max(1, final_damage)  # Minimum 1 damage
        
    def switch_weapon(self, weapon_name):
        """Switch to a different weapon"""
        if weapon_name in self.available_weapons:
            self.active_weapon = self.available_weapons[weapon_name]
            self.create_weapon_visual()
            print(f"Switched to {self.active_weapon.name}")
            return True
        return False
        
    def get_active_weapon(self):
        """Get the currently active weapon"""
        return self.active_weapon
        
    def get_weapon_info(self):
        """Get information about the current weapon"""
        weapon = self.active_weapon
        info = {
            'name': weapon.name,
            'damage': weapon.damage,
            'type': weapon.weapon_type,
            'durability': weapon.durability,
            'max_durability': weapon.max_durability,
            'can_attack': weapon.can_attack(self.time)
        }
        
        # Add weapon-specific info
        if isinstance(weapon, Crossbow):
            info['ammo'] = weapon.ammo
            info['max_ammo'] = weapon.max_ammo
        elif isinstance(weapon, MagicStaff):
            info['spell_power_bonus'] = weapon.spell_power_bonus
            info['mana_efficiency'] = weapon.mana_efficiency
            
        return info
        
    def start_attack_animation(self):
        """Start attack animation"""
        self.is_attacking = True
        self.attack_animation_time = 0.0
        
        # Start animation task
        base.taskMgr.add(self.update_attack_animation, "attack_animation")
        
    def update_attack_animation(self, task):
        """Update attack animation"""
        dt = globalClock.getDt()
        self.attack_animation_time += dt
        
        # Simple attack animation - weapon moves forward and back
        if self.weapon_visual and not self.weapon_visual.isEmpty():
            animation_progress = self.attack_animation_time / 0.3  # 0.3 second animation
            
            if animation_progress < 0.5:
                # Forward swing
                offset = animation_progress * 2  # 0 to 1
                self.weapon_visual.setY(1.0 + offset * 0.5)
            else:
                # Return swing
                offset = (1.0 - animation_progress) * 2  # 1 to 0
                self.weapon_visual.setY(1.0 + offset * 0.5)
                
            if animation_progress >= 1.0:
                # Animation complete
                self.is_attacking = False
                self.weapon_visual.setY(1.0)  # Reset position
                return task.done
                
        return task.cont
        
    def reload_weapon(self):
        """Reload ranged weapon"""
        if isinstance(self.active_weapon, Crossbow):
            if self.active_weapon.ammo < self.active_weapon.max_ammo:
                # Simulate reload time
                print("Reloading crossbow...")
                self.active_weapon.ammo = self.active_weapon.max_ammo
                return True
        return False
        
    def repair_weapon(self, repair_amount=25):
        """Repair the current weapon"""
        old_durability = self.active_weapon.durability
        self.active_weapon.repair(repair_amount)
        repaired = self.active_weapon.durability - old_durability
        print(f"Repaired {self.active_weapon.name} by {repaired} points")
        return repaired
        
    def get_spell_enhancement(self):
        """Get spell enhancement from magic weapons"""
        if isinstance(self.active_weapon, MagicStaff):
            return {
                'power_bonus': self.active_weapon.spell_power_bonus,
                'mana_efficiency': self.active_weapon.mana_efficiency
            }
        return {'power_bonus': 1.0, 'mana_efficiency': 1.0}
        
    def update(self, dt):
        """Update combat system"""
        self.time += dt
        
        # Update active projectiles
        if hasattr(self, 'active_projectiles'):
            projectiles_to_remove = []
            for projectile in self.active_projectiles:
                # Update projectile position
                projectile['position'] += projectile['direction'] * projectile['speed'] * dt
                projectile['distance_traveled'] += projectile['speed'] * dt

                # Update visual position
                if projectile['visual_node'] and not projectile['visual_node'].isEmpty():
                    projectile['visual_node'].setPos(projectile['position'])

                # Check if projectile should be removed
                if projectile['distance_traveled'] >= projectile['max_distance']:
                    projectiles_to_remove.append(projectile)

            # Remove expired projectiles
            for projectile in projectiles_to_remove:
                if projectile['visual_node'] and not projectile['visual_node'].isEmpty():
                    projectile['visual_node'].removeNode()
                self.active_projectiles.remove(projectile)
        
    def cleanup(self):
        """Cleanup combat system"""
        if self.weapon_visual and not self.weapon_visual.isEmpty():
            self.weapon_visual.removeNode()
            
        self.ignoreAll()