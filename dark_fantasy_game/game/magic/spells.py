"""
Magic System
Handles spell casting, mana management, and magical effects for the dark fantasy game.
"""

from panda3d.core import (
    Vec3, Point3, CollisionRay, CollisionNode, CollisionSphere,
    BitMask32, CardMaker, Texture, PNMImage
)
from direct.showbase import DirectObject
from direct.task import Task
import math
import random

class Spell:
    """Base class for all spells"""
    
    def __init__(self, name, mana_cost, cooldown, damage=0, range_distance=50):
        self.name = name
        self.mana_cost = mana_cost
        self.cooldown = cooldown
        self.damage = damage
        self.range_distance = range_distance
        self.last_cast_time = 0
        
    def can_cast(self, current_time, current_mana):
        """Check if spell can be cast"""
        cooldown_ready = (current_time - self.last_cast_time) >= self.cooldown
        mana_sufficient = current_mana >= self.mana_cost
        return cooldown_ready and mana_sufficient
        
    def get_remaining_cooldown(self, current_time):
        """Get remaining cooldown time"""
        elapsed = current_time - self.last_cast_time
        remaining = max(0, self.cooldown - elapsed)
        return remaining

class FireballSpell(Spell):
    """Fireball spell - ranged magical attack"""
    
    def __init__(self):
        super().__init__(
            name="Fireball",
            mana_cost=15,
            cooldown=2.0,
            damage=25,
            range_distance=30
        )

class HealSpell(Spell):
    """Healing spell - restores health"""
    
    def __init__(self):
        super().__init__(
            name="Heal",
            mana_cost=20,
            cooldown=3.0,
            damage=-15,  # Negative damage = healing
            range_distance=0  # Self-target
        )

class LightningBoltSpell(Spell):
    """Lightning bolt spell - instant ranged attack"""
    
    def __init__(self):
        super().__init__(
            name="Lightning Bolt",
            mana_cost=25,
            cooldown=1.5,
            damage=35,
            range_distance=50
        )

class ShieldSpell(Spell):
    """Shield spell - defensive magic"""
    
    def __init__(self):
        super().__init__(
            name="Magic Shield",
            mana_cost=30,
            cooldown=10.0,
            damage=0,
            range_distance=0
        )

class MagicEffect:
    """Base class for magical effects"""
    
    def __init__(self, position, duration=2.0):
        self.position = position
        self.duration = duration
        self.age = 0.0
        self.active = True
        self.visual_node = None
        
    def update(self, dt):
        """Update effect"""
        self.age += dt
        if self.age >= self.duration:
            self.active = False
            
    def cleanup(self):
        """Cleanup effect"""
        if self.visual_node and not self.visual_node.isEmpty():
            self.visual_node.removeNode()

