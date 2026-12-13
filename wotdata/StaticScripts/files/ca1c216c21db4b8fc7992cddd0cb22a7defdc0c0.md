# Static script analysis

- Source: scripts/client/gui/battle_control/controllers/vse_hud_settings_ctrl/settings/respawn_hud.py
- Source type: loose
- Package: 
- SHA-1: 548f7884044f4f4fdcedac1e728691c4f0a71400
- Status: **SOURCE_PARSED**
- Module: respawn_hud

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RespawnHUDClientModel — class (line 5)
  - Bases: TextClientModel
- RespawnHUDClientModel.__slots__ — assignment (line 6)
- RespawnHUDClientModel.__init__ — method (line 8)
  - Arguments: self; dynamicRespawnHeader; dynamicRespawnSubheader; staticRespawnHeader; staticRespawnSubheader; battleOverHeader; battleOverSubheader; staticRespawnSound; dynamicRespawnSound; battleOverSound; showLivesInAlliesList; showLivesInTankPanel
- RespawnHUDClientModel.getDynamicRespawnHeader — method (line 22)
  - Arguments: self
- RespawnHUDClientModel.getDynamicRespawnSubheader — method (line 25)
  - Arguments: self
- RespawnHUDClientModel.getStaticRespawnHeader — method (line 28)
  - Arguments: self
- RespawnHUDClientModel.getStaticRespawnSubheader — method (line 31)
  - Arguments: self
- RespawnHUDClientModel.getBattleOverHeader — method (line 34)
  - Arguments: self
- RespawnHUDClientModel.getBattleOverSubheader — method (line 37)
  - Arguments: self
- RespawnHUDClientModel.__repr__ — method (line 40)
  - Arguments: self

## Imports and inheritance

- respawn_hud -> __future__ (IMPORTS, line 2)
- respawn_hud -> gui.battle_control.controllers.vse_hud_settings_ctrl.settings.base_models (IMPORTS, line 3)
- respawn_hud.RespawnHUDClientModel -> TextClientModel (INHERITS, line 5)

## Function and method calls

- RespawnHUDClientModel.__init__ -> super().__init__ (line 9)
- RespawnHUDClientModel.__init__ -> super (line 9)
- RespawnHUDClientModel.getDynamicRespawnHeader -> self._getText (line 23)
- RespawnHUDClientModel.getDynamicRespawnSubheader -> self._getText (line 26)
- RespawnHUDClientModel.getStaticRespawnHeader -> self._getText (line 29)
- RespawnHUDClientModel.getStaticRespawnSubheader -> self._getText (line 32)
- RespawnHUDClientModel.getBattleOverHeader -> self._getText (line 35)
- RespawnHUDClientModel.getBattleOverSubheader -> self._getText (line 38)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self.dynamicRespawnHeader [STORE] (line 10)
- self.dynamicRespawnSubheader [STORE] (line 11)
- self.staticRespawnHeader [STORE] (line 12)
- self.staticRespawnSubheader [STORE] (line 13)
- self.battleOverHeader [STORE] (line 14)
- self.battleOverSubheader [STORE] (line 15)
- self.staticRespawnSound [STORE] (line 16)
- self.dynamicRespawnSound [STORE] (line 17)
- self.battleOverSound [STORE] (line 18)
- self.showLivesInAlliesList [STORE] (line 19)
- self.showLivesInTankPanel [STORE] (line 20)
- self._getText [LOAD] (line 23)
- self.dynamicRespawnHeader [LOAD] (line 23)
- self._getText [LOAD] (line 26)
- self.dynamicRespawnSubheader [LOAD] (line 26)
- self._getText [LOAD] (line 29)
- self.staticRespawnHeader [LOAD] (line 29)
- self._getText [LOAD] (line 32)
- self.staticRespawnSubheader [LOAD] (line 32)
- self._getText [LOAD] (line 35)
- self.battleOverHeader [LOAD] (line 35)
- self._getText [LOAD] (line 38)
- self.battleOverSubheader [LOAD] (line 38)
- self.dynamicRespawnHeader [LOAD] (line 41)
- self.dynamicRespawnSubheader [LOAD] (line 42)
- self.staticRespawnHeader [LOAD] (line 43)
- self.staticRespawnSubheader [LOAD] (line 44)
- self.battleOverHeader [LOAD] (line 45)
- self.battleOverSubheader [LOAD] (line 46)
- self.staticRespawnSound [LOAD] (line 47)
- self.dynamicRespawnSound [LOAD] (line 48)
- self.battleOverSound [LOAD] (line 49)
- self.showLivesInAlliesList [LOAD] (line 50)
- self.showLivesInTankPanel [LOAD] (line 51)

