# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/classic/map_info_tip.py
- Source type: loose
- Package: 
- SHA-1: 91fba8d5d3e004fae2a1237cacab92be4967a92d
- Status: **SOURCE_PARSED**
- Module: map_info_tip

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MapInfoTip — class (line 7)
  - Bases: MapInfoTipMeta
- MapInfoTip.__sessionProvider — assignment (line 8)
- MapInfoTip._populate — method (line 10)
  - Arguments: self

## Imports and inheritance

- map_info_tip -> __future__ (IMPORTS, line 2)
- map_info_tip -> gui.Scaleform.daapi.view.meta.MapInfoTipMeta (IMPORTS, line 3)
- map_info_tip -> helpers (IMPORTS, line 4)
- map_info_tip -> skeletons.gui.battle_session (IMPORTS, line 5)
- map_info_tip.MapInfoTip -> MapInfoTipMeta (INHERITS, line 7)

## Function and method calls

- MapInfoTip -> dependency.descriptor (line 8)
- MapInfoTip._populate -> super()._populate (line 11)
- MapInfoTip._populate -> super (line 11)
- MapInfoTip._populate -> self.as_setEnabledS (line 12)
- MapInfoTip._populate -> self.__sessionProvider.arenaVisitor.extra.isMapsInDevelopmentEnabled (line 12)

## Attribute access

- dependency.descriptor [LOAD] (line 8)
- super()._populate [LOAD] (line 11)
- self.as_setEnabledS [LOAD] (line 12)
- self.__sessionProvider.arenaVisitor.extra.isMapsInDevelopmentEnabled [LOAD] (line 12)
- self.__sessionProvider.arenaVisitor.extra [LOAD] (line 12)
- self.__sessionProvider.arenaVisitor [LOAD] (line 12)
- self.__sessionProvider [LOAD] (line 12)

## Control flow and exception handling


## Name references

- dependency in MapInfoTip (line 8)
- IBattleSessionProvider in MapInfoTip (line 8)
- super in MapInfoTip._populate (line 11)
- MapInfoTip in MapInfoTip._populate (line 11)
- self in MapInfoTip._populate (line 11)
- self in MapInfoTip._populate (line 12)
- self in MapInfoTip._populate (line 12)
