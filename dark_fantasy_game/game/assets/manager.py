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
        self.fonts = {}
        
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
        
        # Create procedural weapon textures
        self.create_procedural_weapon_textures()
        
        # Create gothic UI textures
        self.create_gothic_ui_textures()
        
        # Create pixel art font textures
        self.create_pixel_art_fonts()
        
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

        # Новые материалы
        brick_texture = self.create_brick_texture('brick', (0.6, 0.2, 0.1, 1))
        self.textures['brick'] = brick_texture

        fabric_texture = self.create_fabric_texture('fabric', (0.3, 0.3, 0.4, 1))
        self.textures['fabric'] = fabric_texture

        leather_texture = self.create_leather_texture('leather', (0.4, 0.2, 0.1, 1))
        self.textures['leather'] = leather_texture
 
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

        # Карты нормалей для новых материалов
        brick_normal = self.create_brick_normal_map()
        self.textures['brick_normal'] = brick_normal

        fabric_normal = self.create_fabric_normal_map()
        self.textures['fabric_normal'] = fabric_normal

        leather_normal = self.create_leather_normal_map()
        self.textures['leather_normal'] = leather_normal
 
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
        
    def create_procedural_weapon_textures(self):
        """Create procedural textures for different weapon types"""
        print("Generating procedural weapon textures...")
        
        # Sword textures - different metals
        self.textures['sword_steel'] = self.generate_sword_texture('steel')
        self.textures['sword_iron'] = self.generate_sword_texture('iron')
        self.textures['sword_enchanted'] = self.generate_sword_texture('enchanted')
        
        # Crossbow textures - different woods
        self.textures['crossbow_oak'] = self.generate_crossbow_texture('oak')
        self.textures['crossbow_mahogany'] = self.generate_crossbow_texture('mahogany')
        self.textures['crossbow_composite'] = self.generate_crossbow_texture('composite')
        
        # Staff textures - different magical types
        self.textures['staff_elder'] = self.generate_staff_texture('elder')
        self.textures['staff_ash'] = self.generate_staff_texture('ash')
        self.textures['staff_crystal'] = self.generate_staff_texture('crystal')

        # Новые текстуры оружия
        self.textures['sword_ornate'] = self.generate_ornate_sword_texture()
        self.textures['staff_runic'] = self.generate_runic_staff_texture()
        
        print(f"Generated {11} procedural weapon textures")
        
    def generate_sword_texture(self, sword_type):
        """Generate procedural sword texture with material-specific properties"""
        image = PNMImage(256, 256)
        
        # Base metal colors
        metal_colors = {
            'steel': (0.8, 0.8, 0.85, 1.0),
            'iron': (0.6, 0.55, 0.5, 1.0),
            'enchanted': (0.7, 0.8, 1.0, 1.0)
        }
        
        base_color = metal_colors.get(sword_type, metal_colors['steel'])
        
        for y in range(256):
            for x in range(256):
                # Generate base metal texture
                metal_noise = self.perlin_noise(x * 0.05, y * 0.05, sword_type) * 0.15
                
                # Add forge marks (horizontal lines)
                forge_pattern = 0
                if y % 8 < 2:  # Every 8 pixels, 2 pixels wide lines
                    forge_pattern = self.perlin_noise(x * 0.1, y * 0.02, sword_type + '_forge') * 0.1
                    
                # Add edge wear (brighten edges)
                edge_distance = min(x, 256 - x) / 256.0
                edge_wear = (1.0 - edge_distance) * 0.05 if edge_distance < 0.1 else 0
                
                # Add engravings for enchanted swords
                engraving = 0
                if sword_type == 'enchanted':
                    # Simple runic pattern
                    if 80 < x < 176 and y % 32 < 4:  # Central runic lines
                        engraving = math.sin(x * 0.2) * 0.15
                        
                # Combine all layers
                r = base_color[0] + metal_noise + forge_pattern + edge_wear + engraving
                g = base_color[1] + metal_noise + forge_pattern + edge_wear + engraving
                b = base_color[2] + metal_noise + forge_pattern + edge_wear + engraving
                
                # Add magical glow for enchanted swords
                if sword_type == 'enchanted':
                    glow_intensity = math.sin(x * 0.1) * math.cos(y * 0.1) * 0.1
                    b += glow_intensity
                    
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, base_color[3])
                
        texture = Texture(f'sword_{sword_type}')
        texture.load(image)
        return texture
        
    def generate_crossbow_texture(self, wood_type):
        """Generate procedural crossbow texture with wood patterns"""
        image = PNMImage(256, 256)
        
        # Base wood colors
        wood_colors = {
            'oak': (0.6, 0.4, 0.2, 1.0),
            'mahogany': (0.5, 0.25, 0.15, 1.0),
            'composite': (0.4, 0.35, 0.3, 1.0)
        }
        
        base_color = wood_colors.get(wood_type, wood_colors['oak'])
        
        for y in range(256):
            for x in range(256):
                # Generate wood grain (vertical pattern)
                grain_noise = self.perlin_noise(x * 0.02, y * 0.1, wood_type) * 0.2
                
                # Add growth rings (concentric patterns)
                center_x, center_y = 128, 128
                distance = math.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                ring_pattern = math.sin(distance * 0.2) * 0.1
                
                # Add knots (circular imperfections)
                knot_pattern = 0
                for knot_x, knot_y in [(64, 180), (190, 80), (120, 200)]:
                    knot_dist = math.sqrt((x - knot_x) ** 2 + (y - knot_y) ** 2)
                    if knot_dist < 20:
                        knot_pattern += (1.0 - knot_dist / 20.0) * 0.15
                        
                # Metal fittings for composite crossbows
                metal_fitting = 0
                if wood_type == 'composite':
                    # Add metal bands
                    if 120 < y < 140 or 180 < y < 200:
                        metal_fitting = 0.3
                        
                # Combine all layers
                r = base_color[0] + grain_noise + ring_pattern - knot_pattern + metal_fitting * 0.2
                g = base_color[1] + grain_noise + ring_pattern - knot_pattern + metal_fitting * 0.2
                b = base_color[2] + grain_noise + ring_pattern - knot_pattern + metal_fitting * 0.1
                
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, base_color[3])
                
        texture = Texture(f'crossbow_{wood_type}')
        texture.load(image)
        return texture
        
    def generate_staff_texture(self, staff_type):
        """Generate procedural staff texture with magical elements"""
        image = PNMImage(256, 256)
        
        # Base wood colors for staff
        staff_colors = {
            'elder': (0.4, 0.3, 0.2, 1.0),
            'ash': (0.7, 0.6, 0.5, 1.0),
            'crystal': (0.3, 0.2, 0.4, 1.0)
        }
        
        base_color = staff_colors.get(staff_type, staff_colors['elder'])
        
        for y in range(256):
            for x in range(256):
                # Generate aged wood texture
                wood_noise = self.perlin_noise(x * 0.03, y * 0.08, staff_type) * 0.2
                
                # Add magical runes (vertical symbols)
                rune_pattern = 0
                if x > 100 and x < 156:  # Central rune area
                    rune_intensity = math.sin(y * 0.15) * math.cos(x * 0.1)
                    if abs(rune_intensity) > 0.7:  # Only strong patterns
                        rune_pattern = 0.1
                        
                # Crystal orb at the top
                crystal_glow = 0
                crystal_center_x, crystal_center_y = 128, 50
                crystal_dist = math.sqrt((x - crystal_center_x) ** 2 + (y - crystal_center_y) ** 2)
                
                if crystal_dist < 30:  # Crystal orb radius
                    # Generate crystal structure
                    crystal_noise = self.perlin_noise(x * 0.1, y * 0.1, staff_type + '_crystal')
                    crystal_glow = (1.0 - crystal_dist / 30.0) * 0.4
                    
                    # Different crystal colors based on staff type
                    if staff_type == 'elder':
                        crystal_glow *= 0.8  # Purple glow
                    elif staff_type == 'ash':
                        crystal_glow *= 0.6  # Blue glow
                    elif staff_type == 'crystal':
                        crystal_glow *= 1.2  # Bright white glow
                        
                # Metal bindings
                binding_pattern = 0
                if y % 60 < 8 and y > 80:  # Metal bands every 60 pixels
                    binding_pattern = 0.2
                    
                # Age effects (darker areas)
                age_pattern = self.perlin_noise(x * 0.01, y * 0.01, staff_type + '_age') * 0.1
                
                # Combine all layers
                r = base_color[0] + wood_noise + rune_pattern + crystal_glow * 0.3 + binding_pattern - age_pattern
                g = base_color[1] + wood_noise + rune_pattern + crystal_glow * 0.2 + binding_pattern - age_pattern
                b = base_color[2] + wood_noise + rune_pattern + crystal_glow * 0.8 + binding_pattern - age_pattern
                
                # Special crystal effects
                if crystal_dist < 30:
                    if staff_type == 'elder':
                        r += crystal_glow * 0.5
                        b += crystal_glow * 0.8
                    elif staff_type == 'ash':
                        g += crystal_glow * 0.3
                        b += crystal_glow * 0.7
                    elif staff_type == 'crystal':
                        r += crystal_glow * 0.8
                        g += crystal_glow * 0.8
                        b += crystal_glow * 0.9
                        
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, base_color[3])
                
        texture = Texture(f'staff_{staff_type}')
        texture.load(image)
        return texture
        
    def perlin_noise(self, x, y, seed_string):
        """Simple Perlin-like noise function for texture generation"""
        # Convert seed string to numeric seed
        seed = sum(ord(c) for c in seed_string) % 1000
        
        # Simple noise based on sine functions
        noise = (math.sin(x * 12.9898 + y * 78.233 + seed) * 43758.5453) % 1.0
        noise += (math.sin(x * 15.9898 + y * 85.233 + seed * 2) * 37758.5453) % 1.0
        noise += (math.sin(x * 18.9898 + y * 92.233 + seed * 3) * 31758.5453) % 1.0
        
        return (noise / 3.0) - 0.5  # Normalize to -0.5 to 0.5
        
    def create_gothic_ui_textures(self):
        """Create gothic-themed UI textures for menus and interfaces"""
        print("Generating gothic UI textures...")
        
        # Gothic background patterns
        self.textures['gothic_background'] = self.generate_gothic_background()
        self.textures['gothic_panel'] = self.generate_gothic_panel()
        self.textures['gothic_border'] = self.generate_gothic_border()
        self.textures['gothic_stone'] = self.generate_gothic_stone_texture()
        self.textures['parchment'] = self.generate_parchment_texture()
        
        print(f"Generated {5} gothic UI textures")
        
    def generate_gothic_background(self):
        """Generate dark gothic background with mystical patterns"""
        image = PNMImage(512, 512)
        
        for y in range(512):
            for x in range(512):
                # Base dark gradient
                center_x, center_y = 256, 256
                distance = math.sqrt((x - center_x) ** 2 + (y - center_y) ** 2)
                gradient = 1.0 - (distance / 362.0)  # diagonal distance
                gradient = max(0.0, gradient)
                
                # Dark base colors
                base_r = 0.05 + gradient * 0.03
                base_g = 0.02 + gradient * 0.02
                base_b = 0.08 + gradient * 0.04
                
                # Add mystical pattern overlay
                pattern_noise = self.perlin_noise(x * 0.02, y * 0.02, 'gothic_mystical') * 0.02
                
                # Add subtle purple/blue mystical veins
                vein_pattern = 0
                if x % 50 < 2 or y % 45 < 2:  # Grid pattern
                    vein_intensity = self.perlin_noise(x * 0.1, y * 0.1, 'gothic_veins')
                    if vein_intensity > 0.3:
                        vein_pattern = 0.1
                        
                # Add corner darkness
                corner_distance = min(min(x, 512-x), min(y, 512-y))
                corner_fade = min(1.0, corner_distance / 100.0)
                
                # Combine all layers
                r = (base_r + pattern_noise + vein_pattern * 0.3) * corner_fade
                g = (base_g + pattern_noise + vein_pattern * 0.2) * corner_fade
                b = (base_b + pattern_noise + vein_pattern * 0.5) * corner_fade
                
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, 1.0)
                
        texture = Texture('gothic_background')
        texture.load(image)
        return texture
        
    def generate_gothic_panel(self):
        """Generate gothic panel texture for UI elements"""
        image = PNMImage(256, 256)
        
        for y in range(256):
            for x in range(256):
                # Panel base color
                base_r, base_g, base_b = 0.15, 0.12, 0.18
                
                # Add panel border effects
                border_width = 8
                is_border = (x < border_width or x >= 256 - border_width or 
                           y < border_width or y >= 256 - border_width)
                
                if is_border:
                    # Darker border
                    base_r *= 0.7
                    base_g *= 0.7
                    base_b *= 0.7
                    
                # Add texture noise
                texture_noise = self.perlin_noise(x * 0.05, y * 0.05, 'gothic_panel') * 0.05
                
                # Add subtle gothic pattern
                pattern = 0
                if (x + y) % 32 < 4:  # Diagonal lines
                    pattern = 0.02
                    
                # Combine layers
                r = base_r + texture_noise + pattern
                g = base_g + texture_noise + pattern
                b = base_b + texture_noise + pattern
                
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, 0.9)  # Slightly transparent
                
        texture = Texture('gothic_panel')
        texture.load(image)
        return texture
        
    def generate_gothic_border(self):
        """Generate gothic border texture"""
        image = PNMImage(128, 128)
        
        for y in range(128):
            for x in range(128):
                # Create ornate border pattern
                distance_from_edge = min(min(x, 128-x), min(y, 128-y))
                
                if distance_from_edge < 16:  # Border area
                    # Gold/bronze border color
                    base_r, base_g, base_b = 0.8, 0.6, 0.2
                    
                    # Add ornate pattern
                    ornate_pattern = math.sin(x * 0.3) * math.cos(y * 0.3) * 0.2
                    
                    # Add metallic shine
                    shine = self.perlin_noise(x * 0.1, y * 0.1, 'gothic_shine') * 0.1
                    
                    r = base_r + ornate_pattern + shine
                    g = base_g + ornate_pattern + shine * 0.8
                    b = base_b + ornate_pattern + shine * 0.5
                    
                    alpha = 1.0
                else:
                    # Transparent center
                    r = g = b = 0
                    alpha = 0
                    
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, alpha)
                
        texture = Texture('gothic_border')
        texture.load(image)
        return texture
        
    def generate_gothic_stone_texture(self):
        """Generate gothic stone texture for architectural elements"""
        image = PNMImage(256, 256)
        
        for y in range(256):
            for x in range(256):
                # Base stone color
                base_r, base_g, base_b = 0.3, 0.28, 0.25
                
                # Add stone texture noise
                stone_noise = self.perlin_noise(x * 0.03, y * 0.03, 'gothic_stone') * 0.15
                
                # Add weathering effects
                weathering = self.perlin_noise(x * 0.01, y * 0.01, 'stone_weather') * 0.1
                
                # Add carved details (gothic arches, etc.)
                carved_detail = 0
                if x > 80 and x < 176:  # Central arch area
                    arch_y = abs(y - 128)
                    arch_x = abs(x - 128)
                    if arch_y < 60 and arch_x < 40:
                        arch_pattern = math.sin(arch_y * 0.1) * 0.05
                        carved_detail = arch_pattern
                        
                # Combine layers
                r = base_r + stone_noise + weathering + carved_detail
                g = base_g + stone_noise + weathering + carved_detail
                b = base_b + stone_noise + weathering + carved_detail
                
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXel(x, y, r, g, b)
                
        texture = Texture('gothic_stone')
        texture.load(image)
        return texture
        
    def generate_parchment_texture(self):
        """Generate aged parchment texture for UI backgrounds"""
        image = PNMImage(256, 256)
        
        for y in range(256):
            for x in range(256):
                # Base parchment color
                base_r, base_g, base_b = 0.9, 0.85, 0.7
                
                # Add aging stains
                stain_noise = self.perlin_noise(x * 0.01, y * 0.01, 'parchment_stains') * 0.2
                
                # Add paper texture
                paper_texture = self.perlin_noise(x * 0.2, y * 0.2, 'paper_fiber') * 0.05
                
                # Add edge darkening
                edge_distance = min(min(x, 256-x), min(y, 256-y))
                edge_darken = max(0, (20 - edge_distance) / 20.0) * 0.3
                
                # Combine layers
                r = base_r - stain_noise + paper_texture - edge_darken
                g = base_g - stain_noise * 0.8 + paper_texture - edge_darken
                b = base_b - stain_noise * 1.2 + paper_texture - edge_darken
                
                # Clamp values
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                
                image.setXelA(x, y, r, g, b, 0.95)  # Slightly transparent
                
        texture = Texture('parchment')
        texture.load(image)
        return texture
        
    def create_pixel_art_fonts(self):
        """Create pixel art style font textures for UI elements"""
        print("Generating pixel art font textures...")
        
        # Create different font styles
        self.create_pixel_font_atlas()
        
        print("Pixel art font textures generated")
        
    def create_pixel_font_atlas(self):
        """Create a simple pixel art font atlas with procedural Cyrillic support"""
        # Simple 8x12 pixel font characters
        # Extended to support Cyrillic characters procedurally
        
        char_width = 8
        char_height = 12
        chars_per_row = 16
        # Increase atlas size to accommodate Cyrillic characters
        atlas_width = char_width * chars_per_row
        atlas_height = char_height * 16  # More rows to accommodate Cyrillic set
        
        image = PNMImage(atlas_width, atlas_height)
        
        # Fill with transparent background
        for y in range(atlas_height):
            for x in range(atlas_width):
                image.setXelA(x, y, 0, 0, 0, 0)
                
        # Define simple pixel patterns for key characters
        # This is a very basic implementation - just enough for demonstration
        pixel_patterns = self.get_pixel_font_patterns()
        
        for char_code, pattern in pixel_patterns.items():
            if char_code < 256:  # Only handle basic ASCII
                row = char_code // chars_per_row
                col = char_code % chars_per_row
                
                start_x = col * char_width
                start_y = row * char_height
                
                # Draw the character pattern
                for y in range(len(pattern)):
                    if y < char_height:
                        for x in range(len(pattern[y])):
                            if x < char_width and pattern[y][x] == 1:
                                pixel_x = start_x + x
                                pixel_y = start_y + y
                                # White pixel with full alpha
                                image.setXelA(pixel_x, pixel_y, 1.0, 1.0, 1.0, 1.0)
        
        # Generate procedural Cyrillic characters
        cyrillic_chars = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        
        # Place Cyrillic characters after ASCII characters in the atlas
        # ASCII goes up to 255, so we start Cyrillic at 256
        for i, char in enumerate(cyrillic_chars):
            char_code = 256 + i
            row = char_code // chars_per_row
            col = char_code % chars_per_row
            
            # Ensure we don't exceed atlas bounds
            if row * char_height + char_height <= atlas_height and col * char_width + char_width <= atlas_width:
                start_x = col * char_width
                start_y = row * char_height
                
                # Generate the character procedurally
                pattern = self.compose_character(char)
                
                # Draw the character pattern
                for y in range(len(pattern)):
                    if y < char_height and start_y + y < atlas_height:
                        for x in range(len(pattern[y])):
                            if x < char_width and start_x + x < atlas_width and pattern[y][x] == 1:
                                pixel_x = start_x + x
                                pixel_y = start_y + y
                                # White pixel with full alpha for visibility
                                image.setXelA(pixel_x, pixel_y, 1.0, 1.0, 1.0, 1.0)
                                
        texture = Texture('pixel_font_atlas')
        texture.load(image)
        self.textures['pixel_font_atlas'] = texture
        
        # Store font metrics
        self.font_metrics = {
            'char_width': char_width,
            'char_height': char_height,
            'chars_per_row': chars_per_row,
            'atlas_width': atlas_width,
            'atlas_height': atlas_height
        }
        
    def get_cyrillic_character_coords(self, char):
        """Get the coordinates for a Cyrillic character in the font atlas"""
        # Cyrillic Unicode range starts at 1040 (0x0410) for uppercase
        # and 1072 (0x0430) for lowercase
        cyrillic_chars = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯабвгдеёжзийклмнопрстуфхцчшщъыьэюя"
        
        if char in cyrillic_chars:
            char_index = cyrillic_chars.index(char)
            # Place Cyrillic characters after ASCII characters in the atlas
            # ASCII goes up to 255, so we start Cyrillic at 256
            unicode_code = 256 + char_index
            chars_per_row = self.font_metrics['chars_per_row']
            row = unicode_code // chars_per_row
            col = unicode_code % chars_per_row
            return (row, col)
        return None
        
    def get_pixel_font_patterns(self):
        """Get pixel patterns for basic characters"""
        # Very simple 8x12 pixel font patterns
        # Each pattern is a 2D array where 1 = pixel on, 0 = pixel off
        
        patterns = {
            # Space (32)
            32: [
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # A (65)
            65: [
                [0,0,1,1,1,1,0,0],
                [0,1,1,0,0,1,1,0],
                [0,1,1,0,0,1,1,0],
                [1,1,0,0,0,0,1,1],
                [1,1,0,0,0,0,1,1],
                [1,1,1,1,1,1,1,1],
                [1,1,0,0,0,0,1,1],
                [1,1,0,0,0,0,1,1],
                [1,1,0,0,0,0,1,1],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # B (66)
            66: [
                [1,1,1,1,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,1,1,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,1,1,1,1,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # D (68)
            68: [
                [1,1,1,1,1,0,0,0],
                [1,1,0,0,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,1,1,0,0],
                [1,1,1,1,1,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # F (70)
            70: [
                [1,1,1,1,1,1,1,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0],
                [1,1,1,1,1,1,0,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # G (71)
            71: [
                [0,1,1,1,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,0,0,0,0,0],
                [1,1,0,1,1,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [0,1,1,1,1,1,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # K (75)
            75: [
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,1,1,0,0],
                [1,1,0,1,1,0,0,0],
                [1,1,1,1,0,0,0,0],
                [1,1,1,1,0,0,0,0],
                [1,1,0,1,1,0,0,0],
                [1,1,0,0,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # N (78)
            78: [
                [1,1,0,0,0,1,1,0],
                [1,1,1,0,0,1,1,0],
                [1,1,1,1,0,1,1,0],
                [1,1,0,1,1,1,1,0],
                [1,1,0,0,1,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # R (82)
            82: [
                [1,1,1,1,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [1,1,1,1,1,1,0,0],
                [1,1,0,1,1,0,0,0],
                [1,1,0,0,1,1,0,0],
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # T (84)
            84: [
                [1,1,1,1,1,1,1,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ],
            # Y (89)
            89: [
                [1,1,0,0,0,1,1,0],
                [1,1,0,0,0,1,1,0],
                [0,1,1,0,1,1,0,0],
                [0,0,1,1,1,0,0,0],
                [0,0,0,1,0,0,0,0],
                [0,0,0,1,0,0,0,0],
                [0,0,0,1,0,0,0,0],
                [0,0,0,1,0,0,0,0],
                [0,0,0,1,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0],
                [0,0,0,0,0,0,0,0]
            ]
        }
        
        return patterns
    def get_cyrillic_character_category(self, char):
        """Categorize Cyrillic characters based on their structural properties"""
        # Define character categories based on structural properties
        vertical_stem_chars = "АВЕЗКМНПТХабвгдеёжзийклмнпрстуфхцчшщъыьэюя"  # Characters with dominant vertical stems
        round_chars = "Оо"  # Characters with dominant round shapes
        diagonal_chars = "АМNVWXYZvwxyz"  # Characters with dominant diagonal lines
        complex_chars = "ЖФЦЧШЩЮЯжфцшщюя"  # Complex characters with multiple elements
        angular_chars = "ЛДУдл"  # Characters with sharp angles
        
        if char in vertical_stem_chars:
            return "vertical_stem"
        elif char in round_chars:
            return "round"
        elif char in diagonal_chars:
            return "diagonal"
        elif char in complex_chars:
            return "complex"
        elif char in angular_chars:
            return "angular"
        else:
            return "vertical_stem"  # Default category
            
    def generate_character_base_shape(self, char, category):
        """Generate the fundamental structure of a Cyrillic character based on its category"""
        # Create an 8x12 grid for the character
        grid = [[0 for _ in range(8)] for _ in range(12)]
        
        if category == "vertical_stem":
            # Generate base shape for characters with vertical stems
            # Central vertical line
            for y in range(1, 11):
                grid[y][3] = 1
                grid[y][4] = 1
                
            # Add top serif for uppercase characters
            if char.isupper():
                # Top serif
                for x in range(1, 7):
                    grid[0][x] = 1
                # Bottom serif
                for x in range(1, 7):
                    grid[11][x] = 1
                    
        elif category == "round":
            # Generate base shape for round characters
            # Create a circular shape
            center_x, center_y = 3.5, 5.5
            radius = 3.0
            
            for y in range(12):
                for x in range(8):
                    distance = math.sqrt((x - center_x)**2 + (y - center_y)**2)
                    if radius - 0.5 <= distance <= radius + 0.5:
                        grid[y][x] = 1
                        
        elif category == "diagonal":
            # Generate base shape for diagonal characters
            # Create diagonal lines
            for i in range(12):
                if i < 8:
                    grid[i][i] = 1
                    grid[i][7-i] = 1
                else:
                    grid[i][7] = 1
                    
        elif category == "complex":
            # Generate base shape for complex characters
            # Multiple vertical stems
            for y in range(1, 11):
                grid[y][1] = 1
                grid[y][3] = 1
                grid[y][4] = 1
                grid[y][6] = 1
                
            # Connectors
            for x in range(1, 7):
                grid[5][x] = 1
                
        elif category == "angular":
            # Generate base shape for angular characters
            # Create sharp angles
            for y in range(6):
                if 0 <= 3-y < 8 and 0 <= y < 12:
                    grid[y][3-y] = 1
                if 0 <= 4+y < 8 and 0 <= y < 12:
                    grid[y][4+y] = 1
                
            for y in range(6, 12):
                if 0 <= y-6 < 8 and 0 <= y < 12:
                    grid[y][y-6] = 1
                if 0 <= 13-y < 8 and 0 <= y < 12:
                    grid[y][13-y] = 1
                
        return grid
        
    def generate_decorative_elements(self, char, category, grid):
        """Procedurally create swirls, flourishes, and gothic embellishments"""
        # Create a copy of the grid to modify
        decorated_grid = [row[:] for row in grid]
        
        # Add decorative elements based on character category
        if category == "vertical_stem":
            # Add gothic flourishes to vertical stem characters
            # Top flourish
            for i in range(3):
                if 0 <= 2-i < 8 and 0 <= i < 12:
                    decorated_grid[i][2-i] = 1
                if 0 <= 5+i < 8 and 0 <= i < 12:
                    decorated_grid[i][5+i] = 1
                    
            # Bottom flourish
            for i in range(3):
                if 0 <= 2-i < 8 and 0 <= 11-i < 12:
                    decorated_grid[11-i][2-i] = 1
                if 0 <= 5+i < 8 and 0 <= 11-i < 12:
                    decorated_grid[11-i][5+i] = 1
                    
        elif category == "round":
            # Add decorative dots around round characters
            for y in range(12):
                for x in range(8):
                    # Add small decorative dots at specific positions
                    if (x == 0 and y == 0) or (x == 7 and y == 0) or (x == 0 and y == 11) or (x == 7 and y == 11):
                        decorated_grid[y][x] = 1
                        
        elif category == "diagonal":
            # Add swirls to diagonal characters
            # Create spiral effect
            center_x, center_y = 3.5, 5.5
            for i in range(20):
                angle = i * 0.5
                radius = 1.0 + i * 0.1
                x = int(center_x + radius * math.cos(angle))
                y = int(center_y + radius * math.sin(angle))
                if 0 <= x < 8 and 0 <= y < 12:
                    decorated_grid[y][x] = 1
                    
        elif category == "complex":
            # Add gothic embellishments to complex characters
            # Add decorative crosses at intersections
            for y in [2, 5, 8]:
                for x in [2, 5]:
                    if 0 <= y < 12 and 0 <= x < 8:
                        decorated_grid[y][x] = 1
                        if 0 <= y-1 < 12:
                            decorated_grid[y-1][x] = 1
                        if 0 <= y+1 < 12:
                            decorated_grid[y+1][x] = 1
                        if 0 <= x-1 < 8:
                            decorated_grid[y][x-1] = 1
                        if 0 <= x+1 < 8:
                            decorated_grid[y][x+1] = 1
                            
        elif category == "angular":
            # Add sharp decorative points to angular characters
            # Add points at corners
            if 0 < 12 and 0 < 8:
                decorated_grid[0][0] = 1
            if 0 < 12 and 7 < 8:
                decorated_grid[0][7] = 1
            if 11 < 12 and 0 < 8:
                decorated_grid[11][0] = 1
            if 11 < 12 and 7 < 8:
                decorated_grid[11][7] = 1
            
        return decorated_grid
        
    def apply_dark_fantasy_styling(self, grid):
        """Add the appropriate angular, sharp aesthetic for dark fantasy theme"""
        # Create a copy of the grid to modify
        styled_grid = [row[:] for row in grid]
        
        # Add sharp, angular elements
        # Add spikes at top and bottom
        for x in range(8):
            if x % 2 == 0:  # Every other pixel
                if 0 <= x < 8:
                    styled_grid[0][x] = 1
                    styled_grid[11][x] = 1
                    
        # Add gothic shadows
        # Shift elements diagonally to create shadow effect
        for y in range(11):  # Stop at 11 to avoid index out of range
            for x in range(7):  # Stop at 7 to avoid index out of range
                if grid[y][x] == 1:
                    # Add shadow diagonally down-right
                    styled_grid[y+1][x+1] = 1
                    
        # Add blood drop effect randomly
        for _ in range(3):  # Add 3 random blood drops
            x = random.randint(1, 6)
            y = random.randint(2, 9)
            styled_grid[y][x] = 1
            if y+1 < 12:
                styled_grid[y+1][x] = 1
            if y+2 < 12:
                styled_grid[y+2][x] = 1
                if x-1 >= 0:
                    styled_grid[y+2][x-1] = 1
                if x+1 < 8:
                    styled_grid[y+2][x+1] = 1
                    
        return styled_grid
        
    def compose_character(self, char):
        """Combine base shapes with decorative elements to create a complete character"""
        # Get character category
        category = self.get_cyrillic_character_category(char)
        
        # Generate base shape
        base_shape = self.generate_character_base_shape(char, category)
        
        # Add decorative elements
        decorated_shape = self.generate_decorative_elements(char, category, base_shape)
        
        # Apply dark fantasy styling
        final_shape = self.apply_dark_fantasy_styling(decorated_shape)
        
        return final_shape
        
    def apply_pixel_font_to_text(self, text_node, text_string, color=(1, 1, 1, 1), scale=1.0):
        """Apply pixel art font styling to text (simplified approach)"""
        # This is a simplified implementation
        # In a real pixel font system, you'd create text geometry from the font atlas
        
        # For now, we'll just apply a pixelated style by:
        # 1. Using a smaller font size
        # 2. Applying custom coloring
        # 3. Adding pixelated effects
        
        if hasattr(text_node, 'setColor'):
            text_node.setColor(*color)
            
        # Apply pixelated rendering style (if possible)
        # This is a limitation of OnscreenText - it uses system fonts
        # For true pixel fonts, you'd need to create custom text geometry
        
        return True
        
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

    def load_fonts(self):
        """Load custom fonts"""
        print("Loading custom fonts...")
        try:
            font_path = 'dark_fantasy_game/assets/fonts/atari.ttf'
            self.fonts['atari'] = self.loader.loadFont(font_path)
            if self.fonts['atari']:
                print(f"Successfully loaded font: atari from {font_path}")
                self.fonts['atari'].setPixelsPerUnit(32)
                self.fonts['atari'].setMinfilter(Texture.FTLinear)
                self.fonts['atari'].setMagfilter(Texture.FTLinear)
            else:
                print(f"Failed to load font: atari from {font_path}. Check path and font file.")
        except Exception as e:
            print(f"Error loading font 'atari': {e}")

    def get_font(self, font_name):
        """Get a font by name"""
        return self.fonts.get(font_name, None)
        
    def apply_texture_to_node(self, node, texture_name):
        """Apply a texture to a node with sensible defaults and optional normal map"""
        if not node or texture_name not in self.textures:
            return False

        # Base texture
        base_tex = self.textures[texture_name]
        node.setTexture(base_tex, 1)

        # Choose UV tiling by material type for better detail
        uv_scale_map = {
            'stone_wall': (4.0, 4.0),
            'stone_floor': (4.0, 4.0),
            'gothic_stone': (3.0, 3.0),
            'wood': (2.0, 2.0),
            'metal': (1.0, 1.0),
            'parchment': (1.0, 1.0),
            'brick': (4.0, 4.0),
            'fabric': (3.0, 3.0),
            'leather': (2.0, 2.0),
        }
        uvs = uv_scale_map.get(texture_name, (1.5, 1.5))
        try:
            # Scale the default texture stage UVs
            node.setTexScale(TextureStage.getDefault(), uvs[0], uvs[1])
        except Exception:
            pass

        # Apply normal map when available for extra detail (stone/wood/metal)
        normal_candidates = {
            'stone_wall': 'stone_wall_normal',
            'gothic_stone': 'stone_wall_normal',
            'wood': 'wood_normal',
            'metal': 'metal_normal',
            'brick': 'brick_normal',
            'fabric': 'fabric_normal',
            'leather': 'leather_normal',
        }
        normal_key = normal_candidates.get(texture_name)
        if normal_key and normal_key in self.textures:
            try:
                ts_normal = TextureStage('ts_normal')
                ts_normal.setMode(TextureStage.MNormal)
                node.setTexture(ts_normal, self.textures[normal_key])
            except Exception:
                # Normal mapping requires shader generator support; fail softly
                pass

        return True

    def test_cyrillic_generation(self):
        """Test function to verify procedural Cyrillic character generation"""
        print("Testing procedural Cyrillic character generation...")
        
        # Test a few representative characters from each category
        test_chars = ["А", "О", "М", "Ж", "Л"]  # One from each category
        
        for char in test_chars:
            print(f"\nGenerating character: {char}")
            category = self.get_cyrillic_character_category(char)
            print(f"Category: {category}")
            
            # Generate the complete character
            pattern = self.compose_character(char)
            
            # Display the pattern
            print("Generated pattern:")
            for row in pattern:
                print("".join(["█" if cell == 1 else " " for cell in row]))
                
        print("\nTest completed. Check the patterns above to verify correct generation.")
        return True
        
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

    def create_brick_texture(self, name, base_color):
        """Create a brick texture with a repeating pattern"""
        image = PNMImage(256, 256)
        brick_width, brick_height = 64, 32
        mortar_size = 4

        for y in range(256):
            for x in range(256):
                row = y // brick_height
                brick_x = x
                if row % 2 == 1:
                    brick_x += brick_width // 2

                in_mortar_x = (brick_x % brick_width) < mortar_size
                in_mortar_y = (y % brick_height) < mortar_size

                if in_mortar_x or in_mortar_y:
                    # Mortar
                    r, g, b = 0.5, 0.5, 0.5
                else:
                    # Brick
                    noise = self.perlin_noise(x * 0.1, y * 0.1, 'brick_noise') * 0.1
                    r = base_color[0] + noise
                    g = base_color[1] + noise
                    b = base_color[2] + noise
                
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_brick_normal_map(self):
        """Create a normal map for the brick texture"""
        image = PNMImage(256, 256)
        brick_width, brick_height = 64, 32
        mortar_size = 4

        for y in range(256):
            for x in range(256):
                row = y // brick_height
                brick_x = x
                if row % 2 == 1:
                    brick_x += brick_width // 2
                
                in_mortar_x = (brick_x % brick_width) < mortar_size
                in_mortar_y = (y % brick_height) < mortar_size

                if in_mortar_x or in_mortar_y:
                    nx, ny, nz = 0.5, 0.5, 1.0 # Flat mortar
                else:
                    # Rounded brick surface
                    px = (brick_x % brick_width - brick_width / 2) / (brick_width / 2)
                    py = (y % brick_height - brick_height / 2) / (brick_height / 2)
                    nx = 0.5 - px * 0.3
                    ny = 0.5 - py * 0.3
                    nz = 0.8
                
                nx = min(1.0, max(0.0, nx))
                ny = min(1.0, max(0.0, ny))
                nz = min(1.0, max(0.0, nz))
                image.setXel(x, y, nx, ny, nz)

        texture = Texture('brick_normal')
        texture.load(image)
        return texture

    def create_fabric_texture(self, name, base_color):
        """Create a fabric texture with a woven pattern"""
        image = PNMImage(128, 128)
        for y in range(128):
            for x in range(128):
                # Woven pattern
                pattern = (math.sin(x * 0.5) + math.cos(y * 0.5)) * 0.1
                noise = self.perlin_noise(x * 0.2, y * 0.2, 'fabric_noise') * 0.05
                
                r = base_color[0] + pattern + noise
                g = base_color[1] + pattern + noise
                b = base_color[2] + pattern + noise

                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_fabric_normal_map(self):
        """Create a normal map for the fabric texture"""
        image = PNMImage(128, 128)
        for y in range(128):
            for x in range(128):
                # Woven normal pattern
                nx = 0.5 + math.cos(x * 0.5) * 0.2
                ny = 0.5 + math.sin(y * 0.5) * 0.2
                nz = 0.9

                nx = min(1.0, max(0.0, nx))
                ny = min(1.0, max(0.0, ny))
                nz = min(1.0, max(0.0, nz))
                image.setXel(x, y, nx, ny, nz)

        texture = Texture('fabric_normal')
        texture.load(image)
        return texture

    def create_leather_texture(self, name, base_color):
        """Create a leather texture with a grainy surface"""
        image = PNMImage(256, 256)
        for y in range(256):
            for x in range(256):
                noise = self.perlin_noise(x * 0.1, y * 0.1, 'leather_noise') * 0.15
                crease = self.perlin_noise(x * 0.02, y * 0.02, 'leather_crease') * 0.1
                
                r = base_color[0] + noise - crease
                g = base_color[1] + noise - crease
                b = base_color[2] + noise - crease

                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                image.setXel(x, y, r, g, b)

        texture = Texture(name)
        texture.load(image)
        return texture

    def create_leather_normal_map(self):
        """Create a normal map for the leather texture"""
        image = PNMImage(256, 256)
        for y in range(256):
            for x in range(256):
                noise1 = self.perlin_noise(x * 0.1, y * 0.1, 'leather_norm_n1')
                noise2 = self.perlin_noise(y * 0.1, x * 0.1, 'leather_norm_n2')
                
                nx = 0.5 + noise1 * 0.3
                ny = 0.5 + noise2 * 0.3
                nz = 0.8

                nx = min(1.0, max(0.0, nx))
                ny = min(1.0, max(0.0, ny))
                nz = min(1.0, max(0.0, nz))
                image.setXel(x, y, nx, ny, nz)

        texture = Texture('leather_normal')
        texture.load(image)
        return texture

    def generate_ornate_sword_texture(self):
        """Generate a detailed texture for an ornate sword"""
        image = PNMImage(512, 512)
        base_color = (0.7, 0.75, 0.8, 1.0) # Polished steel

        for y in range(512):
            for x in range(512):
                r, g, b = base_color[0], base_color[1], base_color[2]
                
                # Blade fuller (center groove)
                if 240 < x < 272:
                    r, g, b = r*0.8, g*0.8, b*0.8

                # Gold inlay (runic pattern)
                if 100 < y < 412 and (200 < x < 220 or 292 < x < 312):
                    rune_noise = self.perlin_noise(y * 0.1, x * 0.2, 'sword_rune')
                    if rune_noise > 0.3:
                        r, g, b = 0.8, 0.6, 0.2 # Gold
                
                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                image.setXel(x, y, r, g, b)
        
        texture = Texture('sword_ornate')
        texture.load(image)
        return texture

    def generate_runic_staff_texture(self):
        """Generate a detailed texture for a runic staff"""
        image = PNMImage(256, 1024)
        wood_color = (0.3, 0.15, 0.05, 1.0) # Dark wood
        rune_color = (0.5, 0.8, 1.0) # Glowing blue

        for y in range(1024):
            for x in range(256):
                # Wood grain
                grain = self.perlin_noise(x * 0.1, y * 0.01, 'staff_grain') * 0.1
                r, g, b = wood_color[0] + grain, wood_color[1] + grain, wood_color[2] + grain

                # Glowing runes
                if 100 < x < 156:
                    rune_pattern = self.perlin_noise(y * 0.05, x * 0.1, 'staff_rune')
                    if rune_pattern > 0.4:
                        glow = (rune_pattern - 0.4) * 2.0
                        r = r * (1-glow) + rune_color[0] * glow
                        g = g * (1-glow) + rune_color[1] * glow
                        b = b * (1-glow) + rune_color[2] * glow

                r = min(1.0, max(0.0, r))
                g = min(1.0, max(0.0, g))
                b = min(1.0, max(0.0, b))
                image.setXel(x, y, r, g, b)

        texture = Texture('staff_runic')
        texture.load(image)
        return texture