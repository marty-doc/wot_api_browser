# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/tooltips/battle_opt_devices_builder.py
- Source type: loose
- Package: 
- SHA-1: 8527c8fcb87d2c433b14408e0dadb5c4370cc322
- Status: **SOURCE_PARSED**
- Module: battle_opt_devices_builder

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- __all__ — assignment (line 7)
- getTooltipBuilders — function (line 9)

## Imports and inheritance

- battle_opt_devices_builder -> __future__ (IMPORTS, line 2)
- battle_opt_devices_builder -> gui.Scaleform.genConsts.TOOLTIPS_CONSTANTS (IMPORTS, line 3)
- battle_opt_devices_builder -> gui.shared.tooltips (IMPORTS, line 4)
- battle_opt_devices_builder -> gui.shared.tooltips (IMPORTS, line 5)
- battle_opt_devices_builder -> gui.shared.tooltips.builders (IMPORTS, line 6)

## Function and method calls

- getTooltipBuilders -> DataBuilder (line 10)
- getTooltipBuilders -> battle_opt_devices.BattleOptDeviceTooltipData (line 10)
- getTooltipBuilders -> contexts.ToolTipContext (line 10)

## Attribute access

- TOOLTIPS_CONSTANTS.BATTLE_OPT_DEVICE [LOAD] (line 10)
- TOOLTIPS_CONSTANTS.BATTLE_OPT_DEVICE_UI [LOAD] (line 10)
- battle_opt_devices.BattleOptDeviceTooltipData [LOAD] (line 10)
- contexts.ToolTipContext [LOAD] (line 10)

## Control flow and exception handling

- RETURN in getTooltipBuilders (line 10)

## Name references

- DataBuilder in getTooltipBuilders (line 10)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 10)
- TOOLTIPS_CONSTANTS in getTooltipBuilders (line 10)
- battle_opt_devices in getTooltipBuilders (line 10)
- contexts in getTooltipBuilders (line 10)
- None in getTooltipBuilders (line 10)