class MagicSystem(DirectObject.DirectObject):
    """
    Magic system that handles spell casting, mana management, and magical effects.
    Provides various spells for the dark fantasy setting.
    """
    
    def __init__(self, render_node, collision_traverser, audio_system=None, creature_manager=None):
        DirectObject.DirectObject.__init__(self)

        self.render = render_node
        self.collision_traverser = collision_traverser
        self.audio_system = audio_system
        self.creature_manager = creature_manager
        
        # Available spells
        self.available_spells = {
            'fireball': FireballSpell(),
            'heal': HealSpell(),
            'lightning': LightningBoltSpell(),
            'shield': ShieldSpell()
        }
        
        # Active spell slots (3 slots)
        self.active_spells = [None, None, None]
        self.current_spell_slot = 0
        
        # Magic effects
        self.active_effects = []
        
        # System state
        self.time = 0.0

        # Damage values
        self.lightning_damage = 35  # Lightning bolt damage
        
        # Initialize default spells
        self.active_spells[0] = self.available_spells['fireball']
        self.active_spells[1] = self.available_spells['heal']
        self.active_spells[2] = self.available_spells['lightning']
        
        print("Magic system initialized with dark fantasy spells")
        
    def cast_spell(self, spell_slot, caster_position, target_direction, current_mana, player_controller=None):
        """Cast a spell from the specified slot"""
        if not (0 <= spell_slot < len(self.active_spells)):
            return False, "Invalid spell slot"
            
        spell = self.active_spells[spell_slot]
        if not spell:
            return False, "No spell equipped in slot"
            
        # Check if spell can be cast
        if not spell.can_cast(self.time, current_mana):
            remaining_cooldown = spell.get_remaining_cooldown(self.time)
            if remaining_cooldown > 0:
                return False, f"Spell on cooldown ({remaining_cooldown:.1f}s)"
            else:
                return False, "Insufficient mana"
                
        # Cast the spell
        success = self.execute_spell(spell, caster_position, target_direction, player_controller)
        
        if success:
            spell.last_cast_time = self.time
            print(f"Cast {spell.name} for {spell.mana_cost} mana")
            
            # Play spell casting audio
            if self.audio_system:
                self.audio_system.play_magic_sound(spell.name, caster_position)
                
            return True, f"Cast {spell.name}"
        else:
            return False, "Spell failed"
            
    def execute_spell(self, spell, caster_position, target_direction, player_controller=None):
        """Execute the actual spell effect"""
        if spell.name == "Fireball":
            return self.cast_fireball(caster_position, target_direction)
        elif spell.name == "Heal":
            return self.cast_heal(player_controller)
        elif spell.name == "Lightning Bolt":
            return self.cast_lightning_bolt(caster_position, target_direction)
        elif spell.name == "Magic Shield":
            return self.cast_shield(player_controller)
        else:
            return False
            
    def cast_fireball(self, position, direction):
        """Cast fireball spell"""
        print(f"Casting fireball from {position} in direction {direction}")
        
        # Create fireball projectile
        projectile = self.create_projectile(
            position=position,
            direction=direction,
            speed=20.0,
            effect_type="fireball",
            damage=25
        )
        
        # Create visual effect
        effect = self.create_fireball_effect(position)
        self.active_effects.append(effect)
        
        return True
        
    def cast_heal(self, player_controller):
        """Cast healing spell"""
        if player_controller:
            heal_amount = 15
            player_controller.heal(heal_amount)
            print(f"Healed for {heal_amount} health")
            
            # Create healing visual effect
            effect = self.create_heal_effect(player_controller.get_position())
            self.active_effects.append(effect)
            
            return True
        return False
        
    def cast_lightning_bolt(self, position, direction):
        """Cast lightning bolt spell"""
        print(f"Casting lightning bolt from {position}")
        
        # Create instant ray-based attack
        hit_position = self.cast_ray(position, direction, 50.0)
        
        if hit_position:
            # Create lightning effect
            effect = self.create_lightning_effect(position, hit_position)
            self.active_effects.append(effect)

            # Apply damage to creatures in area
            if self.creature_manager:
                # Damage creatures near hit position
                damage_radius = 3.0
                damaged_creatures = self.creature_manager.damage_creatures_in_area(
                    hit_position, damage_radius, self.lightning_damage
                )

                if damaged_creatures:
                    print(f"Lightning bolt damaged {len(damaged_creatures)} creatures")
                else:
                    print(f"Lightning hit at {hit_position} (no creatures hit)")

            return True
            
        return True
        
    def cast_shield(self, player_controller):
        """Cast shield spell"""
        if player_controller:
            print("Shield activated")
            
            # Create shield visual effect
            effect = self.create_shield_effect(player_controller.get_position())
            self.active_effects.append(effect)
            
            # Apply shield buff to player (placeholder - could implement actual buff system)
            print("Shield buff applied - increased defense for 5 seconds")
            return True
        return False
        
    def create_projectile(self, position, direction, speed, effect_type, damage):
        """Create a magical projectile"""
        projectile = {
            'position': Point3(position),
            'direction': Vec3(direction).normalized(),
            'speed': speed,
            'effect_type': effect_type,
            'damage': damage,
            'distance_traveled': 0.0,
            'max_distance': 30.0,
            'visual_node': None
        }
        
        # Create visual representation
        if effect_type == "fireball":
            visual = self.create_fireball_visual(position)
            projectile['visual_node'] = visual
            
        # Store projectile for updating
        if not hasattr(self, 'active_projectiles'):
            self.active_projectiles = []
        self.active_projectiles.append(projectile)
        
        return projectile
        
    def cast_ray(self, origin, direction, max_distance):
        """Cast a ray to find hit position"""
        # Create collision ray
        ray = CollisionRay()
        ray.setOrigin(origin)
        ray.setDirection(direction)
        
        # Perform ray casting
        # For now, return a position along the ray
        hit_distance = random.uniform(10, max_distance)
        hit_position = origin + direction * hit_distance
        
        return hit_position
        
    def create_fireball_effect(self, position):
        """Create fireball visual effect"""
        # Create a simple fireball representation
        cm = CardMaker("fireball")
        cm.setFrame(-0.5, 0.5, -0.5, 0.5)
        fireball_node = self.render.attachNewNode(cm.generate())
        fireball_node.setPos(position)
        fireball_node.setColor(1, 0.3, 0, 1)  # Orange-red fireball
        fireball_node.setBillboardPointEye()  # Always face camera
        
        effect = MagicEffect(position, duration=1.0)
        effect.visual_node = fireball_node
        
        return effect
        
    def create_heal_effect(self, position):
        """Create healing visual effect"""
        # Create green sparkles for healing
        cm = CardMaker("heal_effect")
        cm.setFrame(-1, 1, -1, 1)
        heal_node = self.render.attachNewNode(cm.generate())
        heal_node.setPos(position + Vec3(0, 0, 1))
        heal_node.setColor(0.2, 1, 0.3, 0.7)  # Green healing effect
        heal_node.setBillboardPointEye()
        
        effect = MagicEffect(position, duration=2.0)
        effect.visual_node = heal_node
        
        return effect
        
    def create_lightning_effect(self, start_pos, end_pos):
        """Create lightning bolt visual effect"""
        # Create a line representing lightning
        cm = CardMaker("lightning")
        cm.setFrame(-0.1, 0.1, 0, 1)
        lightning_node = self.render.attachNewNode(cm.generate())
        lightning_node.setPos(start_pos)
        lightning_node.lookAt(end_pos)
        lightning_node.setColor(0.8, 0.8, 1, 1)  # Bright blue-white
        
        # Scale to match distance
        distance = (end_pos - start_pos).length()
        lightning_node.setScale(1, distance, 1)
        
        effect = MagicEffect(start_pos, duration=0.2)  # Very brief effect
        effect.visual_node = lightning_node
        
        return effect
        
    def create_shield_effect(self, position):
        """Create shield visual effect"""
        # Create blue dome for shield
        cm = CardMaker("shield")
        cm.setFrame(-1.5, 1.5, -1.5, 1.5)
        shield_node = self.render.attachNewNode(cm.generate())
        shield_node.setPos(position)
        shield_node.setColor(0.3, 0.5, 1, 0.3)  # Translucent blue
        shield_node.setBillboardPointEye()
        
        effect = MagicEffect(position, duration=5.0)  # Shield lasts longer
        effect.visual_node = shield_node
        
        return effect
        
    def create_fireball_visual(self, position):
        """Create visual node for fireball projectile"""
        cm = CardMaker("fireball_projectile")
        cm.setFrame(-0.3, 0.3, -0.3, 0.3)
        fireball_node = self.render.attachNewNode(cm.generate())
        fireball_node.setPos(position)
        fireball_node.setColor(1, 0.4, 0.1, 1)  # Bright orange
        fireball_node.setBillboardPointEye()
        
        return fireball_node
        
    def equip_spell(self, spell_slot, spell_name):
        """Equip a spell to a specific slot"""
        if not (0 <= spell_slot < len(self.active_spells)):
            return False
            
        if spell_name in self.available_spells:
            self.active_spells[spell_slot] = self.available_spells[spell_name]
            print(f"Equipped {spell_name} to slot {spell_slot}")
            return True
        return False
        
    def get_active_spell(self, slot):
        """Get the spell in the specified slot"""
        if 0 <= slot < len(self.active_spells):
            return self.active_spells[slot]
        return None
        
    def get_spell_info(self, slot):
        """Get information about the spell in the specified slot"""
        spell = self.get_active_spell(slot)
        if spell:
            cooldown_remaining = spell.get_remaining_cooldown(self.time)
            return {
                'name': spell.name,
                'mana_cost': spell.mana_cost,
                'cooldown': spell.cooldown,
                'cooldown_remaining': cooldown_remaining,
                'can_cast': cooldown_remaining <= 0
            }
        return None
        
    def update(self, dt):
        """Update magic system"""
        self.time += dt
        
        # Update active effects
        effects_to_remove = []
        for effect in self.active_effects:
            effect.update(dt)
            if not effect.active:
                effects_to_remove.append(effect)
                
        # Remove expired effects
        for effect in effects_to_remove:
            effect.cleanup()
            self.active_effects.remove(effect)
            
        # Update projectiles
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
        """Cleanup magic system"""
        # Remove all active effects
        for effect in self.active_effects:
            effect.cleanup()
        self.active_effects.clear()
        
        self.ignoreAll()