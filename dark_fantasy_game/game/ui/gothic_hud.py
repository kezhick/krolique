"""
Gothic HUD System
Handles the dark fantasy user interface including health/mana orbs, spell indicators, and weapon status.
"""

from direct.gui.OnscreenText import OnscreenText
from direct.gui.OnscreenImage import OnscreenImage
from direct.gui.DirectGui import DirectFrame
from panda3d.core import TextNode, Vec4, Vec3, TransparencyAttrib
from direct.showbase import DirectObject

class GothicHUD(DirectObject.DirectObject):
    """
    Gothic-themed HUD system for the dark fantasy game.
    Displays health, mana, spell indicators, and weapon information in medieval style.
    """
    
    def __init__(self, game_app, combat_system, magic_system, font=None):
        DirectObject.DirectObject.__init__(self)

        # System references
        self.game_app = game_app
        self.combat_system = combat_system
        self.magic_system = magic_system
        self.font = self.game_app.asset_manager.get_font("atari") if hasattr(self.game_app, 'asset_manager') else None

        # HUD state
        self.health = 100
        self.max_health = 100
        self.mana = 100
        self.max_mana = 100
        self.active_weapon = "None"
        self.active_spells = []
        
        # UI elements
        self.health_orb = None
        self.mana_orb = None
        self.health_text = None
        self.mana_text = None
        self.weapon_info = None
        self.spell_indicators = []
        self.crosshair = None
        
        # Initialize HUD
        self.setup_hud()
        
    def setup_hud(self):
        """Initialize all HUD elements"""
        print("Setting up gothic HUD...")
        
        # Setup health and mana displays
        self.setup_health_display()
        self.setup_mana_display()
        
        # Setup weapon info
        self.setup_weapon_display()
        
        # Setup spell indicators
        self.setup_spell_indicators()
        
        # Setup crosshair
        self.setup_crosshair()
        
        # Setup debug info (if needed)
        self.setup_debug_info()
        
    def setup_health_display(self):
        """Setup health orb and text display"""
        # Health orb background (dark red circle)
        self.health_orb = DirectFrame(
            frameColor=(0.4, 0.1, 0.1, 0.8),
            frameSize=(-0.08, 0.08, -0.08, 0.08),
            pos=(-1.15, 0, -0.85)
        )
        
        # Health text
        self.health_text = OnscreenText(
            text="100",
            pos=(-1.15, -0.85),
            scale=0.06,
            fg=(1, 0.2, 0.2, 1),  # Bright red
            align=TextNode.ACenter,
            font=self.font
        )
        
        # Health label
        self.health_label = OnscreenText(
            text=self.game_app.translate("health"),  # Latin for "life"
            pos=(-1.15, -0.75),
            scale=0.04,
            fg=(0.8, 0.6, 0.6, 1),  # Muted red
            align=TextNode.ACenter,
            font=self.font
        )
        
    def setup_mana_display(self):
        """Setup mana orb and text display"""
        # Mana orb background (dark blue circle)
        self.mana_orb = DirectFrame(
            frameColor=(0.1, 0.1, 0.4, 0.8),
            frameSize=(-0.08, 0.08, -0.08, 0.08),
            pos=(-0.95, 0, -0.85)
        )
        
        # Mana text
        self.mana_text = OnscreenText(
            text="100",
            pos=(-0.95, -0.85),
            scale=0.06,
            fg=(0.3, 0.5, 1, 1),  # Bright blue
            align=TextNode.ACenter,
            font=self.font
        )
        
        # Mana label
        self.mana_label = OnscreenText(
            text=self.game_app.translate("mana"),
            pos=(-0.95, -0.75),
            scale=0.04,
            fg=(0.6, 0.6, 0.8, 1),  # Muted blue
            align=TextNode.ACenter,
            font=self.font
        )
        
    def setup_weapon_display(self):
        """Setup weapon information display"""
        # Weapon frame (bottom right)
        self.weapon_frame = DirectFrame(
            frameColor=(0.2, 0.15, 0.1, 0.7),
            frameSize=(-0.15, 0.15, -0.06, 0.06),
            pos=(1.1, 0, -0.85)
        )
        
        # Weapon name
        self.weapon_info = OnscreenText(
            text=self.game_app.translate("unarmed"),
            pos=(1.1, -0.85),
            scale=0.05,
            fg=(0.9, 0.8, 0.6, 1),  # Gothic gold
            align=TextNode.ACenter,
            font=self.font
        )
        
        # Weapon type label
        self.weapon_label = OnscreenText(
            text=self.game_app.translate("weapon"),
            pos=(1.1, -0.75),
            scale=0.03,
            fg=(0.7, 0.6, 0.4, 1),  # Muted gold
            align=TextNode.ACenter,
            font=self.font
        )
        
    def setup_spell_indicators(self):
        """Setup spell indicator slots"""
        # Create spell indicator slots (bottom center)
        spell_positions = [
            (-0.15, -0.85),  # Spell slot 1
            (0, -0.85),      # Spell slot 2
            (0.15, -0.85)    # Spell slot 3
        ]
        
        for i, pos in enumerate(spell_positions):
            # Spell slot frame
            spell_frame = DirectFrame(
                frameColor=(0.15, 0.1, 0.2, 0.6),
                frameSize=(-0.04, 0.04, -0.04, 0.04),
                pos=(pos[0], 0, pos[1])
            )
            
            # Spell slot number
            spell_number = OnscreenText(
                text=str(i + 1),
                pos=(pos[0], pos[1] - 0.06),
                scale=0.03,
                fg=(0.6, 0.4, 0.8, 1),  # Purple
                align=TextNode.ACenter,
                font=self.font
            )
            
            self.spell_indicators.append({
                'frame': spell_frame,
                'number': spell_number,
                'active': False
            })
            
    def setup_crosshair(self):
        """Setup crosshair for aiming"""
        self.crosshair = OnscreenText(
            text="+",
            pos=(0, 0),
            scale=0.05,
            fg=(0.8, 0.8, 0.8, 0.7),  # Semi-transparent white
            align=TextNode.ACenter,
            font=self.font
        )
        
    def setup_debug_info(self):
        """Setup debug information display"""
        # FPS counter (top left)
        self.fps_text = OnscreenText(
            text=self.game_app.translate("fps") + "--",
            pos=(-1.3, 0.9),
            scale=0.04,
            fg=(1, 1, 0, 1),  # Yellow
            align=TextNode.ALeft,
            font=self.font
        )
        
        # Position info
        self.position_text = OnscreenText(
            text=self.game_app.translate("position") + "(0, 0, 0)",
            pos=(-1.3, 0.85),
            scale=0.04,
            fg=(0.8, 0.8, 0.8, 1),  # Light gray
            align=TextNode.ALeft,
            font=self.font
        )
        
    def update_health(self, health):
        """Update health display"""
        self.health = max(0, min(self.max_health, health))
        health_percentage = (self.health / self.max_health) * 100
        
        # Update text
        self.health_text.setText(f"{int(self.health)}")
        
        # Update orb color based on health percentage
        if health_percentage > 75:
            color = (0.4, 0.1, 0.1, 0.8)  # Dark red (healthy)
        elif health_percentage > 50:
            color = (0.5, 0.2, 0.1, 0.8)  # Orange-red (injured)
        elif health_percentage > 25:
            color = (0.6, 0.1, 0.1, 0.8)  # Bright red (wounded)
        else:
            color = (0.7, 0.05, 0.05, 0.9)  # Very bright red (critical)
            
        self.health_orb['frameColor'] = color
        
    def update_mana(self, mana):
        """Update mana display"""
        self.mana = max(0, min(self.max_mana, mana))
        mana_percentage = (self.mana / self.max_mana) * 100
        
        # Update text
        self.mana_text.setText(f"{int(self.mana)}")
        
        # Update orb color based on mana percentage
        if mana_percentage > 75:
            color = (0.1, 0.1, 0.4, 0.8)  # Dark blue (full)
        elif mana_percentage > 50:
            color = (0.1, 0.2, 0.5, 0.8)  # Medium blue
        elif mana_percentage > 25:
            color = (0.15, 0.15, 0.6, 0.8)  # Light blue
        else:
            color = (0.2, 0.2, 0.7, 0.9)  # Very light blue (low)
            
        self.mana_orb['frameColor'] = color
        
    def update_weapon_info(self, weapon_name=None):
        """Update weapon information display"""
        if weapon_name:
            self.active_weapon = weapon_name
        elif self.combat_system:
            weapon = self.combat_system.get_active_weapon()
            if weapon:
                self.active_weapon = weapon.name

        if self.weapon_info:
            self.weapon_info.setText(self.active_weapon)
        
    def set_spell_active(self, spell_slot, active=True):
        """Set a spell slot as active or inactive"""
        if 0 <= spell_slot < len(self.spell_indicators):
            indicator = self.spell_indicators[spell_slot]
            indicator['active'] = active
            
            if active:
                # Bright purple for active spell
                indicator['frame']['frameColor'] = (0.4, 0.2, 0.6, 0.9)
                indicator['number']['fg'] = (1, 0.6, 1, 1)
            else:
                # Dark purple for inactive spell
                indicator['frame']['frameColor'] = (0.15, 0.1, 0.2, 0.6)
                indicator['number']['fg'] = (0.6, 0.4, 0.8, 1)
                
    def show_spell_cooldown(self, spell_slot, cooldown_time):
        """Show cooldown timer for a spell"""
        if 0 <= spell_slot < len(self.spell_indicators):
            indicator = self.spell_indicators[spell_slot]
            # Could implement cooldown visual here
            indicator['number'].setText(f"{cooldown_time:.1f}")
            
    def update_debug_info(self, fps, position):
        """Update debug information"""
        self.fps_text.setText(f"{self.game_app.translate('fps')}{fps:.1f}")
        self.position_text.setText(f"{self.game_app.translate('position')}({position.x:.1f}, {position.y:.1f}, {position.z:.1f})")
        
    def show_damage_indicator(self, damage_amount):
        """Show damage taken indicator"""
        # Create temporary damage text
        damage_text = OnscreenText(
            text=f"-{int(damage_amount)}",
            pos=(0.2, 0.2),
            scale=0.08,
            fg=(1, 0.2, 0.2, 1),  # Bright red
            align=TextNode.ACenter,
            font=self.font
        )
        
        # Animate the damage text fading out
        def animate_damage_text():
            # Simple fade out animation
            alpha = damage_text.getColor()[-1]  # Get current alpha
            if alpha > 0:
                new_alpha = max(0, alpha - 0.05)  # Fade out gradually
                current_color = damage_text.getColor()
                damage_text.setColor(current_color[0], current_color[1], current_color[2], new_alpha)
                return True  # Continue animation
            else:
                damage_text.destroy()
                return False  # End animation

        # Start the fade animation
        try:
            base.taskMgr.add(animate_damage_text, "animate_damage_text")
        except:
            # Fallback if task manager not available
            def remove_damage_text():
                damage_text.destroy()
            try:
                base.taskMgr.doMethodLater(1.0, lambda task: remove_damage_text(), "remove_damage_text")
            except:
                pass  # If even that fails, just leave the text
        
    def show_heal_indicator(self, heal_amount):
        """Show healing indicator"""
        heal_text = OnscreenText(
            text=f"+{int(heal_amount)}",
            pos=(-0.2, 0.2),
            scale=0.08,
            fg=(0.2, 1, 0.2, 1),  # Bright green
            align=TextNode.ACenter,
            font=self.font
        )
        
        def remove_heal_text():
            heal_text.destroy()
            
        base.taskMgr.doMethodLater(1.0, lambda task: remove_heal_text(), "remove_heal_text")
        
    def show_message(self, message, duration=3.0):
        """Show a temporary message to the player"""
        message_text = OnscreenText(
            text=message,
            pos=(0, 0.3),
            scale=0.06,
            fg=(1, 1, 0.8, 1),  # Light yellow
            align=TextNode.ACenter,
            font=self.font
        )
        
        def remove_message():
            message_text.destroy()
            
        base.taskMgr.doMethodLater(duration, lambda task: remove_message(), "remove_message")
        
    def toggle_crosshair(self, show=True):
        """Show or hide the crosshair"""
        if show:
            self.crosshair.show()
        else:
            self.crosshair.hide()
            
    def set_hud_visibility(self, visible=True):
        """Show or hide the entire HUD"""
        elements = [
            self.health_orb, self.mana_orb, self.health_text, self.mana_text,
            self.health_label, self.mana_label, self.weapon_frame, self.weapon_info,
            self.weapon_label, self.crosshair
        ]
        
        for indicator in self.spell_indicators:
            elements.extend([indicator['frame'], indicator['number']])
            
        for element in elements:
            if element:
                if visible:
                    element.show()
                else:
                    element.hide()
                    
    def update_spell_info(self):
        """Update spell information from magic system"""
        if self.magic_system:
            for i in range(len(self.spell_indicators)):
                spell_info = self.magic_system.get_spell_info(i)
                if spell_info:
                    indicator = self.spell_indicators[i]
                    indicator['active'] = spell_info['can_cast']
                    if spell_info['can_cast']:
                        # Bright purple for ready spell
                        if indicator['frame']:
                            indicator['frame']['frameColor'] = (0.4, 0.2, 0.6, 0.9)
                        if indicator['number']:
                            indicator['number']['fg'] = (1, 0.6, 1, 1)
                            indicator['number'].setText(str(i + 1))
                    else:
                        # Dark purple for on cooldown
                        if indicator['frame']:
                            indicator['frame']['frameColor'] = (0.15, 0.1, 0.2, 0.6)
                        if indicator['number']:
                            indicator['number']['fg'] = (0.4, 0.2, 0.5, 1)
                            cooldown = spell_info['cooldown_remaining']
                            if cooldown > 0:
                                indicator['number'].setText(f"{cooldown:.1f}")

    def update(self, dt):
        """Update HUD elements every frame"""
        # Update weapon info
        self.update_weapon_info()

        # Update spell info
        self.update_spell_info()

        # Update FPS display
        try:
            fps = globalClock.getAverageFrameRate()
        except:
            fps = 60.0

        # Get player position (would need reference to player controller)
        # For now, use placeholder
        position = Vec3(0, 0, 0)

        self.update_debug_info(fps, position)
        
    def cleanup(self):
        """Cleanup HUD system"""
        # Destroy all UI elements
        elements = [
            self.health_orb, self.mana_orb, self.health_text, self.mana_text,
            self.health_label, self.mana_label, self.weapon_frame, self.weapon_info,
            self.weapon_label, self.crosshair, self.fps_text, self.position_text
        ]
        
        for element in elements:
            if element:
                element.destroy()
                
        for indicator in self.spell_indicators:
            if indicator['frame']:
                indicator['frame'].destroy()
            if indicator['number']:
                indicator['number'].destroy()
                
        self.ignoreAll()