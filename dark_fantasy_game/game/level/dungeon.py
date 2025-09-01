"""
Dungeon Manager System
Handles loading and management of gothic dungeon levels, environmental objects, and level geometry.
"""

from panda3d.core import (
    Vec3, Point3, CollisionNode, CollisionBox, CollisionPlane,
    Plane, BitMask32, CardMaker, PNMImage, Texture, CollisionHandler, TextureStage
)
from direct.showbase import DirectObject
import random
import math

class DungeonManager(DirectObject.DirectObject):
    """
    Manages dungeon levels, loading geometry, collision detection, and environmental objects.
    Creates procedural gothic dungeon layouts for the dark fantasy game.
    """
    
    def __init__(self, render_node, loader, asset_manager=None, collision_traverser=None):
        DirectObject.DirectObject.__init__(self)

        self.render = render_node
        self.loader = loader
        self.asset_manager = asset_manager
        self.collision_traverser = collision_traverser

        # Static collision nodes will be found automatically by the traverser
        # when it traverses the scene graph

        # Current level data
        self.current_dungeon = None
        self.level_geometry = []
        self.collision_nodes = []
        self.environmental_objects = []
        
        # Dungeon generation settings
        self.room_size = 20.0
        self.corridor_width = 4.0
        self.wall_height = 4.0
        self.floor_thickness = 0.2
        
        # Gothic architectural elements
        self.wall_segments = []
        self.floor_segments = []
        self.ceiling_segments = []
        self.doorways = []
        
    def load_dungeon(self, dungeon_name):
        """Load a specific dungeon level"""
        print(f"Loading dark dungeon: {dungeon_name}")
        
        # Clear previous level
        self.clear_current_level()
        
        # Generate dungeon based on name
        if dungeon_name == "starter_crypt":
            self.generate_starter_crypt()
        elif dungeon_name == "haunted_halls":
            self.generate_haunted_halls()
        else:
            # Default to a simple test room
            self.generate_test_room()
            
        self.current_dungeon = dungeon_name
        print(f"Dungeon {dungeon_name} loaded successfully")
        
    def clear_current_level(self):
        """Clear the current level geometry and objects"""
        # Remove all level geometry
        for geometry in self.level_geometry:
            if not geometry.isEmpty():
                geometry.removeNode()
        self.level_geometry.clear()
        
        # Remove collision nodes
        for col_node in self.collision_nodes:
            if not col_node.isEmpty():
                col_node.removeNode()
        self.collision_nodes.clear()
        
        # Clear architectural elements
        self.wall_segments.clear()
        self.floor_segments.clear()
        self.ceiling_segments.clear()
        self.doorways.clear()
        
    def generate_starter_crypt(self):
        """Generate the starter crypt level - a simple gothic chamber"""
        print("Generating starter crypt chamber...")
        
        # Create main chamber (20x20 units)
        chamber_size = 20
        self.create_chamber(Point3(0, 0, 0), chamber_size, chamber_size)
        
        # Add smaller side rooms
        self.create_chamber(Point3(chamber_size + 5, 0, 0), 10, 10)
        self.create_chamber(Point3(-chamber_size - 5, 0, 0), 10, 10)
        
        # Connect rooms with corridors
        self.create_corridor(Point3(chamber_size/2, 0, 0), Point3(chamber_size + 2.5, 0, 0))
        self.create_corridor(Point3(-chamber_size/2, 0, 0), Point3(-chamber_size - 2.5, 0, 0))
        
        # Add gothic details
        self.add_torch_holders()
        self.add_stone_pillars()
        # New atmospheric/decorative elements
        # self.add_sarcophagi()
        # self.add_altars()
        # self.add_chains()
        # self.add_grates()
        
    def generate_haunted_halls(self):
        """Generate a more complex haunted halls level"""
        print("Generating haunted halls...")
        
        # Create a series of connected halls
        hall_length = 30
        hall_width = 8
        
        # Main hall
        self.create_hall(Point3(0, 0, 0), hall_length, hall_width)
        
        # Branching halls
        self.create_hall(Point3(0, hall_length/2, 0), hall_width, hall_length/2, True)
        self.create_hall(Point3(0, -hall_length/2, 0), hall_width, hall_length/2, True)
        
    def generate_test_room(self):
        """Generate a simple test room for debugging"""
        print("Generating test chamber...")
        self.create_chamber(Point3(0, 0, 0), 15, 15)
        
    def create_chamber(self, center, width, length):
        """Create a gothic chamber with walls, floor, and ceiling"""
        half_width = width / 2
        half_length = length / 2
        
        # Create floor
        floor_node = self.create_floor_segment(
            center + Vec3(0, 0, self.floor_thickness/2),
            width, length, self.floor_thickness
        )
        self.floor_segments.append(floor_node)
        
        # Create walls
        # North wall
        north_wall = self.create_wall_segment(
            center + Vec3(0, half_length, self.wall_height/2),
            width, self.wall_height, 0.5
        )
        self.wall_segments.append(north_wall)
        
        # South wall
        south_wall = self.create_wall_segment(
            center + Vec3(0, -half_length, self.wall_height/2),
            width, self.wall_height, 0.5
        )
        self.wall_segments.append(south_wall)
        
        # East wall
        east_wall = self.create_wall_segment(
            center + Vec3(half_width, 0, self.wall_height/2),
            0.5, self.wall_height, length
        )
        self.wall_segments.append(east_wall)
        
        # West wall
        west_wall = self.create_wall_segment(
            center + Vec3(-half_width, 0, self.wall_height/2),
            0.5, self.wall_height, length
        )
        self.wall_segments.append(west_wall)
        
        # Create ceiling
        ceiling_node = self.create_ceiling_segment(
            center + Vec3(0, 0, self.wall_height - self.floor_thickness/2),
            width, length, self.floor_thickness
        )
        self.ceiling_segments.append(ceiling_node)
        
    def create_hall(self, center, length, width, perpendicular=False):
        """Create a long gothic hall"""
        if perpendicular:
            # Swap dimensions for perpendicular halls
            length, width = width, length
            
        self.create_chamber(center, width, length)
        
    def create_corridor(self, start_pos, end_pos):
        """Create a corridor connecting two points"""
        # Calculate corridor parameters
        direction = end_pos - start_pos
        corridor_length = direction.length()
        direction.normalize()
        
        # Create corridor center
        corridor_center = start_pos + direction * (corridor_length / 2)
        
        # Create corridor chamber
        if abs(direction.x) > abs(direction.y):
            # Horizontal corridor
            self.create_chamber(corridor_center, corridor_length, self.corridor_width)
        else:
            # Vertical corridor
            self.create_chamber(corridor_center, self.corridor_width, corridor_length)
            
    def create_floor_segment(self, position, width, length, thickness):
        """Create a floor segment with collision"""
        print(f"DEBUG: Creating floor segment at {position} with size {width}x{length}x{thickness}")

        # Create visual geometry
        cm = CardMaker("floor")
        cm.setFrame(-width/2, width/2, -length/2, length/2)
        floor_node = self.render.attachNewNode(cm.generate())
        floor_node.setPos(position)
        floor_node.setP(-90)  # Rotate to be horizontal

        # Apply stone floor texture if asset manager is available
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(floor_node, 'stone_floor')
        else:
            floor_node.setColor(0.3, 0.25, 0.2, 1)  # Dark stone color fallback

        # Create collision geometry - position it at the ACTUAL floor surface
        # The floor visual is at position.z, so collision should be there too
        collision_solid = CollisionBox(
            Point3(0, 0, 0),  # Center the collision box at the floor surface
            width/2,
            length/2,
            thickness/2
        )
        collision_node = CollisionNode('floor')
        collision_node.addSolid(collision_solid)
        collision_node.setIntoCollideMask(BitMask32.bit(1))  # Ground collision mask

        # Create collision node at render level with same position as floor
        collision_np = self.render.attachNewNode(collision_node)
        collision_np.setPos(position)  # Same position as floor visual
        self.collision_nodes.append(collision_np)

        print(f"DEBUG: Floor collision created at world position: {position}")
        print(f"DEBUG: Floor collision surface should be at Z: {position.z}")
        print(f"DEBUG: Floor collision node created with into_mask={collision_node.getIntoCollideMask()}")

        self.level_geometry.append(floor_node)
        return floor_node
        
    def create_wall_segment(self, position, width, height, depth):
        """Create a wall segment with collision"""
        print(f"DEBUG: Creating wall segment at {position} with size {width}x{height}x{depth}")

        # Create visual geometry
        cm = CardMaker("wall")
        cm.setFrame(-width/2, width/2, -height/2, height/2)
        wall_node = self.render.attachNewNode(cm.generate())
        wall_node.setPos(position)

        # Apply stone wall texture if asset manager is available
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(wall_node, 'stone_wall')
        else:
            wall_node.setColor(0.4, 0.35, 0.3, 1)  # Stone wall color fallback

        # Create collision geometry
        collision_solid = CollisionBox(Point3(0, 0, 0), width/2, depth/2, height/2)
        collision_node = CollisionNode('wall')
        collision_node.addSolid(collision_solid)
        collision_node.setIntoCollideMask(BitMask32.bit(0))  # Wall collision mask

        collision_np = wall_node.attachNewNode(collision_node)
        self.collision_nodes.append(collision_np)

        # Collision nodes are automatically found by traverser when traversing scene
        print(f"DEBUG: Wall collision node created and attached to scene")

        print(f"DEBUG: Wall collision node created with into_mask={collision_node.getIntoCollideMask()}")
        print(f"DEBUG: Wall collision node attached to render, total collision nodes: {len(self.collision_nodes)}")

        self.level_geometry.append(wall_node)
        return wall_node
        
    def create_ceiling_segment(self, position, width, length, thickness):
        """Create a ceiling segment"""
        # Create visual geometry
        cm = CardMaker("ceiling")
        cm.setFrame(-width/2, width/2, -length/2, length/2)
        ceiling_node = self.render.attachNewNode(cm.generate())
        ceiling_node.setPos(position)
        ceiling_node.setP(90)  # Rotate to be horizontal (upside down)

        # Apply stone wall texture if asset manager is available
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(ceiling_node, 'stone_wall')
        else:
            ceiling_node.setColor(0.2, 0.15, 0.1, 1)  # Dark ceiling color fallback
        
        self.level_geometry.append(ceiling_node)
        return ceiling_node
        
    def add_torch_holders(self):
        """Add torch holders to walls for gothic atmosphere"""
        # This would create torch holder models and place them on walls
        # For now, we'll create simple placeholder geometries
        print("Adding gothic torch holders...")
        
        # Create simple torch representations
        for i in range(4):
            angle = i * 90
            x = 8 * math.cos(math.radians(angle))
            y = 8 * math.sin(math.radians(angle))
            
            torch_holder = self.create_torch_holder(Point3(x, y, 2))
            self.environmental_objects.append(torch_holder)
            
    def add_stone_pillars(self):
        """Add stone pillars to chambers"""
        print("Adding gothic stone pillars...")
        
        # Create pillars in corners
        pillar_positions = [
            Point3(8, 8, 0),
            Point3(-8, 8, 0),
            Point3(8, -8, 0),
            Point3(-8, -8, 0)
        ]
        
        for pos in pillar_positions:
            pillar = self.create_stone_pillar(pos)
            self.environmental_objects.append(pillar)
            
    def create_torch_holder(self, position):
        """Create a simple torch holder"""
        # Create a simple cylinder for torch holder
        cm = CardMaker("torch_holder")
        cm.setFrame(-0.2, 0.2, -0.5, 0.5)
        torch_node = self.render.attachNewNode(cm.generate())
        torch_node.setPos(position)

        # Apply metal texture if asset manager is available
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(torch_node, 'metal')
        else:
            torch_node.setColor(0.6, 0.3, 0.1, 1)  # Bronze/brass color fallback
        
        self.level_geometry.append(torch_node)
        return torch_node
        
    def create_stone_pillar(self, position):
        """Create a gothic stone pillar"""
        # Create a simple box pillar
        cm = CardMaker("pillar")
        cm.setFrame(-0.5, 0.5, -self.wall_height/2, self.wall_height/2)
        pillar_node = self.render.attachNewNode(cm.generate())
        pillar_node.setPos(position + Vec3(0, 0, self.wall_height/2))

        # Apply stone wall texture if asset manager is available
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(pillar_node, 'stone_wall')
        else:
            pillar_node.setColor(0.35, 0.3, 0.25, 1)  # Dark stone color fallback
        
        # Add collision
        collision_solid = CollisionBox(Point3(0, 0, 0), 0.5, 0.5, self.wall_height/2)
        collision_node = CollisionNode('pillar')
        collision_node.addSolid(collision_solid)
        collision_node.setIntoCollideMask(BitMask32.bit(0))
        
        collision_np = pillar_node.attachNewNode(collision_node)
        self.collision_nodes.append(collision_np)

        # Collision nodes are automatically found by traverser when traversing scene
        print(f"DEBUG: Pillar collision node created and attached to scene")

        self.level_geometry.append(pillar_node)
        return pillar_node
        
    def add_sarcophagi(self):
        """Add sarcophagi to the crypt side rooms"""
        print("Adding ancient sarcophagi...")
        positions = [
            Point3(25, 0, self.floor_thickness),   # right room center
            Point3(-25, 0, self.floor_thickness)   # left room center
        ]
        for pos in positions:
            sarc = self.create_sarcophagus(pos)
            self.environmental_objects.append(sarc)

    def create_sarcophagus(self, position):
        """Create a simple sarcophagus using a box with stone texture"""
        cm = CardMaker("sarcophagus")
        cm.setFrame(-1.2, 1.2, -0.5, 0.5)  # top view dimensions
        top = self.render.attachNewNode(cm.generate())
        top.setPos(position + Vec3(0, 0, 0.6))
        top.setP(-90)
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(top, 'stone_wall')
        else:
            top.setColor(0.35, 0.32, 0.3, 1)

        # Lid highlight
        lid_cm = CardMaker("sarcophagus_lid")
        lid_cm.setFrame(-1.0, 1.0, -0.3, 0.3)
        lid = top.attachNewNode(lid_cm.generate())
        lid.setPos(0, 0.01, 0.02)
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(lid, 'gothic_stone')
        else:
            lid.setColor(0.4, 0.36, 0.32, 1)

        # Collision
        collision = CollisionBox(Point3(0, 0, 0), 1.2, 0.5, 0.6)
        col_node = CollisionNode('sarcophagus')
        col_node.addSolid(collision)
        col_node.setIntoCollideMask(BitMask32.bit(0))
        top.attachNewNode(col_node)

        self.level_geometry.append(top)
        return top

    def add_altars(self):
        """Add small altars with candles near the chamber center"""
        print("Adding ritual altars...")
        altar_positions = [
            Point3(6, 6, self.floor_thickness),
            Point3(-6, 6, self.floor_thickness),
            Point3(6, -6, self.floor_thickness),
            Point3(-6, -6, self.floor_thickness),
        ]
        for pos in altar_positions:
            altar = self.create_altar(pos)
            self.environmental_objects.append(altar)

    def create_altar(self, position):
        """Create a simple altar block with metal accents"""
        cm = CardMaker("altar_base")
        cm.setFrame(-0.8, 0.8, -0.4, 0.4)
        base = self.render.attachNewNode(cm.generate())
        base.setPos(position + Vec3(0, 0, 0.5))
        base.setP(-90)
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(base, 'gothic_stone')
        else:
            base.setColor(0.28, 0.26, 0.24, 1)

        # Metal trim
        trim_cm = CardMaker("altar_trim")
        trim_cm.setFrame(-0.85, 0.85, -0.45, -0.35)
        trim1 = base.attachNewNode(trim_cm.generate())
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(trim1, 'metal')
        else:
            trim1.setColor(0.55, 0.5, 0.45, 1)
        trim2 = base.attachNewNode(trim_cm.generate())
        trim2.setZ(0.8)
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(trim2, 'metal')
        else:
            trim2.setColor(0.55, 0.5, 0.45, 1)

        # Simple candle quads
        candle_cm = CardMaker("candle")
        candle_cm.setFrame(-0.05, 0.05, -0.1, 0.1)
        for offset in [(0.4, 0.0), (-0.4, 0.0), (0.0, 0.25)]:
            c = base.attachNewNode(candle_cm.generate())
            c.setPos(offset[0], 0.02, 0.15 + offset[1])
            c.setBillboardPointEye()
            c.setColor(1.0, 0.95, 0.8, 1.0)

        self.level_geometry.append(base)
        return base

    def add_chains(self):
        """Add hanging chains on walls for ambience"""
        print("Adding wall chains...")
        chain_positions = [
            Point3(0, 9.6, 2.5), Point3(-6, 9.6, 2.2), Point3(6, 9.6, 2.2),  # north wall
            Point3(0, -9.6, 2.5), Point3(-6, -9.6, 2.2), Point3(6, -9.6, 2.2),  # south wall
        ]
        for pos in chain_positions:
            ch = self.create_chain(pos)
            self.environmental_objects.append(ch)

    def create_chain(self, position):
        """Create a simple chain as a vertical strip"""
        cm = CardMaker("chain")
        cm.setFrame(-0.05, 0.05, -0.8, 0.8)
        chain = self.render.attachNewNode(cm.generate())
        chain.setPos(position)
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(chain, 'metal')
        else:
            chain.setColor(0.6, 0.6, 0.7, 1)
        self.level_geometry.append(chain)
        return chain

    def add_grates(self):
        """Add floor grates in corridors for variety"""
        print("Adding floor grates...")
        grate_positions = [
            Point3(16.25, 0, self.floor_thickness + 0.001),
            Point3(-16.25, 0, self.floor_thickness + 0.001),
        ]
        for pos in grate_positions:
            g = self.create_floor_grate(pos)
            self.environmental_objects.append(g)

    def create_floor_grate(self, position):
        """Create a simple floor grate quad"""
        cm = CardMaker("floor_grate")
        cm.setFrame(-1.0, 1.0, -1.0, 1.0)
        grate = self.render.attachNewNode(cm.generate())
        grate.setPos(position)
        grate.setP(-90)
        # Use metal texture; simulate grid by scaling UVs
        if self.asset_manager:
            self.asset_manager.apply_texture_to_node(grate, 'metal')
            try:
                grate.setTexScale(TextureStage.getDefault(), 8.0, 8.0)
            except Exception:
                pass
        else:
            grate.setColor(0.45, 0.45, 0.5, 1)

        self.level_geometry.append(grate)
        return grate

    def get_spawn_position(self):
        """Get a safe spawn position for the player"""
        # Return center of the main chamber with proper height for player collision sphere
        # Player collision sphere is at height 1.0 with radius 0.15, so we need at least 1.15 height
        spawn_height = self.floor_thickness + 1.2  # Floor + player height + safety margin
        return Point3(0, 0, spawn_height)
        
    def get_dungeon_bounds(self):
        """Get the bounds of the current dungeon"""
        # Simple bounds for the starter crypt
        return {
            'min_x': -30,
            'max_x': 30,
            'min_y': -30,
            'max_y': 30,
            'min_z': -1,
            'max_z': 10
        }
        
    def cleanup(self):
        """Cleanup dungeon manager"""
        self.clear_current_level()
        self.ignoreAll()