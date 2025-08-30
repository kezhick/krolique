"""
Asset Manager System
Handles loading and management of game assets including models, textures, and sounds.
"""

from panda3d.core import (
    Vec3, Vec4, CardMaker, Texture, PNMImage,
    Loader, TextureStage
)
from direct.showbase import DirectObject
import os
import math
import random

class AssetManager(DirectObject.DirectObject):
    """
    Asset manager for loading and managing game assets.
    Handles models, textures, sounds, and other game resources.
    """
    
    def __init__(self, loader, render_node=None):
        DirectObject.DirectObject.__init__(self)
        
        self.loader = loader
        self.render = render_node  # Will be set later if None
        
        # Asset caches
        self.models = {}
        self.textures = {}
        self.sounds = {}
        
        # Asset paths
        self.asset_paths = {
            'models': 'assets/models/',
            'textures': 'assets/textures/',
            'sounds': 'assets/sounds/'
        }
        
        # Initialize placeholder assets
        self.create_placeholder_assets()
        
    def create_placeholder_assets(self):
        """Create placeholder assets for testing"""
        print("Creating placeholder assets...")
        
        # Create placeholder textures
        self.create_placeholder_textures()
        
        # Create placeholder models
        self.create_placeholder_models()
        
        # Register sound asset paths
        self.register_sound_assets()
        
    def create_placeholder_textures(self):
        """Create procedural placeholder textures with patterns"""
        # Stone wall texture with noise pattern
        stone_texture = self.create_stone_texture('stone_wall', (0.4, 0.35, 0.3, 1))
        self.textures['stone_wall'] = stone_texture

        # Stone floor texture with tile pattern
        floor_texture = self.create_floor_texture('stone_floor', (0.3, 0.25, 0.2, 1))
        self.textures['stone_floor'] = floor_texture

        # Wood texture with grain pattern
        wood_texture = self.create_wood_texture('wood', (0.4, 0.25, 0.15, 1))
        self.textures['wood'] = wood_texture

        # Metal texture with specular highlights
        metal_texture = self.create_metal_texture('metal', (0.6, 0.6, 0.7, 1))
        self.textures['metal'] = metal_texture

        # Magic crystal texture with glow effect
        crystal_texture = self.create_crystal_texture('crystal', (0.5, 0.2, 1.0, 0.8))
        self.textures['crystal'] = crystal_texture

        # Creature skin textures
        bone_texture = self.create_bone_texture('bone', (0.9, 0.9, 0.8, 1))
        self.textures['bone'] = bone_texture

        flesh_texture = self.create_flesh_texture('decayed_flesh', (0.6, 0.4, 0.3, 1))
        self.textures['decayed_flesh'] = flesh_texture

        shadow_texture = self.create_shadow_texture('shadow', (0.2, 0.1, 0.3, 0.7))
        self.textures['shadow'] = shadow_texture

        print(f"Created {len(self.textures)} procedural placeholder textures")

        # Generate normal maps for enhanced lighting
        self.generate_normal_maps()

        # Create particle textures for magic effects
        self.generate_particle_textures()

    def generate_normal_maps(self):
        """Generate normal maps for textures to enhance lighting"""
        print("Generating normal maps...")

        # Stone wall normal map
        stone_normal = self.create_stone_normal_map()
        self.textures['stone_wall_normal'] = stone_normal

        # Wood normal map
        wood_normal = self.create_wood_normal_map()
        self.textures['wood_normal'] = wood_normal

        # Metal normal map
        metal_normal = self.create_metal_normal_map()
        self.textures['metal_normal'] = metal_normal

        print("Normal maps generated")

    def generate_particle_textures(self):
        """Generate particle textures for magic effects"""
        print("Generating particle textures...")

        # Fire particle
        fire_particle = self.create_fire_particle()
        self.textures['fire_particle'] = fire_particle

        # Spark particle
        spark_particle = self.create_spark_particle()
        self.textures['spark_particle'] = spark_particle

        # Smoke particle
        smoke_particle = self.create_smoke_particle()
        self.textures['smoke_particle'] = smoke_particle

        # Magic glow
        magic_glow = self.create_magic_glow()
        self.textures['magic_glow'] = magic_glow

        print("Particle textures generated")
        
    def create_solid_color_texture(self, name, color):
        """Create a solid color texture"""
        # Create a 64x64 solid color texture (RGB only for simplicity)
        image = PNMImage(64, 64)
        image.fill(color[0], color[1], color[2])

        texture = Texture(name)
        texture.load(image)

        return texture

    def create_stone_texture(self, name, base_color):
        """Create a stone texture with noise pattern"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Add noise variation
                noise = (hash((x * 31 + y * 17) % 256) / 256.0 - 0.5) * 0.2
                r = min(1.0, max(0.0, base_color[0] + noise))
                g = min(1.0, max(0.0, base_color[1] + noise))
                b = min(1.0, max(0.0, base_color[2] + noise))

                # Add some darker spots for stone variation
                if (x + y) % 23 < 3:
                    r *= 0.8
                    g *= 0.8
                    b *= 0.8

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_floor_texture(self, name, base_color):
        """Create a stone floor texture with tile pattern"""
        image = PNMImage(128, 128)
        tile_size = 32

        for y in range(128):
            for x in range(128):
                # Create tile pattern
                tile_x = x // tile_size
                tile_y = y // tile_size
                in_tile = ((x % tile_size) > 2) and ((y % tile_size) > 2)

                if in_tile:
                    # Tile surface
                    r, g, b = base_color[0] * 1.1, base_color[1] * 1.1, base_color[2] * 1.1
                else:
                    # Grout lines
                    r, g, b = base_color[0] * 0.7, base_color[1] * 0.7, base_color[2] * 0.7

                # Add subtle noise
                noise = (hash((x * 7 + y * 13) % 256) / 256.0 - 0.5) * 0.1
                r = min(1.0, max(0.0, r + noise))
                g = min(1.0, max(0.0, g + noise))
                b = min(1.0, max(0.0, b + noise))

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_wood_texture(self, name, base_color):
        """Create a wood texture with grain pattern"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Wood grain pattern using sine waves
                grain1 = math.sin(y * 0.1) * 0.1
                grain2 = math.sin(y * 0.05 + x * 0.02) * 0.05

                r = min(1.0, max(0.0, base_color[0] + grain1 + grain2))
                g = min(1.0, max(0.0, base_color[1] + grain1 + grain2))
                b = min(1.0, max(0.0, base_color[2] + grain1 + grain2))

                # Add some wood knots
                if (x * y) % 1543 < 50:
                    r *= 0.9
                    g *= 0.8
                    b *= 0.7

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_metal_texture(self, name, base_color):
        """Create a metal texture with specular highlights"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Base metal color
                r, g, b = base_color[0], base_color[1], base_color[2]

                # Add specular highlights
                highlight = math.sin(x * 0.2) * math.cos(y * 0.2) * 0.2
                r = min(1.0, max(0.0, r + highlight))
                g = min(1.0, max(0.0, g + highlight))
                b = min(1.0, max(0.0, b + highlight))

                # Add some rust spots
                if (x * 7 + y * 11) % 127 < 10:
                    r *= 0.8
                    g *= 0.6
                    b *= 0.5

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_crystal_texture(self, name, base_color):
        """Create a crystal texture with glow effect"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Crystal facets pattern
                facet = abs(math.sin(x * 0.1) * math.sin(y * 0.1)) * 0.3

                r = min(1.0, max(0.0, base_color[0] + facet))
                g = min(1.0, max(0.0, base_color[1] + facet))
                b = min(1.0, max(0.0, base_color[2] + facet))

                # Add sparkle effect
                if (x * y) % 89 < 5:
                    r = min(1.0, r * 1.5)
                    g = min(1.0, g * 1.5)
                    b = min(1.0, b * 1.5)

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_bone_texture(self, name, base_color):
        """Create a bone texture with subtle variations"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Bone-like porous texture
                pore = math.sin(x * 0.3) * math.cos(y * 0.3) * 0.1

                r = min(1.0, max(0.0, base_color[0] + pore))
                g = min(1.0, max(0.0, base_color[1] + pore))
                b = min(1.0, max(0.0, base_color[2] + pore))

                # Add some darker spots
                if (x * 13 + y * 17) % 97 < 8:
                    r *= 0.9
                    g *= 0.9
                    b *= 0.9

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_stone_normal_map(self):
        """Create a normal map for stone textures"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Create bump pattern for stone
                bump1 = math.sin(x * 0.1) * math.cos(y * 0.1) * 0.2
                bump2 = math.sin(x * 0.05 + y * 0.07) * 0.15

                # Normal map components (RGB = XYZ)
                nx = 0.5 + bump1 + bump2  # X normal (red)
                ny = 0.5 + bump1 - bump2  # Y normal (green)
                nz = 0.8 + abs(bump1) * 0.2  # Z normal (blue) - facing outward

                # Clamp to 0-1 range
                nx = min(1.0, max(0.0, nx))
                ny = min(1.0, max(0.0, ny))
                nz = min(1.0, max(0.0, nz))

                image.setXel(x, y, nx, ny, nz)

        texture = Texture('stone_normal')
        texture.load(image)
        return texture

    def create_wood_normal_map(self):
        """Create a normal map for wood textures"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Wood grain bump pattern
                grain1 = math.sin(y * 0.05) * 0.3
                grain2 = math.sin(y * 0.1 + x * 0.02) * 0.2

                # Add some wood knots
                knot_x = (x - 64) / 64.0
                knot_y = (y - 64) / 64.0
                knot_dist = math.sqrt(knot_x * knot_x + knot_y * knot_y)
                knot = 0
                if knot_dist < 0.3:
                    knot = (0.3 - knot_dist) * 2.0

                nx = 0.5 + grain1 + grain2 + knot * 0.5
                ny = 0.5 + grain1 - grain2
                nz = 0.7 + abs(grain1) * 0.3 + knot * 0.3

                nx = min(1.0, max(0.0, nx))
                ny = min(1.0, max(0.0, ny))
                nz = min(1.0, max(0.0, nz))

                image.setXel(x, y, nx, ny, nz)

        texture = Texture('wood_normal')
        texture.load(image)
        return texture

    def create_metal_normal_map(self):
        """Create a normal map for metal textures"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Metal surface with small scratches
                scratch1 = math.sin(x * 0.2) * math.cos(y * 0.2) * 0.1
                scratch2 = math.sin(x * 0.15 + y * 0.25) * 0.08

                # Add dents
                dent = 0
                if (x * y) % 487 < 20:
                    dent = 0.2

                nx = 0.5 + scratch1 + scratch2 + dent
                ny = 0.5 + scratch1 - scratch2
                nz = 0.9 + abs(scratch1) * 0.1 - dent * 0.5

                nx = min(1.0, max(0.0, nx))
                ny = min(1.0, max(0.0, ny))
                nz = min(1.0, max(0.0, nz))

                image.setXel(x, y, nx, ny, nz)

        texture = Texture('metal_normal')
        texture.load(image)
        return texture

    def create_fire_particle(self):
        """Create a fire particle texture"""
        image = PNMImage(64, 64)

        for y in range(64):
            for x in range(64):
                # Distance from center
                dx = (x - 32) / 32.0
                dy = (y - 32) / 32.0
                distance = math.sqrt(dx * dx + dy * dy)

                if distance <= 1.0:
                    # Fire gradient: red at bottom, yellow at top
                    fire_intensity = 1.0 - distance
                    height_factor = (32 - y) / 32.0

                    r = fire_intensity * (1.0 + height_factor * 0.5)
                    g = fire_intensity * (0.5 + height_factor * 0.5)
                    b = fire_intensity * 0.2
                    a = fire_intensity * (0.8 + random.uniform(-0.2, 0.2))

                    r = min(1.0, max(0.0, r))
                    g = min(1.0, max(0.0, g))
                    b = min(1.0, max(0.0, b))
                    a = min(1.0, max(0.0, a))

                    image.setXelA(x, y, r, g, b, a)
                else:
                    image.setXelA(x, y, 0, 0, 0, 0)

        texture = Texture('fire_particle')
        texture.load(image)
        return texture

    def create_spark_particle(self):
        """Create a spark particle texture"""
        image = PNMImage(32, 32)

        for y in range(32):
            for x in range(32):
                dx = (x - 16) / 16.0
                dy = (y - 16) / 16.0
                distance = math.sqrt(dx * dx + dy * dy)

                if distance <= 1.0:
                    # Bright white spark with glow
                    intensity = 1.0 - distance * distance
                    r = intensity
                    g = intensity
                    b = intensity * 1.2  # Slightly blue tint
                    a = intensity

                    image.setXelA(x, y, r, g, b, a)
                else:
                    image.setXelA(x, y, 0, 0, 0, 0)

        texture = Texture('spark_particle')
        texture.load(image)
        return texture

    def create_smoke_particle(self):
        """Create a smoke particle texture"""
        image = PNMImage(64, 64)

        for y in range(64):
            for x in range(64):
                dx = (x - 32) / 32.0
                dy = (y - 32) / 32.0
                distance = math.sqrt(dx * dx + dy * dy)

                if distance <= 1.0:
                    # Gray smoke with soft edges
                    smoke_density = 1.0 - distance
                    # Add some noise
                    noise = (hash((x * 7 + y * 11) % 256) / 256.0 - 0.5) * 0.2

                    gray = 0.3 + smoke_density * 0.4 + noise
                    gray = min(1.0, max(0.0, gray))
                    a = smoke_density * 0.6

                    image.setXelA(x, y, gray, gray, gray, a)
                else:
                    image.setXelA(x, y, 0, 0, 0, 0)

        texture = Texture('smoke_particle')
        texture.load(image)
        return texture

    def create_magic_glow(self):
        """Create a magic glow texture"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                dx = (x - 64) / 64.0
                dy = (y - 64) / 64.0
                distance = math.sqrt(dx * dx + dy * dy)

                if distance <= 1.0:
                    # Magical glow: purple/blue with sparkle
                    glow_intensity = 1.0 - distance * distance
                    sparkle = math.sin(x * 0.5) * math.cos(y * 0.5) * 0.2

                    r = glow_intensity * 0.6 + sparkle
                    g = glow_intensity * 0.4 + sparkle
                    b = glow_intensity * 1.0 + sparkle * 1.5
                    a = glow_intensity * 0.8

                    r = min(1.0, max(0.0, r))
                    g = min(1.0, max(0.0, g))
                    b = min(1.0, max(0.0, b))
                    a = min(1.0, max(0.0, a))

                    image.setXelA(x, y, r, g, b, a)
                else:
                    image.setXelA(x, y, 0, 0, 0, 0)

        texture = Texture('magic_glow')
        texture.load(image)
        return texture

    def create_flesh_texture(self, name, base_color):
        """Create decayed flesh texture"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Base flesh color with decay variation
                decay = (hash((x * 23 + y * 29) % 256) / 256.0 - 0.5) * 0.2

                r = min(1.0, max(0.0, base_color[0] + decay))
                g = min(1.0, max(0.0, base_color[1] + decay))
                b = min(1.0, max(0.0, base_color[2] + decay))

                # Add decay spots
                if (x * y) % 337 < 20:
                    r *= 0.7
                    g *= 0.8
                    b *= 0.6

                if len(base_color) > 3:
                    image.setXelA(x, y, r, g, b, base_color[3])
                else:
                    image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_shadow_texture(self, name, base_color):
        """Create shadow texture with transparency"""
        image = PNMImage(128, 128)

        for y in range(128):
            for x in range(128):
                # Create gradient shadow effect
                distance_from_center = math.sqrt((x - 64) ** 2 + (y - 64) ** 2)
                alpha = max(0.0, 1.0 - distance_from_center / 64.0)

                r = base_color[0]
                g = base_color[1]
                b = base_color[2]

                # Add some noise to the shadow
                noise = (hash((x * 19 + y * 31) % 256) / 256.0 - 0.5) * 0.1
                alpha = min(1.0, max(0.0, alpha + noise))

                image.setXelA(x, y, r, g, b, alpha)

        texture = Texture(name)
        texture.load(image)
        return texture
        
    def create_placeholder_models(self):
        """Create basic placeholder models using CardMaker"""
        # Skip model creation if no render node available
        if not self.render:
            print("No render node available, skipping model creation")
            return
            
        # Weapon models
        self.models['sword'] = self.create_sword_model()
        self.models['crossbow'] = self.create_crossbow_model()
        self.models['staff'] = self.create_staff_model()
        
        # Creature models
        self.models['skeleton'] = self.create_skeleton_model()
        self.models['ghoul'] = self.create_ghoul_model()
        self.models['wraith'] = self.create_wraith_model()
        self.models['knight'] = self.create_knight_model()
        self.models['sorcerer'] = self.create_sorcerer_model()
        
        # Environmental models
        self.models['torch'] = self.create_torch_model()
        self.models['pillar'] = self.create_pillar_model()
        self.models['chest'] = self.create_chest_model()
        self.models['door'] = self.create_door_model()
        
        print(f"Created {len(self.models)} placeholder models")
        
    def create_sword_model(self):
        """Create a simple sword model"""
        cm = CardMaker("sword")
        cm.setFrame(-0.1, 0.1, -1.0, 0.2)
        sword_node = self.render.attachNewNode(cm.generate())
        sword_node.setTexture(self.textures['metal'])
        sword_node.detachNode()  # Remove from scene, we'll attach when needed
        return sword_node
        
    def create_crossbow_model(self):
        """Create a simple crossbow model"""
        cm = CardMaker("crossbow")
        cm.setFrame(-0.3, 0.3, -0.2, 0.2)
        crossbow_node = self.render.attachNewNode(cm.generate())
        crossbow_node.setTexture(self.textures['wood'])
        crossbow_node.detachNode()
        return crossbow_node
        
    def create_staff_model(self):
        """Create a simple magic staff model"""
        # Staff shaft
        cm = CardMaker("staff_shaft")
        cm.setFrame(-0.05, 0.05, -1.5, 0.5)
        staff_node = self.render.attachNewNode(cm.generate())
        staff_node.setTexture(self.textures['wood'])
        
        # Magic crystal at top
        crystal_cm = CardMaker("staff_crystal")
        crystal_cm.setFrame(-0.1, 0.1, -0.1, 0.1)
        crystal_node = staff_node.attachNewNode(crystal_cm.generate())
        crystal_node.setPos(0, 0, 1.8)
        crystal_node.setTexture(self.textures['crystal'])
        
        staff_node.detachNode()
        return staff_node
        
    def create_skeleton_model(self):
        """Create a simple skeleton model"""
        cm = CardMaker("skeleton")
        cm.setFrame(-0.5, 0.5, -1.0, 1.0)
        skeleton_node = self.render.attachNewNode(cm.generate())
        skeleton_node.setTexture(self.textures['bone'])
        skeleton_node.setBillboardPointEye()
        skeleton_node.detachNode()
        return skeleton_node
        
    def create_ghoul_model(self):
        """Create a simple ghoul model"""
        cm = CardMaker("ghoul")
        cm.setFrame(-0.6, 0.6, -1.2, 1.2)
        ghoul_node = self.render.attachNewNode(cm.generate())
        ghoul_node.setTexture(self.textures['decayed_flesh'])
        ghoul_node.setBillboardPointEye()
        ghoul_node.detachNode()
        return ghoul_node
        
    def create_wraith_model(self):
        """Create a simple shadow wraith model"""
        cm = CardMaker("wraith")
        cm.setFrame(-0.8, 0.8, -1.5, 1.5)
        wraith_node = self.render.attachNewNode(cm.generate())
        wraith_node.setTexture(self.textures['shadow'])
        wraith_node.setBillboardPointEye()
        wraith_node.detachNode()
        return wraith_node
        
    def create_knight_model(self):
        """Create a simple undead knight model"""
        cm = CardMaker("knight")
        cm.setFrame(-0.7, 0.7, -1.8, 1.8)
        knight_node = self.render.attachNewNode(cm.generate())
        knight_node.setTexture(self.textures['metal'])
        knight_node.setBillboardPointEye()
        knight_node.detachNode()
        return knight_node
        
    def create_sorcerer_model(self):
        """Create a simple dark sorcerer model"""
        cm = CardMaker("sorcerer")
        cm.setFrame(-0.6, 0.6, -1.6, 1.6)
        sorcerer_node = self.render.attachNewNode(cm.generate())
        sorcerer_node.setColor(0.4, 0.1, 0.6, 1)  # Dark purple robes
        sorcerer_node.setBillboardPointEye()
        sorcerer_node.detachNode()
        return sorcerer_node
        
    def create_torch_model(self):
        """Create a simple torch model"""
        # Torch holder
        cm = CardMaker("torch_holder")
        cm.setFrame(-0.1, 0.1, -0.5, 0.1)
        torch_node = self.render.attachNewNode(cm.generate())
        torch_node.setTexture(self.textures['metal'])
        
        # Flame effect (simple orange quad)
        flame_cm = CardMaker("flame")
        flame_cm.setFrame(-0.2, 0.2, -0.3, 0.3)
        flame_node = torch_node.attachNewNode(flame_cm.generate())
        flame_node.setPos(0, 0, 0.4)
        flame_node.setColor(1, 0.5, 0.1, 0.8)
        flame_node.setBillboardPointEye()
        
        torch_node.detachNode()
        return torch_node
        
    def create_pillar_model(self):
        """Create a simple stone pillar model"""
        cm = CardMaker("pillar")
        cm.setFrame(-0.5, 0.5, -2.0, 2.0)
        pillar_node = self.render.attachNewNode(cm.generate())
        pillar_node.setTexture(self.textures['stone_wall'])
        pillar_node.detachNode()
        return pillar_node
        
    def create_chest_model(self):
        """Create a simple treasure chest model"""
        cm = CardMaker("chest")
        cm.setFrame(-0.4, 0.4, -0.3, 0.3)
        chest_node = self.render.attachNewNode(cm.generate())
        chest_node.setTexture(self.textures['wood'])
        chest_node.detachNode()
        return chest_node
        
    def create_door_model(self):
        """Create a simple door model"""
        cm = CardMaker("door")
        cm.setFrame(-1.0, 1.0, -2.0, 2.0)
        door_node = self.render.attachNewNode(cm.generate())
        door_node.setTexture(self.textures['wood'])
        door_node.detachNode()
        return door_node
        
    def register_sound_assets(self):
        """Register sound asset file paths"""
        # This would normally load actual sound files
        # For now, we just register the paths used by the audio system
        
        sound_files = {
            # Ambient sounds
            'dungeon_ambience': 'assets/sounds/ambient/dungeon_ambience.ogg',
            'wind_howl': 'assets/sounds/ambient/wind_howl.ogg',
            'water_drip': 'assets/sounds/ambient/water_drip.ogg',
            'thunder': 'assets/sounds/ambient/thunder.ogg',
            'torch_fire': 'assets/sounds/ambient/torch_fire.ogg',
            
            # Combat sounds
            'sword_swing': 'assets/sounds/combat/sword_swing.ogg',
            'sword_hit': 'assets/sounds/combat/sword_hit.ogg',
            'crossbow_fire': 'assets/sounds/combat/crossbow_fire.ogg',
            'crossbow_reload': 'assets/sounds/combat/crossbow_reload.ogg',
            'staff_hit': 'assets/sounds/combat/staff_hit.ogg',
            
            # Magic sounds
            'fireball_cast': 'assets/sounds/magic/fireball_cast.ogg',
            'fireball_hit': 'assets/sounds/magic/fireball_hit.ogg',
            'lightning_cast': 'assets/sounds/magic/lightning_cast.ogg',
            'lightning_hit': 'assets/sounds/magic/lightning_hit.ogg',
            'heal_spell': 'assets/sounds/magic/heal_spell.ogg',
            'shield_activate': 'assets/sounds/magic/shield_activate.ogg',
            
            # Creature sounds
            'skeleton_bones': 'assets/sounds/creatures/skeleton_bones.ogg',
            'skeleton_attack': 'assets/sounds/creatures/skeleton_attack.ogg',
            'ghoul_growl': 'assets/sounds/creatures/ghoul_growl.ogg',
            'ghoul_bite': 'assets/sounds/creatures/ghoul_bite.ogg',
            'wraith_whisper': 'assets/sounds/creatures/wraith_whisper.ogg',
            'wraith_teleport': 'assets/sounds/creatures/wraith_teleport.ogg',
            
            # Interactive sounds
            'door_open': 'assets/sounds/interactive/door_open.ogg',
            'chest_open': 'assets/sounds/interactive/chest_open.ogg',
            'footstep_stone': 'assets/sounds/interactive/footstep_stone.ogg',
            'torch_light': 'assets/sounds/interactive/torch_light.ogg',
            'item_pickup': 'assets/sounds/interactive/item_pickup.ogg'
        }
        
        self.sounds.update(sound_files)
        print(f"Registered {len(sound_files)} sound asset paths")
        
    def get_model(self, model_name):
        """Get a model by name"""
        if model_name in self.models:
            # Return a copy of the model
            original = self.models[model_name]
            if self.render:
                copy = original.copyTo(self.render)
                copy.detachNode()  # Detach so it can be positioned where needed
                return copy
            else:
                return original
        else:
            print(f"Model '{model_name}' not found")
            return None
            
    def get_texture(self, texture_name):
        """Get a texture by name"""
        return self.textures.get(texture_name, None)
        
    def get_sound_path(self, sound_name):
        """Get sound file path by name"""
        return self.sounds.get(sound_name, None)
        
    def apply_texture_to_node(self, node, texture_name):
        """Apply a texture to a node"""
        texture = self.get_texture(texture_name)
        if texture:
            node.setTexture(texture)
            return True
        return False
        
    def list_assets(self):
        """List all available assets"""
        print("Available Assets:")
        print(f"Models: {list(self.models.keys())}")
        print(f"Textures: {list(self.textures.keys())}")
        print(f"Sounds: {len(self.sounds)} registered paths")
        
    def cleanup(self):
        """Cleanup asset manager"""
        # Clean up model nodes
        for model_name, model_node in self.models.items():
            if not model_node.isEmpty():
                model_node.removeNode()
                
        # Clear texture cache
        for texture_name, texture in self.textures.items():
            # Textures are automatically managed by Panda3D
            pass
            
        self.models.clear()
        self.textures.clear()
        self.sounds.clear()
        
        self.ignoreAll()