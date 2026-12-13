# Static script analysis

- Source: scripts/client/comp7/gui/Scaleform/daapi/view/battle/comp7_bans_widget.py
- Source type: loose
- Package: 
- SHA-1: e93d7d91fdfbccb29d11de315573691d87c1ffd9
- Status: **SOURCE_PARSED**
- Module: comp7_bans_widget

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- _logger — assignment (line 10)
- Comp7BansWidget — class (line 12)
  - Bases: InjectComponentAdaptor
- Comp7BansWidget.__sessionProvider — assignment (line 13)
- Comp7BansWidget._onPopulate — method (line 15)
  - Arguments: self
- Comp7BansWidget._onPopulate.vehicleBanCtrl — assignment (line 16)
- Comp7BansWidget._makeInjectView — method (line 25)
  - Arguments: self

## Imports and inheritance

- comp7_bans_widget -> __future__ (IMPORTS, line 2)
- comp7_bans_widget -> logging (IMPORTS, line 3)
- comp7_bans_widget -> comp7_core.gui.comp7_core_constants (IMPORTS, line 4)
- comp7_bans_widget -> comp7.gui.impl.battle.vehicle_ban.ban_widget (IMPORTS, line 5)
- comp7_bans_widget -> constants (IMPORTS, line 6)
- comp7_bans_widget -> gui.Scaleform.framework.entities.inject_component_adaptor (IMPORTS, line 7)
- comp7_bans_widget -> helpers (IMPORTS, line 8)
- comp7_bans_widget -> skeletons.gui.battle_session (IMPORTS, line 9)
- comp7_bans_widget.Comp7BansWidget -> InjectComponentAdaptor (INHERITS, line 12)

## Function and method calls

- comp7_bans_widget -> logging.getLogger (line 10)
- Comp7BansWidget -> dependency.descriptor (line 13)
- Comp7BansWidget._onPopulate -> self.__sessionProvider.dynamic.getControllerByID (line 16)
- Comp7BansWidget._onPopulate -> self.__sessionProvider.arenaVisitor.getArenaPeriod (line 19)
- Comp7BansWidget._onPopulate -> self._createInjectView (line 22)
- Comp7BansWidget._makeInjectView -> BanWidgetView (line 26)

## Attribute access

- logging.getLogger [LOAD] (line 10)
- dependency.descriptor [LOAD] (line 13)
- self.__sessionProvider.dynamic.getControllerByID [LOAD] (line 16)
- self.__sessionProvider.dynamic [LOAD] (line 16)
- self.__sessionProvider [LOAD] (line 16)
- BATTLE_CTRL_ID.COMP7_VEHICLE_BAN_CTRL [LOAD] (line 16)
- vehicleBanCtrl.isVehicleBanEnabled [LOAD] (line 17)
- self.__sessionProvider.arenaVisitor.getArenaPeriod [LOAD] (line 19)
- self.__sessionProvider.arenaVisitor [LOAD] (line 19)
- self.__sessionProvider [LOAD] (line 19)
- ARENA_PERIOD.BATTLE [LOAD] (line 19)
- self._createInjectView [LOAD] (line 22)

## Control flow and exception handling

- IF in Comp7BansWidget._onPopulate (line 17)
- RETURN in Comp7BansWidget._onPopulate (line 18)
- IF in Comp7BansWidget._onPopulate (line 19)
- RETURN in Comp7BansWidget._onPopulate (line 20)
- RETURN in Comp7BansWidget._onPopulate (line 23)
- RETURN in Comp7BansWidget._makeInjectView (line 26)

## Name references

- logging in comp7_bans_widget (line 10)
- __name__ in comp7_bans_widget (line 10)
- dependency in Comp7BansWidget (line 13)
- IBattleSessionProvider in Comp7BansWidget (line 13)
- self in Comp7BansWidget._onPopulate (line 16)
- BATTLE_CTRL_ID in Comp7BansWidget._onPopulate (line 16)
- vehicleBanCtrl in Comp7BansWidget._onPopulate (line 17)
- None in Comp7BansWidget._onPopulate (line 17)
- vehicleBanCtrl in Comp7BansWidget._onPopulate (line 17)
- self in Comp7BansWidget._onPopulate (line 19)
- ARENA_PERIOD in Comp7BansWidget._onPopulate (line 19)
- self in Comp7BansWidget._onPopulate (line 22)
- BanWidgetView in Comp7BansWidget._makeInjectView (line 26)
