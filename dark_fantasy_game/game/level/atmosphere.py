"""
Atmosphere System
Handles gothic atmospheric effects like lighting, fog, particle effects, and ambient environment.
"""

from panda3d.core import (
    Vec3, Vec4, AmbientLight, DirectionalLight, PointLight, Spotlight,
    Fog, CardMaker, Texture, PNMImage
)
from direct.showbase import DirectObject
from direct.task import Task
import random
import math

class AtmosphereSystem(DirectObject.DirectObject):
    """
    Manages atmospheric effects for the dark fantasy game.
    Creates immersive gothic environments with dynamic lighting and particle effects.
    """
    
    def __init__(self, render_node):
        DirectObject.DirectObject.__init__(self)
        
        self.render = render_node
        
        # Lighting system
        self.ambient_light = None
        self.directional_light = None
        self.point_lights = []
        self.torches = []
        
        # Atmospheric effects
        self.fog = None
        self.particle_effects = []
        
        # Animation state
        self.time = 0.0
        self.torch_flicker_time = 0.0
        
        # Settings
        self.fog_density = 0.01
        self.torch_flicker_intensity = 0.3
        self.ambient_pulse_rate = 0.5
        
        # Initialize atmospheric effects
        self.setup_base_atmosphere()
        
    def setup_base_atmosphere(self):
        """Setup the base atmospheric effects"""
        print("Setting up dark gothic atmosphere...")
        
        # Setup advanced fog
        self.setup_gothic_fog()
        
        # Setup dynamic lighting
        self.setup_dynamic_lighting()
        
    def setup_gothic_fog(self):
        """Setup atmospheric fog for gothic feel"""
        self.fog = Fog('gothic_fog')
        self.fog.setColor(Vec4(0.02, 0.02, 0.05, 1))  # Dark blue fog
        self.fog.setExpDensity(self.fog_density)
        self.render.setFog(self.fog)
        
    def setup_dynamic_lighting(self):
        """Setup dynamic lighting system"""
        # Enhanced ambient light with subtle color variation
        self.ambient_light = AmbientLight('ambient')
        self.ambient_light.setColor(Vec4(0.08, 0.05, 0.12, 1))  # Very dark purple
        self.ambient_light_np = self.render.attachNewNode(self.ambient_light)
        self.render.setLight(self.ambient_light_np)
        
        # Moonlight (directional light)
        self.directional_light = DirectionalLight('moonlight')
        self.directional_light.setColor(Vec4(0.2, 0.25, 0.3, 1))  # Cool moonlight
        self.directional_light.setDirection(Vec3(-0.5, -0.5, -1))
        self.directional_light_np = self.render.attachNewNode(self.directional_light)
        self.render.setLight(self.directional_light_np)
        
    def add_torch_light(self, position, flicker=True):
        """Add a flickering torch light at the specified position"""
        torch_light = PointLight(f'torch_{len(self.torches)}')
        torch_light.setColor(Vec4(1.0, 0.6, 0.2, 1))  # Warm orange torch light
        torch_light.setAttenuation(Vec3(1, 0.1, 0.05))  # Realistic attenuation
        
        torch_np = self.render.attachNewNode(torch_light)
        torch_np.setPos(position)
        self.render.setLight(torch_np)
        
        torch_data = {
            'light': torch_light,
            'node': torch_np,
            'base_intensity': 1.0,
            'flicker': flicker,
            'flicker_phase': random.uniform(0, 2 * math.pi),
            'position': position
        }
        
        self.torches.append(torch_data)
        self.point_lights.append(torch_np)
        
        return torch_data
        
    def add_mystical_light(self, position, color=Vec4(0.3, 0.1, 0.8, 1)):
        """Add a mystical magical light (for spell effects, etc.)"""
        mystical_light = PointLight(f'mystical_{len(self.point_lights)}')
        mystical_light.setColor(color)
        mystical_light.setAttenuation(Vec3(1, 0.2, 0.1))
        
        mystical_np = self.render.attachNewNode(mystical_light)
        mystical_np.setPos(position)
        self.render.setLight(mystical_np)
        
        self.point_lights.append(mystical_np)
        return mystical_np
        
    def create_particle_effect(self, effect_type, position):
        """Create particle effects for atmosphere"""
        if effect_type == "dust_motes":
            return self.create_dust_motes(position)
        elif effect_type == "torch_smoke":
            return self.create_torch_smoke(position)
        elif effect_type == "mystical_sparkles":
            return self.create_mystical_sparkles(position)
        elif effect_type == "fog_wisps":
            return self.create_fog_wisps(position)
            
    def create_dust_motes(self, position):
        """Create floating dust motes in the air"""
        # Simple particle system for dust motes
        # This would typically use Panda3D's particle system
        print(f"Creating dust motes at {position}")
        
        # For now, create simple visual representation
        dust_particles = []
        for i in range(20):
            mote_pos = position + Vec3(
                random.uniform(-5, 5),
                random.uniform(-5, 5),
                random.uniform(0, 3)
            )
            
            # Create tiny dust mote geometry
            cm = CardMaker("dust_mote")
            cm.setFrame(-0.01, 0.01, -0.01, 0.01)
            mote_node = self.render.attachNewNode(cm.generate())
            mote_node.setPos(mote_pos)
            mote_node.setColor(0.6, 0.6, 0.5, 0.3)  # Translucent dust color
            mote_node.setBillboardPointEye()  # Always face camera
            
            dust_particles.append(mote_node)
            
        return dust_particles
        
    def create_torch_smoke(self, position):
        """Create smoke effect for torches"""
        print(f"Creating torch smoke at {position}")
        # This would create a smoke particle effect
        # For now, return placeholder
        return None
        
    def create_mystical_sparkles(self, position):
        """Create magical sparkle effects"""
        print(f"Creating mystical sparkles at {position}")
        # This would create magical particle effects
        return None
        
    def create_fog_wisps(self, position):
        """Create moving fog wisps"""
        print(f"Creating fog wisps at {position}")
        # This would create moving fog effects
        return None
        
    def start_effects(self):
        """Start atmospheric effect animations"""
        print("Starting atmospheric effects...")
        
        # Start the atmospheric update task
        base.taskMgr.add(self.update_atmosphere_task, "atmosphere_update")
        
        # Add some torch lights to the scene
        self.add_torch_light(Vec3(8, 8, 2))
        self.add_torch_light(Vec3(-8, 8, 2))
        self.add_torch_light(Vec3(8, -8, 2))
        self.add_torch_light(Vec3(-8, -8, 2))
        
        # Add dust motes
        self.create_dust_motes(Vec3(0, 0, 2))
        
    def stop_effects(self):
        """Stop atmospheric effects"""
        print("Stopping atmospheric effects...")
        base.taskMgr.remove("atmosphere_update")
        
    def update_atmosphere_task(self, task):
        """Update atmospheric effects every frame"""
        dt = globalClock.getDt()
        self.update(dt)
        return task.cont
        
    def update(self, dt):
        """Update atmospheric effects"""
        self.time += dt
        self.torch_flicker_time += dt
        
        # Update torch flickering
        self.update_torch_flicker(dt)
        
        # Update ambient light pulsing
        self.update_ambient_pulse(dt)
        
        # Update fog density variation
        self.update_fog_variation(dt)
        
    def update_torch_flicker(self, dt):
        """Update torch light flickering"""
        for torch_data in self.torches:
            if torch_data['flicker']:
                # Calculate flicker intensity
                phase = torch_data['flicker_phase'] + self.torch_flicker_time * 3.0
                flicker = 1.0 + self.torch_flicker_intensity * math.sin(phase)
                flicker += self.torch_flicker_intensity * 0.5 * math.sin(phase * 2.3)
                flicker = max(0.3, min(1.5, flicker))  # Clamp values
                
                # Apply flicker to light
                base_color = Vec4(1.0, 0.6, 0.2, 1)
                flickered_color = base_color * flicker
                torch_data['light'].setColor(flickered_color)
                
    def update_ambient_pulse(self, dt):
        """Update subtle ambient light pulsing"""
        if self.ambient_light:
            pulse = 1.0 + 0.1 * math.sin(self.time * self.ambient_pulse_rate)
            base_color = Vec4(0.08, 0.05, 0.12, 1)
            pulsed_color = base_color * pulse
            self.ambient_light.setColor(pulsed_color)
            
    def update_fog_variation(self, dt):
        """Update fog density variation"""
        if self.fog:
            variation = 1.0 + 0.2 * math.sin(self.time * 0.3)
            new_density = self.fog_density * variation
            self.fog.setExpDensity(new_density)
            
    def set_weather_effect(self, weather_type):
        """Set weather-based atmospheric effects"""
        if weather_type == "storm":
            self.set_storm_atmosphere()
        elif weather_type == "mist":
            self.set_misty_atmosphere()
        elif weather_type == "clear":
            self.set_clear_atmosphere()
            
    def set_storm_atmosphere(self):
        """Set stormy, ominous atmosphere"""
        if self.fog:
            self.fog.setColor(Vec4(0.01, 0.01, 0.03, 1))  # Darker fog
            self.fog.setExpDensity(0.03)  # Thicker fog
            
        if self.directional_light:
            self.directional_light.setColor(Vec4(0.1, 0.15, 0.2, 1))  # Dimmer light
            
    def set_misty_atmosphere(self):
        """Set misty, ethereal atmosphere"""
        if self.fog:
            self.fog.setColor(Vec4(0.05, 0.05, 0.08, 1))  # Lighter fog
            self.fog.setExpDensity(0.02)  # Medium fog
            
    def set_clear_atmosphere(self):
        """Set clearer atmosphere (relatively speaking)"""
        if self.fog:
            self.fog.setColor(Vec4(0.02, 0.02, 0.05, 1))  # Normal fog
            self.fog.setExpDensity(0.01)  # Light fog
            
    def add_lightning_flash(self, duration=0.5):
        """Add a brief lightning flash effect"""
        print("Lightning flash!")
        # This would create a brief bright light
        # For now, just print message
        
    def cleanup(self):
        """Cleanup atmosphere system"""
        self.stop_effects()
        
        # Remove all lights
        for light_np in self.point_lights:
            if not light_np.isEmpty():
                light_np.removeNode()
                
        if self.ambient_light_np and not self.ambient_light_np.isEmpty():
            self.ambient_light_np.removeNode()
            
        if self.directional_light_np and not self.directional_light_np.isEmpty():
            self.directional_light_np.removeNode()
            
        # Clear fog
        if self.fog:
            self.render.clearFog()
            
        self.ignoreAll()