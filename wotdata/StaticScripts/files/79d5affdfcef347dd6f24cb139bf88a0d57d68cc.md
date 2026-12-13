# Static script analysis

- Source: scripts/client/comp7_light/gui/shared/tooltips/comp7_light_tooltips.py
- Source type: loose
- Package: 
- SHA-1: 11e5f8e4c6ccedd663cfc92099978ac7ce64fc33
- Status: **SOURCE_PARSED**
- Module: comp7_light_tooltips

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- Comp7LightRoleSkillLobbyTooltipData — class (line 7)
  - Bases: RoleSkillLobbyTooltipData
- Comp7LightRoleSkillLobbyTooltipData.__comp7LightController — assignment (line 8)
- Comp7LightRoleSkillLobbyTooltipData._modeController — property (line 10)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- Comp7LightRoleSkillBattleTooltipData — class (line 15)
  - Bases: RoleSkillBattleTooltipData
- Comp7LightRoleSkillBattleTooltipData.__comp7LightController — assignment (line 16)
- Comp7LightRoleSkillBattleTooltipData._modeController — property (line 18)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())

## Imports and inheritance

- comp7_light_tooltips -> __future__ (IMPORTS, line 2)
- comp7_light_tooltips -> comp7_core.gui.shared.tooltips.comp7_core_tooltips (IMPORTS, line 3)
- comp7_light_tooltips -> helpers (IMPORTS, line 4)
- comp7_light_tooltips -> skeletons.gui.game_control (IMPORTS, line 5)
- comp7_light_tooltips.Comp7LightRoleSkillLobbyTooltipData -> RoleSkillLobbyTooltipData (INHERITS, line 7)
- comp7_light_tooltips.Comp7LightRoleSkillBattleTooltipData -> RoleSkillBattleTooltipData (INHERITS, line 15)

## Function and method calls

- Comp7LightRoleSkillLobbyTooltipData -> dependency.descriptor (line 8)
- Comp7LightRoleSkillBattleTooltipData -> dependency.descriptor (line 16)

## Attribute access

- dependency.descriptor [LOAD] (line 8)
- self.__comp7LightController [LOAD] (line 12)
- dependency.descriptor [LOAD] (line 16)
- self.__comp7LightController [LOAD] (line 20)

## Control flow and exception handling

- RETURN in Comp7LightRoleSkillLobbyTooltipData._modeController (line 12)
- RETURN in Comp7LightRoleSkillBattleTooltipData._modeController (line 20)

## Name references

- dependency in Comp7LightRoleSkillLobbyTooltipData (line 8)
- IComp7LightController in Comp7LightRoleSkillLobbyTooltipData (line 8)
- self in Comp7LightRoleSkillLobbyTooltipData._modeController (line 12)
- dependency in Comp7LightRoleSkillBattleTooltipData (line 16)
- IComp7LightController in Comp7LightRoleSkillBattleTooltipData (line 16)
- self in Comp7LightRoleSkillBattleTooltipData._modeController (line 20)
