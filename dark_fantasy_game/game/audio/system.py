"""
Audio System
Handles 3D spatial audio for magic, combat, ambient, and creature sounds in the dark fantasy game.
"""

from panda3d.core import Vec3, Point3
from direct.showbase import DirectObject
from direct.task import Task
import random
import math
import struct
import io
import tempfile
import os

class AudioSystem(DirectObject.DirectObject):
    """
    3D spatial audio system for the dark fantasy game.
    Manages ambient sounds, combat audio, magic effects, and creature noises.
    """
    
    def __init__(self, render_node, loader=None):
        DirectObject.DirectObject.__init__(self)

        self.render = render_node
        self.loader = loader
        
        # Audio categories
        self.ambient_sounds = {}
        self.combat_sounds = {}
        self.magic_sounds = {}
        self.creature_sounds = {}
        self.interactive_sounds = {}
        
        # Active audio instances
        self.active_sounds = []
        self.ambient_loops = []
        
        # Audio instance management
        self.audio_instances = {
            'combat': [],
            'magic': [],
            'ambient': [],
            'creature': [],
            'interactive': []
        }
        
        # Instance limits per category
        self.instance_limits = {
            'combat': 3,
            'magic': 2,
            'ambient': 1,
            'creature': 4,
            'interactive': 5
        }
        
        # Volume per category
        self.category_volumes = {
            'combat': 0.6,
            'magic': 0.5,
            'ambient': 0.3,
            'creature': 0.7,
            'interactive': 0.4
        }
        
        # Audio settings
        self.master_volume = 0.7
        self.ambient_volume = 0.3  # Reduced from 0.4
        self.combat_volume = 0.6   # Reduced from 0.8
        self.magic_volume = 0.5    # Reduced from 0.6
        self.creature_volume = 0.7
        self.interactive_volume = 0.4  # Reduced from 0.5
        
        # 3D audio settings
        self.max_audio_distance = 50.0
        self.reference_distance = 5.0
        
        # Initialize audio system
        self.setup_audio_system()
        self.load_placeholder_sounds()
        
    def setup_audio_system(self):
        """Setup the audio system and 3D audio capabilities"""
        print("Setting up 3D spatial audio system...")
        
        # Enable 3D audio
        if hasattr(base, 'audio3d'):
            self.audio3d = base.audio3d
        else:
            try:
                from direct.showbase.Audio3DManager import Audio3DManager
                self.audio3d = Audio3DManager(base.sfxManagerList[0], base.camera)
                print("3D Audio manager initialized")
            except Exception as e:
                print(f"3D Audio not available: {e}")
                self.audio3d = None
                
        # Set audio properties
        if self.audio3d:
            self.audio3d.setDistanceFactor(1.0)
            self.audio3d.setDopplerFactor(0.5)
            
    def load_placeholder_sounds(self):
        """Load placeholder sound effects (using generated/simple sounds)"""
        print("Loading placeholder audio assets...")
        
        # For now, we'll create placeholder sound references
        # In a real implementation, these would load actual audio files
        
        # Ambient sounds
        self.ambient_sounds = {
            'dungeon_ambient': 'assets/sounds/ambient/dungeon_ambience.wav',
            'wind_howl': 'assets/sounds/ambient/wind_howl.wav',
            'dripping_water': 'assets/sounds/ambient/water_drip.wav',
            'distant_thunder': 'assets/sounds/ambient/thunder.wav',
            'torch_crackle': 'assets/sounds/ambient/torch_fire.wav'
        }
        
        # Combat sounds
        self.combat_sounds = {
            'sword_swing': 'assets/sounds/combat/sword_swing.wav',
            'sword_hit': 'assets/sounds/combat/sword_hit.wav',
            'crossbow_shot': 'assets/sounds/combat/crossbow_fire.wav',
            'crossbow_reload': 'assets/sounds/combat/crossbow_reload.wav',
            'staff_strike': 'assets/sounds/combat/staff_hit.wav',
            'weapon_break': 'assets/sounds/combat/weapon_break.wav'
        }
        
        # Magic sounds
        self.magic_sounds = {
            'fireball_cast': 'assets/sounds/magic/fireball_cast.wav',
            'fireball_impact': 'assets/sounds/magic/fireball_hit.wav',
            'lightning_cast': 'assets/sounds/magic/lightning_cast.wav',
            'lightning_strike': 'assets/sounds/magic/lightning_hit.wav',
            'heal_cast': 'assets/sounds/magic/heal_spell.wav',
            'shield_cast': 'assets/sounds/magic/shield_activate.wav',
            'mana_restore': 'assets/sounds/magic/mana_restore.wav',
            'spell_fail': 'assets/sounds/magic/spell_fail.wav'
        }
        
        # Creature sounds
        self.creature_sounds = {
            'skeleton_rattle': 'assets/sounds/creatures/skeleton_bones.wav',
            'skeleton_attack': 'assets/sounds/creatures/skeleton_attack.wav',
            'ghoul_growl': 'assets/sounds/creatures/ghoul_growl.wav',
            'ghoul_attack': 'assets/sounds/creatures/ghoul_bite.wav',
            'wraith_whisper': 'assets/sounds/creatures/wraith_whisper.wav',
            'wraith_teleport': 'assets/sounds/creatures/wraith_teleport.wav',
            'knight_armor': 'assets/sounds/creatures/armor_clank.wav',
            'sorcerer_chant': 'assets/sounds/creatures/dark_chant.wav',
            'creature_death': 'assets/sounds/creatures/creature_death.wav'
        }
        
        # Interactive sounds
        self.interactive_sounds = {
            'door_creak': 'assets/sounds/interactive/door_open.wav',
            'chest_open': 'assets/sounds/interactive/chest_open.wav',
            'footstep_stone': 'assets/sounds/interactive/footstep_stone.wav',
            'torch_ignite': 'assets/sounds/interactive/torch_light.wav',
            'item_pickup': 'assets/sounds/interactive/item_pickup.wav'
        }
        
        print(f"Loaded {len(self.ambient_sounds) + len(self.combat_sounds) + len(self.magic_sounds) + len(self.creature_sounds) + len(self.interactive_sounds)} placeholder sound references")

        # Generate procedural sounds
        self.generate_procedural_sounds()

    def generate_procedural_sounds(self):
        """Generate procedural sounds for the game"""
        print("Generating procedural sounds...")

        # Generate ambient sounds
        self.generate_ambient_sounds()

        # Generate combat sounds
        self.generate_combat_sounds()

        # Generate magic sounds
        self.generate_magic_sounds()

        # Generate creature sounds
        self.generate_creature_sounds()

        # Generate interactive sounds
        self.generate_interactive_sounds()

        print("Procedural sound generation complete")

    def generate_ambient_sounds(self):
        """Generate ambient background sounds"""
        # Dungeon ambience - low frequency rumble with echoes
        samples = self.generate_noise(44100 * 2, 0.1, 100, 800)  # 2 seconds
        self.create_procedural_sound('dungeon_ambient', samples)

        # Wind howl - sweeping noise
        samples = self.generate_sweep(44100 * 3, 200, 600, 0.05)  # 3 seconds
        self.create_procedural_sound('wind_howl', samples)

        # Water drip - periodic impulse
        samples = self.generate_dripping_water(44100 * 4)  # 4 seconds
        self.create_procedural_sound('dripping_water', samples)

        # Torch crackle - random pops
        samples = self.generate_crackle(44100 * 2, 10)  # 2 seconds
        self.create_procedural_sound('torch_crackle', samples)

    def generate_combat_sounds(self):
        """Generate combat-related sounds"""
        # Sword swing - whoosh sound
        samples = self.generate_sweep(int(44100 * 0.5), 300, 100, 0.3)  # 0.5 seconds
        self.create_procedural_sound('sword_swing', samples)

        # Sword hit - impact with metal
        samples = self.generate_impulse(int(44100 * 0.2), 0.8, 2000)  # 0.2 seconds
        self.create_procedural_sound('sword_hit', samples)

        # Crossbow shot - twang and release
        samples = self.generate_crossbow_shot(int(44100 * 0.8))  # 0.8 seconds
        self.create_procedural_sound('crossbow_shot', samples)

        # Staff strike - solid thud
        samples = self.generate_impulse(int(44100 * 0.3), 0.6, 1500)  # 0.3 seconds
        self.create_procedural_sound('staff_strike', samples)

    def generate_magic_sounds(self):
        """Generate magic spell sounds"""
        # Fireball cast - rising tone with crackle
        samples = self.generate_fireball_cast(int(44100 * 1.5))  # 1.5 seconds
        self.create_procedural_sound('fireball_cast', samples)

        # Fireball impact - explosion
        samples = self.generate_explosion(int(44100 * 0.8), 0.7)  # 0.8 seconds
        self.create_procedural_sound('fireball_impact', samples)

        # Lightning cast - high pitched whine
        samples = self.generate_tone_sweep(int(44100 * 1.2), 800, 2000, 0.2)  # 1.2 seconds
        self.create_procedural_sound('lightning_cast', samples)

        # Heal spell - soft chime
        samples = self.generate_chime(int(44100 * 0.6), 800, 0.3)  # 0.6 seconds
        self.create_procedural_sound('heal_cast', samples)

    def generate_creature_sounds(self):
        """Generate creature sounds"""
        # Skeleton rattle - bone clatter
        samples = self.generate_rattle(int(44100 * 0.8), 15)  # 0.8 seconds
        self.create_procedural_sound('skeleton_rattle', samples)

        # Ghoul growl - low growl
        samples = self.generate_growl(int(44100 * 1.2), 150)  # 1.2 seconds
        self.create_procedural_sound('ghoul_growl', samples)

        # Wraith whisper - ethereal whisper
        samples = self.generate_whisper(int(44100 * 1.5))  # 1.5 seconds
        self.create_procedural_sound('wraith_whisper', samples)

    def generate_interactive_sounds(self):
        """Generate interactive sounds"""
        # Door creak - wooden creak
        samples = self.generate_creak(int(44100 * 1.0))  # 1 second
        self.create_procedural_sound('door_creak', samples)

        # Chest open - wooden thunk
        samples = self.generate_chest_open(int(44100 * 0.5))  # 0.5 seconds
        self.create_procedural_sound('chest_open', samples)

        # Footstep - soft thud
        samples = self.generate_footstep(int(44100 * 0.3))  # 0.3 seconds
        self.create_procedural_sound('footstep_stone', samples)

    # Sound generation primitives
    def generate_tone(self, duration_samples, frequency, amplitude=0.5):
        """Generate a sine wave tone"""
        samples = []
        for i in range(duration_samples):
            sample = amplitude * math.sin(2 * math.pi * frequency * i / 44100)
            samples.append(sample)
        return samples

    def generate_noise(self, duration_samples, amplitude=0.5, low_freq=100, high_freq=8000):
        """Generate filtered noise"""
        samples = []
        for i in range(duration_samples):
            # Simple band-pass filter simulation
            noise = random.uniform(-1, 1)
            # Apply rough frequency filtering
            freq_factor = abs(math.sin(2 * math.pi * 1000 * i / 44100))
            sample = amplitude * noise * freq_factor
            samples.append(sample)
        return samples

    def generate_impulse(self, duration_samples, amplitude=1.0, frequency=1000):
        """Generate an impulse with decay"""
        samples = []
        for i in range(duration_samples):
            # Exponential decay
            decay = math.exp(-i / (44100 * 0.1))  # 100ms decay
            sample = amplitude * math.sin(2 * math.pi * frequency * i / 44100) * decay
            samples.append(sample)
        return samples

    def generate_sweep(self, duration_samples, start_freq, end_freq, amplitude=0.5):
        """Generate a frequency sweep"""
        samples = []
        for i in range(duration_samples):
            # Linear frequency sweep
            t = i / duration_samples
            frequency = start_freq + (end_freq - start_freq) * t
            sample = amplitude * math.sin(2 * math.pi * frequency * i / 44100)
            samples.append(sample)
        return samples

    # Complex sound generators
    def generate_dripping_water(self, duration_samples):
        """Generate dripping water sound"""
        samples = []
        drip_times = [0.5, 1.2, 2.1, 2.8, 3.5]  # Drip timing in seconds

        for i in range(duration_samples):
            sample = 0
            t = i / 44100

            for drip_time in drip_times:
                if abs(t - drip_time) < 0.05:  # Within 50ms of drip time
                    # Drip sound - short impulse with echo
                    drip_phase = (t - drip_time) * 44100
                    if drip_phase >= 0:
                        impulse = math.exp(-drip_phase / 100) * math.sin(2 * math.pi * 2000 * drip_phase / 44100)
                        sample += 0.3 * impulse

            samples.append(sample)
        return samples

    def generate_crackle(self, duration_samples, num_crackles):
        """Generate torch crackle sound"""
        samples = []
        crackle_times = [random.uniform(0, duration_samples/44100) for _ in range(num_crackles)]

        for i in range(duration_samples):
            sample = 0
            t = i / 44100

            for crackle_time in crackle_times:
                if abs(t - crackle_time) < 0.02:  # Within 20ms
                    phase = (t - crackle_time) * 44100
                    if phase >= 0:
                        pop = random.uniform(0.1, 0.3) * math.exp(-phase / 50) * random.choice([-1, 1])
                        sample += pop

            samples.append(sample)
        return samples

    def generate_crossbow_shot(self, duration_samples):
        """Generate crossbow shot sound"""
        samples = []
        for i in range(duration_samples):
            sample = 0
            t = i / 44100

            # String twang
            if t < 0.1:
                twang = 0.4 * math.sin(2 * math.pi * 800 * i / 44100) * math.exp(-t / 0.05)
                sample += twang

            # Release snap
            if 0.1 <= t < 0.2:
                snap = 0.6 * random.uniform(-1, 1) * math.exp(-(t - 0.1) / 0.05)
                sample += snap

            samples.append(sample)
        return samples

    def generate_fireball_cast(self, duration_samples):
        """Generate fireball casting sound"""
        samples = []
        for i in range(duration_samples):
            sample = 0
            t = i / 44100

            # Rising tone
            frequency = 200 + 400 * (t / 1.5)
            tone = 0.3 * math.sin(2 * math.pi * frequency * i / 44100)

            # Add crackle
            crackle = 0.1 * random.uniform(-1, 1) * math.exp(-t / 0.5)

            sample = tone + crackle
            samples.append(sample)
        return samples

    def generate_explosion(self, duration_samples, amplitude):
        """Generate explosion sound"""
        samples = []
        for i in range(duration_samples):
            sample = 0
            t = i / 44100

            # Low frequency boom
            boom = amplitude * math.sin(2 * math.pi * 100 * i / 44100) * math.exp(-t / 0.3)

            # High frequency crackle
            crackle = 0.3 * amplitude * random.uniform(-1, 1) * math.exp(-t / 0.1)

            sample = boom + crackle
            samples.append(sample)
        return samples

    def generate_tone_sweep(self, duration_samples, start_freq, end_freq, amplitude):
        """Generate tone sweep for lightning"""
        samples = []
        for i in range(duration_samples):
            t = i / duration_samples
            frequency = start_freq + (end_freq - start_freq) * t
            sample = amplitude * math.sin(2 * math.pi * frequency * i / 44100) * math.exp(-t / 0.5)
            samples.append(sample)
        return samples

    def generate_chime(self, duration_samples, frequency, amplitude):
        """Generate healing chime"""
        samples = []
        for i in range(duration_samples):
            t = i / 44100
            # Multiple harmonics
            sample = 0
            for harmonic in [1, 2, 3]:
                harm_freq = frequency * harmonic
                harm_amp = amplitude / harmonic
                sample += harm_amp * math.sin(2 * math.pi * harm_freq * i / 44100) * math.exp(-t / 0.3)
            samples.append(sample)
        return samples

    def generate_rattle(self, duration_samples, num_rattles):
        """Generate skeleton rattle"""
        samples = []
        for i in range(duration_samples):
            sample = 0
            t = i / 44100

            # Random bone clacks
            if random.random() < 0.1:  # 10% chance per sample
                clack = 0.2 * random.choice([-1, 1]) * math.exp(-t % 0.1 / 0.05)
                sample += clack

            samples.append(sample)
        return samples

    def generate_growl(self, duration_samples, base_freq):
        """Generate ghoul growl"""
        samples = []
        for i in range(duration_samples):
            t = i / 44100
            # Modulated low frequency
            modulation = 0.3 * math.sin(2 * math.pi * 3 * i / 44100)
            frequency = base_freq * (1 + modulation)
            sample = 0.4 * math.sin(2 * math.pi * frequency * i / 44100) * math.exp(-t / 0.8)
            samples.append(sample)
        return samples

    def generate_whisper(self, duration_samples):
        """Generate wraith whisper"""
        samples = []
        for i in range(duration_samples):
            # Ethereal noise
            sample = 0.15 * random.uniform(-1, 1) * math.exp(-i / (44100 * 0.5))
            samples.append(sample)
        return samples

    def generate_creak(self, duration_samples):
        """Generate door creak"""
        samples = []
        for i in range(duration_samples):
            t = i / 44100
            # Wooden creak - modulated tone
            modulation = 0.5 * math.sin(2 * math.pi * 2 * i / 44100)
            frequency = 150 * (1 + modulation * 0.3)
            sample = 0.3 * math.sin(2 * math.pi * frequency * i / 44100) * math.exp(-t / 0.7)
            samples.append(sample)
        return samples

    def generate_chest_open(self, duration_samples):
        """Generate chest opening sound"""
        samples = []
        for i in range(duration_samples):
            t = i / 44100
            # Wooden thunk with rattle
            thunk = 0.5 * math.sin(2 * math.pi * 200 * i / 44100) * math.exp(-t / 0.2)
            rattle = 0.1 * random.uniform(-1, 1) * math.exp(-t / 0.3)
            sample = thunk + rattle
            samples.append(sample)
        return samples

    def generate_footstep(self, duration_samples):
        """Generate footstep sound"""
        samples = []
        for i in range(duration_samples):
            t = i / 44100
            # Soft thud with texture
            thud = 0.4 * math.sin(2 * math.pi * 150 * i / 44100) * math.exp(-t / 0.15)
            texture = 0.1 * random.uniform(-1, 1) * math.exp(-t / 0.2)
            sample = thud + texture
            samples.append(sample)
        return samples

    def create_procedural_sound(self, sound_name, samples):
        """Create a sound object from samples"""
        if not hasattr(self, 'procedural_sounds'):
            self.procedural_sounds = {}

        # Convert samples to WAV data
        wav_data = self.samples_to_wav(samples)

        # Store both samples and WAV data
        self.procedural_sounds[sound_name] = {
            'samples': samples,
            'wav_data': wav_data
        }

        print(f"Created procedural sound: {sound_name} ({len(samples)} samples)")

    def samples_to_wav(self, samples):
        """Convert audio samples to WAV format bytes"""
        import struct
        import io

        # WAV file parameters
        sample_rate = 44100
        num_channels = 1  # Mono
        bits_per_sample = 16
        byte_rate = sample_rate * num_channels * bits_per_sample // 8
        block_align = num_channels * bits_per_sample // 8

        # Convert samples to 16-bit integers
        int_samples = []
        for sample in samples:
            # Clamp sample to [-1, 1] and convert to 16-bit
            clamped = max(-1.0, min(1.0, sample))
            int_sample = int(clamped * 32767)
            int_samples.append(int_sample)

        # Create WAV data
        wav_data = io.BytesIO()

        # WAV header
        wav_data.write(b'RIFF')
        wav_data.write(struct.pack('<I', 36 + len(int_samples) * 2))  # File size
        wav_data.write(b'WAVE')
        wav_data.write(b'fmt ')
        wav_data.write(struct.pack('<I', 16))  # Format chunk size
        wav_data.write(struct.pack('<H', 1))   # Audio format (PCM)
        wav_data.write(struct.pack('<H', num_channels))
        wav_data.write(struct.pack('<I', sample_rate))
        wav_data.write(struct.pack('<I', byte_rate))
        wav_data.write(struct.pack('<H', block_align))
        wav_data.write(struct.pack('<H', bits_per_sample))
        wav_data.write(b'data')
        wav_data.write(struct.pack('<I', len(int_samples) * 2))  # Data size

        # Write samples
        for sample in int_samples:
            wav_data.write(struct.pack('<h', sample))

        return wav_data.getvalue()

    def play_procedural_sound(self, sound_name, volume=1.0, loop=False):
        """Play a procedural sound using WAV data"""
        if not hasattr(self, 'procedural_sounds') or sound_name not in self.procedural_sounds:
            print(f"Procedural sound '{sound_name}' not found")
            return None

        try:
            # Create temporary WAV file
            wav_data = self.procedural_sounds[sound_name]['wav_data']

            # Create temporary file in game directory
            import os
            game_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            temp_dir = os.path.join(game_dir, 'temp_audio')
            os.makedirs(temp_dir, exist_ok=True)

            temp_fd, temp_path = tempfile.mkstemp(suffix='.wav', dir=temp_dir)
            try:
                with os.fdopen(temp_fd, 'wb') as temp_file:
                    temp_file.write(wav_data)

                # Convert Windows path to Unix-style path for Panda3D
                unix_path = temp_path.replace('\\', '/').replace('H:', '/h')

                # Load and play the sound
                if hasattr(self, 'loader'):
                    panda_path = temp_path.replace(os.sep, '/')
                    if not panda_path.startswith('/'):
                        panda_path = '/' + panda_path.replace(':', '')
                    sound = self.loader.loadSfx(panda_path)
                else:
                    # Fallback if no loader available
                    print(f"Could not load procedural sound '{sound_name}' - no loader available")
                    return None

                if sound:
                    sound.setVolume(volume * self.master_volume)
                    if loop:
                        sound.setLoop(True)
                    sound.play()

                    # Store reference to prevent garbage collection
                    if not hasattr(self, 'active_procedural_sounds'):
                        self.active_procedural_sounds = []
                    self.active_procedural_sounds.append((sound, temp_path))

                    return f"procedural_{sound_name}"
                else:
                    print(f"Failed to create sound from procedural data: {sound_name}")

            finally:
                # Clean up temporary file after a delay
                def cleanup_temp_file():
                    try:
                        if os.path.exists(temp_path):
                            os.unlink(temp_path)
                    except:
                        pass  # Ignore cleanup errors

                # Schedule cleanup after sound should finish (plus buffer)
                try:
                    import base
                    base.taskMgr.doMethodLater(10.0, lambda task: cleanup_temp_file(), f"cleanup_{sound_name}")
                except:
                    # If base is not available, just cleanup immediately
                    cleanup_temp_file()

        except Exception as e:
            print(f"Error playing procedural sound '{sound_name}': {e}")
            return None

    def play_procedural_3d_sound(self, sound_name, position, volume=1.0):
        """Play a procedural 3D sound using WAV data"""
        if not hasattr(self, 'procedural_sounds') or sound_name not in self.procedural_sounds:
            print(f"Procedural sound '{sound_name}' not found")
            return None

        try:
            # Create temporary WAV file
            wav_data = self.procedural_sounds[sound_name]['wav_data']

            # Create temporary file in game directory
            import os
            game_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            temp_dir = os.path.join(game_dir, 'temp_audio')
            os.makedirs(temp_dir, exist_ok=True)

            temp_fd, temp_path = tempfile.mkstemp(suffix='.wav', dir=temp_dir)
            try:
                with os.fdopen(temp_fd, 'wb') as temp_file:
                    temp_file.write(wav_data)

                # Load and play the sound
                if hasattr(self, 'loader'):
                    panda_path = temp_path.replace(os.sep, '/')
                    if not panda_path.startswith('/'):
                        panda_path = '/' + panda_path.replace(':', '')
                    sound = self.loader.loadSfx(panda_path)
                else:
                    print(f"Could not load procedural sound '{sound_name}' - no loader available")
                    return None

                if sound:
                    # Calculate distance-based volume
                    if hasattr(self, 'render') and hasattr(self, 'camera'):
                        try:
                            import base
                            camera_pos = base.camera.getPos()
                            distance = (position - camera_pos).length()
                            distance_volume = self.calculate_distance_volume(distance)
                            final_volume = volume * distance_volume * self.master_volume
                        except:
                            final_volume = volume * self.master_volume
                    else:
                        final_volume = volume * self.master_volume

                    sound.setVolume(final_volume)
                    sound.play()

                    # Store reference to prevent garbage collection
                    if not hasattr(self, 'active_procedural_sounds'):
                        self.active_procedural_sounds = []
                    self.active_procedural_sounds.append((sound, temp_path))

                    return f"procedural_3d_{sound_name}"
                else:
                    print(f"Failed to create sound from procedural data: {sound_name}")

            finally:
                # Clean up temporary file after a delay
                def cleanup_temp_file():
                    try:
                        if os.path.exists(temp_path):
                            os.unlink(temp_path)
                    except:
                        pass  # Ignore cleanup errors

                # Schedule cleanup after sound should finish (plus buffer)
                try:
                    import base
                    base.taskMgr.doMethodLater(10.0, lambda task: cleanup_temp_file(), f"cleanup_{sound_name}")
                except:
                    # If base is not available, just cleanup immediately
                    cleanup_temp_file()

        except Exception as e:
            print(f"Error playing procedural 3D sound '{sound_name}': {e}")
            return None
        
    def play_ambient_sound(self, sound_name, loop=True, volume=None):
        """Play ambient background sounds"""
        volume = volume or self.ambient_volume

        # Try procedural sound first
        if hasattr(self, 'procedural_sounds') and sound_name in self.procedural_sounds:
            print(f"Playing procedural ambient sound: {sound_name} (volume: {volume}, loop: {loop})")
            return self.play_procedural_sound(sound_name, volume, loop)
        elif sound_name in self.ambient_sounds:
            print(f"Playing ambient sound: {sound_name} (volume: {volume}, loop: {loop})")
            # In a real implementation, this would load and play the file
            return f"ambient_{sound_name}"
        else:
            print(f"Ambient sound '{sound_name}' not found")
            return None
        
    def play_3d_sound(self, sound_name, sound_category, position, volume=None):
        """Play a 3D positioned sound effect"""
        volume = volume or self.get_category_volume(sound_category)

        # Try procedural sound first
        if hasattr(self, 'procedural_sounds') and sound_name in self.procedural_sounds:
            print(f"Playing procedural 3D sound: {sound_name} at {position} (volume: {volume:.2f})")
            return self.play_procedural_3d_sound(sound_name, position, volume)
        else:
            sound_dict = self.get_sound_category(sound_category)
            if sound_name not in sound_dict:
                print(f"3D sound '{sound_name}' not found in category '{sound_category}'")
                return None

            # Calculate distance-based volume
            if hasattr(base, 'camera'):
                camera_pos = base.camera.getPos()
                distance = (position - camera_pos).length()
                distance_volume = self.calculate_distance_volume(distance)
                final_volume = volume * distance_volume * self.master_volume
            else:
                final_volume = volume * self.master_volume

            print(f"Playing 3D sound: {sound_name} at {position} (volume: {final_volume:.2f})")
            return f"3d_{sound_category}_{sound_name}"
        
    def get_sound_category(self, category):
        """Get the sound dictionary for a specific category"""
        categories = {
            'ambient': self.ambient_sounds,
            'combat': self.combat_sounds,
            'magic': self.magic_sounds,
            'creature': self.creature_sounds,
            'interactive': self.interactive_sounds
        }
        return categories.get(category, {})
        
    def get_category_volume(self, category):
        """Get the default volume for a sound category"""
        volumes = {
            'ambient': self.ambient_volume,
            'combat': self.combat_volume,
            'magic': self.magic_volume,
            'creature': self.creature_volume,
            'interactive': self.interactive_volume
        }
        return volumes.get(category, 0.5)
        
    def calculate_distance_volume(self, distance):
        """Calculate volume based on distance for 3D audio"""
        if distance <= self.reference_distance:
            return 1.0
        elif distance >= self.max_audio_distance:
            return 0.0
        else:
            # Linear falloff (could be exponential for more realism)
            falloff = 1.0 - ((distance - self.reference_distance) / 
                           (self.max_audio_distance - self.reference_distance))
            return max(0.0, falloff)
            
    def play_magic_sound(self, spell_name, position, volume=None):
        """Play magic spell sound effects"""
        sound_map = {
            'Fireball': 'fireball_cast',
            'Lightning Bolt': 'lightning_cast',
            'Heal': 'heal_cast',
            'Magic Shield': 'shield_cast'
        }
        
        sound_name = sound_map.get(spell_name, 'fireball_cast')
        return self.play_3d_sound(sound_name, 'magic', position, volume)
        
    def play_magic_impact_sound(self, spell_name, position, volume=None):
        """Play magic impact sound effects"""
        sound_map = {
            'Fireball': 'fireball_impact',
            'Lightning Bolt': 'lightning_strike',
            'Heal': 'mana_restore',
            'Magic Shield': 'shield_cast'
        }
        
        sound_name = sound_map.get(spell_name, 'fireball_impact')
        return self.play_3d_sound(sound_name, 'magic', position, volume)
        
    def play_combat_sound(self, weapon_name, action, position, volume=None):
        """Play combat-related sound effects"""
        sound_map = {
            ('Iron Sword', 'swing'): 'sword_swing',
            ('Iron Sword', 'hit'): 'sword_hit',
            ('Heavy Crossbow', 'fire'): 'crossbow_shot',
            ('Heavy Crossbow', 'reload'): 'crossbow_reload',
            ('Mystic Staff', 'swing'): 'staff_strike',
            ('Mystic Staff', 'hit'): 'staff_strike'
        }
        
        sound_name = sound_map.get((weapon_name, action), 'sword_swing')
        return self.play_3d_sound(sound_name, 'combat', position, volume)
        
    def play_creature_sound(self, creature_type, action, position, volume=None):
        """Play creature-related sound effects"""
        sound_map = {
            ('skeleton', 'idle'): 'skeleton_rattle',
            ('skeleton', 'attack'): 'skeleton_attack',
            ('ghoul', 'idle'): 'ghoul_growl',
            ('ghoul', 'attack'): 'ghoul_attack',
            ('shadow_wraith', 'idle'): 'wraith_whisper',
            ('shadow_wraith', 'teleport'): 'wraith_teleport',
            ('undead_knight', 'move'): 'knight_armor',
            ('dark_sorcerer', 'cast'): 'sorcerer_chant',
            ('any', 'death'): 'creature_death'
        }
        
        sound_name = sound_map.get((creature_type, action), 'skeleton_rattle')
        return self.play_3d_sound(sound_name, 'creature', position, volume)
        
    def play_footstep_sound(self, position, surface_type='stone'):
        """Play footstep sounds for player movement"""
        sound_name = f'footstep_{surface_type}'
        return self.play_3d_sound(sound_name, 'interactive', position, 0.3)
        
    def start_ambient_atmosphere(self):
        """Start ambient atmospheric sounds"""
        print("DEBUG: Starting dark fantasy ambient atmosphere...")
        print(f"DEBUG: Audio system initialized: {self.audio3d is not None}")
        print(f"DEBUG: Loader available: {self.loader is not None}")
        print(f"DEBUG: Procedural sounds available: {hasattr(self, 'procedural_sounds')}")

        # Play main dungeon ambience
        ambient_id = self.play_ambient_sound('dungeon_ambient', loop=True, volume=0.3)
        if ambient_id:
            self.ambient_loops.append(ambient_id)
            print(f"DEBUG: Started ambient sound: {ambient_id}")
        else:
            print("DEBUG: Failed to start dungeon ambient sound")

        # Add subtle wind sounds
        wind_id = self.play_ambient_sound('wind_howl', loop=True, volume=0.2)
        if wind_id:
            self.ambient_loops.append(wind_id)
            print(f"DEBUG: Started wind sound: {wind_id}")
        else:
            print("DEBUG: Failed to start wind sound")

        # Random dripping water
        self.schedule_random_ambient_sounds()
        
    def schedule_random_ambient_sounds(self):
        """Schedule random ambient sound effects"""
        def play_random_ambient():
            # Random dripping water
            if random.random() < 0.3:  # 30% chance
                random_pos = Point3(
                    random.uniform(-10, 10),
                    random.uniform(-10, 10),
                    random.uniform(2, 4)
                )
                self.play_3d_sound('dripping_water', 'ambient', random_pos, 0.2)
                
            # Random distant thunder
            if random.random() < 0.1:  # 10% chance
                random_pos = Point3(
                    random.uniform(-30, 30),
                    random.uniform(-30, 30),
                    random.uniform(5, 10)
                )
                self.play_3d_sound('distant_thunder', 'ambient', random_pos, 0.4)
                
            # Schedule next random sounds
            delay = random.uniform(3.0, 8.0)  # 3-8 seconds
            base.taskMgr.doMethodLater(delay, lambda task: play_random_ambient(), "random_ambient")
            
        # Start the random ambient sound cycle
        play_random_ambient()
        
    def stop_ambient_sounds(self):
        """Stop all ambient sounds"""
        print("Stopping ambient sounds...")
        
        # In a real implementation, this would stop all ambient loops
        for ambient_id in self.ambient_loops:
            print(f"Stopping ambient sound: {ambient_id}")
            # sound.stop()
            
        self.ambient_loops.clear()
        
        # Remove random ambient task
        base.taskMgr.remove("random_ambient")
        
    def set_master_volume(self, volume):
        """Set the master volume for all audio"""
        self.master_volume = max(0.0, min(1.0, volume))
        print(f"Master volume set to: {self.master_volume:.2f}")
        
    def set_category_volume(self, category, volume):
        """Set volume for a specific audio category"""
        volume = max(0.0, min(1.0, volume))
        
        if category == 'ambient':
            self.ambient_volume = volume
        elif category == 'combat':
            self.combat_volume = volume
        elif category == 'magic':
            self.magic_volume = volume
        elif category == 'creature':
            self.creature_volume = volume
        elif category == 'interactive':
            self.interactive_volume = volume
            
        print(f"{category.capitalize()} volume set to: {volume:.2f}")
        
    def mute_all_audio(self):
        """Mute all audio"""
        self.set_master_volume(0.0)
        
    def unmute_all_audio(self):
        """Unmute all audio (restore to 70% volume)"""
        self.set_master_volume(0.7)
        
    def play_ui_sound(self, action):
        """Play user interface sounds"""
        ui_sounds = {
            'menu_select': 'item_pickup',
            'menu_back': 'door_creak',
            'inventory_open': 'chest_open',
            'spell_equip': 'torch_ignite'
        }
        
        if action in ui_sounds:
            # UI sounds are not 3D positioned
            sound_name = ui_sounds[action]
            self.play_sound_with_instance_management('interactive', sound_name, priority=1)
            
    def play_sound_with_instance_management(self, category, sound_name, position=None, priority=0):
        """Play sound with instance limiting and priority management"""
        if category not in self.audio_instances:
            print(f"Warning: Unknown audio category {category}")
            return None
            
        # Check instance limit
        current_instances = len(self.audio_instances[category])
        max_instances = self.instance_limits[category]
        
        if current_instances >= max_instances:
            # Remove oldest or lowest priority instance
            self.remove_oldest_instance(category, priority)
            
        # Create new sound instance
        sound_instance = {
            'name': sound_name,
            'category': category,
            'position': position,
            'priority': priority,
            'start_time': globalClock.getFrameTime() if hasattr(base, 'globalClock') else 0
        }
        
        # Add to instance tracking
        self.audio_instances[category].append(sound_instance)
        
        # Apply category volume
        volume = self.category_volumes[category] * self.master_volume
        
        print(f"Playing {category} sound: {sound_name} (volume: {volume:.2f}, instances: {len(self.audio_instances[category])}/{max_instances})")
        
        # In a real implementation, this would play the actual sound
        # For now, we'll simulate sound instance management
        return sound_instance
        
    def remove_oldest_instance(self, category, new_priority):
        """Remove the oldest or lowest priority sound instance"""
        instances = self.audio_instances[category]
        if not instances:
            return
            
        # Find instance to remove (prefer lowest priority, then oldest)
        to_remove = None
        lowest_priority = float('inf')
        oldest_time = float('inf')
        
        for instance in instances:
            if instance['priority'] < lowest_priority:
                lowest_priority = instance['priority']
                oldest_time = instance['start_time']
                to_remove = instance
            elif instance['priority'] == lowest_priority and instance['start_time'] < oldest_time:
                oldest_time = instance['start_time']
                to_remove = instance
                
        if to_remove:
            instances.remove(to_remove)
            print(f"Removed {category} sound instance: {to_remove['name']} (priority: {to_remove['priority']})")
            
    def cleanup_finished_instances(self):
        """Clean up finished sound instances"""
        current_time = globalClock.getFrameTime() if hasattr(base, 'globalClock') else 0
        
        for category in self.audio_instances:
            # Remove instances older than 10 seconds (assuming they've finished)
            self.audio_instances[category] = [
                instance for instance in self.audio_instances[category]
                if current_time - instance['start_time'] < 10.0
            ]
            
    def ducking_system(self, primary_category, secondary_categories, duck_factor=0.3):
        """Implement audio ducking - reduce volume of secondary sounds when primary plays"""
        primary_active = len(self.audio_instances[primary_category]) > 0
        
        if primary_active:
            for category in secondary_categories:
                # Reduce volume of secondary categories
                self.category_volumes[category] *= duck_factor
                print(f"Ducking {category} volume to {self.category_volumes[category]:.2f}")
        else:
            # Restore original volumes
            original_volumes = {
                'combat': 0.6,
                'magic': 0.5,
                'ambient': 0.3,
                'creature': 0.7,
                'interactive': 0.4
            }
            for category in secondary_categories:
                self.category_volumes[category] = original_volumes[category]
                
    def crossfade_ambient(self, from_sound, to_sound, duration=2.0):
        """Smoothly transition between ambient sounds"""
        print(f"Crossfading ambient from {from_sound} to {to_sound} over {duration}s")
        
        # In a real implementation, this would:
        # 1. Gradually reduce volume of from_sound
        # 2. Gradually increase volume of to_sound
        # 3. Stop from_sound when volume reaches 0
        
        # For now, we'll simulate the transition
        if from_sound in self.ambient_loops:
            self.ambient_loops.remove(from_sound)
            
        if to_sound not in self.ambient_loops:
            self.ambient_loops.append(to_sound)
            
    def cleanup(self):
        """Cleanup audio system"""
        print("Cleaning up audio system...")
        
        # Stop all ambient sounds
        self.stop_ambient_sounds()
        
        # Stop all active sounds
        for sound_id in self.active_sounds:
            print(f"Stopping active sound: {sound_id}")
            # sound.stop()
            
        self.active_sounds.clear()
        
        # Clean up 3D audio manager
        if self.audio3d:
            # self.audio3d.cleanup()
            pass
            
        self.ignoreAll()