## Control flow and exception handling

- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 10)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 11)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 12)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 13)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 16)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 17)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 18)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 19)
- ATTRIBUTE_ASSIGNMENT in RespawnHUDClientModel.__init__ (line 20)
- RETURN in RespawnHUDClientModel.getDynamicRespawnHeader (line 23)
- RETURN in RespawnHUDClientModel.getDynamicRespawnSubheader (line 26)
- RETURN in RespawnHUDClientModel.getStaticRespawnHeader (line 29)
- RETURN in RespawnHUDClientModel.getStaticRespawnSubheader (line 32)
- RETURN in RespawnHUDClientModel.getBattleOverHeader (line 35)
- RETURN in RespawnHUDClientModel.getBattleOverSubheader (line 38)
- RETURN in RespawnHUDClientModel.__repr__ (line 41)

## Name references

- super in RespawnHUDClientModel.__init__ (line 9)
- RespawnHUDClientModel in RespawnHUDClientModel.__init__ (line 9)
- self in RespawnHUDClientModel.__init__ (line 9)
- self in RespawnHUDClientModel.__init__ (line 10)
- dynamicRespawnHeader in RespawnHUDClientModel.__init__ (line 10)
- self in RespawnHUDClientModel.__init__ (line 11)
- dynamicRespawnSubheader in RespawnHUDClientModel.__init__ (line 11)
- self in RespawnHUDClientModel.__init__ (line 12)
- staticRespawnHeader in RespawnHUDClientModel.__init__ (line 12)
- self in RespawnHUDClientModel.__init__ (line 13)
- staticRespawnSubheader in RespawnHUDClientModel.__init__ (line 13)
- self in RespawnHUDClientModel.__init__ (line 14)
- battleOverHeader in RespawnHUDClientModel.__init__ (line 14)
- self in RespawnHUDClientModel.__init__ (line 15)
- battleOverSubheader in RespawnHUDClientModel.__init__ (line 15)
- self in RespawnHUDClientModel.__init__ (line 16)
- staticRespawnSound in RespawnHUDClientModel.__init__ (line 16)
- self in RespawnHUDClientModel.__init__ (line 17)
- dynamicRespawnSound in RespawnHUDClientModel.__init__ (line 17)
- self in RespawnHUDClientModel.__init__ (line 18)
- battleOverSound in RespawnHUDClientModel.__init__ (line 18)
- self in RespawnHUDClientModel.__init__ (line 19)
- showLivesInAlliesList in RespawnHUDClientModel.__init__ (line 19)
- self in RespawnHUDClientModel.__init__ (line 20)
- showLivesInTankPanel in RespawnHUDClientModel.__init__ (line 20)
- self in RespawnHUDClientModel.getDynamicRespawnHeader (line 23)
- self in RespawnHUDClientModel.getDynamicRespawnHeader (line 23)
- self in RespawnHUDClientModel.getDynamicRespawnSubheader (line 26)
- self in RespawnHUDClientModel.getDynamicRespawnSubheader (line 26)
- self in RespawnHUDClientModel.getStaticRespawnHeader (line 29)
- self in RespawnHUDClientModel.getStaticRespawnHeader (line 29)
- self in RespawnHUDClientModel.getStaticRespawnSubheader (line 32)
- self in RespawnHUDClientModel.getStaticRespawnSubheader (line 32)
- self in RespawnHUDClientModel.getBattleOverHeader (line 35)
- self in RespawnHUDClientModel.getBattleOverHeader (line 35)
- self in RespawnHUDClientModel.getBattleOverSubheader (line 38)
- self in RespawnHUDClientModel.getBattleOverSubheader (line 38)
- self in RespawnHUDClientModel.__repr__ (line 41)
- self in RespawnHUDClientModel.__repr__ (line 42)
- self in RespawnHUDClientModel.__repr__ (line 43)
- self in RespawnHUDClientModel.__repr__ (line 44)
- self in RespawnHUDClientModel.__repr__ (line 45)
- self in RespawnHUDClientModel.__repr__ (line 46)
- self in RespawnHUDClientModel.__repr__ (line 47)
- self in RespawnHUDClientModel.__repr__ (line 48)
- self in RespawnHUDClientModel.__repr__ (line 49)
- self in RespawnHUDClientModel.__repr__ (line 50)
- self in RespawnHUDClientModel.__repr__ (line 51)
