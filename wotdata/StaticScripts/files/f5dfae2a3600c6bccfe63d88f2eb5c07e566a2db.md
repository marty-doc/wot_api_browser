# Static script analysis

- Source: scripts/client/comp7_light/gui/Scaleform/__init__.pyc
- Source type: loose
- Package: 
- SHA-1: 2f6f22d9b9d28b0e22e1650ab87143a5c92b7b0c
- Status: **BYTECODE_DECOMPILED**
- Module: __init__

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- registerComp7LightScaleform — function (line 10)

## Imports and inheritance

- __init__ -> __future__ (IMPORTS, line 2)
- __init__ -> comp7_light.gui.Scaleform.genConsts.TOOLTIPS_BATTLE_CONSTANTS (IMPORTS, line 3)
- __init__ -> comp7_light.gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 4)
- __init__ -> comp7_light_constants (IMPORTS, line 5)
- __init__ -> gui.Scaleform.daapi.settings.config (IMPORTS, line 6)
- __init__ -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 7)
- __init__ -> gui.shared.system_factory (IMPORTS, line 8)

## Function and method calls

- registerComp7LightScaleform -> registerScaleformLobbyPackages (line 11)
- registerComp7LightScaleform -> registerLobbyTooltipsBuilders (line 12)
- registerComp7LightScaleform -> registerScaleformBattlePackages (line 13)
- registerComp7LightScaleform -> COMP7_LIGHT_BATTLE_TOOLTIPS.COMP7_LIGHT_BATTLE_SET.append (line 14)
- registerComp7LightScaleform -> registerBattleTooltipsBuilders (line 15)

## Attribute access

- COMP7_LIGHT_TOOLTIPS.COMP7_LIGHT_LOBBY_SET [LOAD] (line 12)
- ARENA_GUI_TYPE.COMP7_LIGHT [LOAD] (line 13)
- COMP7_LIGHT_BATTLE_TOOLTIPS.COMP7_LIGHT_BATTLE_SET.append [LOAD] (line 14)
- COMP7_LIGHT_BATTLE_TOOLTIPS.COMP7_LIGHT_BATTLE_SET [LOAD] (line 14)
- TOOLTIPS_CONSTANTS.VEHICLE_ROLES [LOAD] (line 14)
- COMP7_LIGHT_BATTLE_TOOLTIPS.COMP7_LIGHT_BATTLE_SET [LOAD] (line 15)

## Control flow and exception handling


## Name references

- registerScaleformLobbyPackages in registerComp7LightScaleform (line 11)
- registerLobbyTooltipsBuilders in registerComp7LightScaleform (line 12)
- COMP7_LIGHT_TOOLTIPS in registerComp7LightScaleform (line 12)
- registerScaleformBattlePackages in registerComp7LightScaleform (line 13)
- ARENA_GUI_TYPE in registerComp7LightScaleform (line 13)
- BATTLE_PACKAGES in registerComp7LightScaleform (line 13)
- COMP7_LIGHT_BATTLE_TOOLTIPS in registerComp7LightScaleform (line 14)
- TOOLTIPS_CONSTANTS in registerComp7LightScaleform (line 14)
- registerBattleTooltipsBuilders in registerComp7LightScaleform (line 15)
- COMP7_LIGHT_BATTLE_TOOLTIPS in registerComp7LightScaleform (line 15)
