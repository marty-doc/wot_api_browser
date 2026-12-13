# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/battle/shared/map_zones/mixins.pyc
- Source type: loose
- Package: 
- SHA-1: 6da64b4df34afaa11c9c6383b8fd26c8c588d92d
- Status: **BYTECODE_DECOMPILED**
- Module: mixins

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MapZonesListener — class (line 6)
  - Bases: object
- MapZonesListener._sessionProvider — assignment (line 7)
- MapZonesListener.startListen — method (line 9)
  - Arguments: self
- MapZonesListener.startListen.mapZones — assignment (line 10)
- MapZonesListener.stopListen — method (line 18)
  - Arguments: self
- MapZonesListener.stopListen.mapZones — assignment (line 19)
- MapZonesListener._onMarkerToZoneAdded — method (line 27)
  - Arguments: self; zoneMarker; matrix
- MapZonesListener._onMarkerFromZoneRemoved — method (line 30)
  - Arguments: self; zoneMarker
- MapZonesListener._onMarkerProgressUpdated — method (line 33)
  - Arguments: self; zoneMarker
- MapZonesListener._onZoneTransformed — method (line 36)
  - Arguments: self; zone
- MapZonesListener._onTransformedZoneRemoved — method (line 39)
  - Arguments: self; zone

## Imports and inheritance

- mixins -> __future__ (IMPORTS, line 2)
- mixins -> helpers (IMPORTS, line 3)
- mixins -> skeletons.gui.battle_session (IMPORTS, line 4)
- mixins.MapZonesListener -> object (INHERITS, line 6)

## Function and method calls

- MapZonesListener -> dependency.descriptor (line 7)

## Attribute access

- dependency.descriptor [LOAD] (line 7)
- self._sessionProvider.shared.mapZones [LOAD] (line 10)
- self._sessionProvider.shared [LOAD] (line 10)
- self._sessionProvider [LOAD] (line 10)
- mapZones.onMarkerToZoneAdded [STORE] (line 12)
- self._onMarkerToZoneAdded [LOAD] (line 12)
- mapZones.onMarkerFromZoneRemoved [STORE] (line 13)
- self._onMarkerFromZoneRemoved [LOAD] (line 13)
- mapZones.onMarkerProgressUpdated [STORE] (line 14)
- self._onMarkerProgressUpdated [LOAD] (line 14)
- mapZones.onZoneTransformed [STORE] (line 15)
- self._onZoneTransformed [LOAD] (line 15)
- mapZones.onTransformedZoneRemoved [STORE] (line 16)
- self._onTransformedZoneRemoved [LOAD] (line 16)
- self._sessionProvider.shared.mapZones [LOAD] (line 19)
- self._sessionProvider.shared [LOAD] (line 19)
- self._sessionProvider [LOAD] (line 19)
- mapZones.onMarkerToZoneAdded [STORE] (line 21)
- self._onMarkerToZoneAdded [LOAD] (line 21)
- mapZones.onMarkerFromZoneRemoved [STORE] (line 22)
- self._onMarkerFromZoneRemoved [LOAD] (line 22)
- mapZones.onMarkerProgressUpdated [STORE] (line 23)
- self._onMarkerProgressUpdated [LOAD] (line 23)
- mapZones.onZoneTransformed [STORE] (line 24)
- self._onZoneTransformed [LOAD] (line 24)
- mapZones.onTransformedZoneRemoved [STORE] (line 25)
- self._onTransformedZoneRemoved [LOAD] (line 25)

## Control flow and exception handling

- IF in MapZonesListener.startListen (line 11)
- AUGMENTED_ASSIGNMENT in MapZonesListener.startListen (line 12)
- AUGMENTED_ASSIGNMENT in MapZonesListener.startListen (line 13)
- AUGMENTED_ASSIGNMENT in MapZonesListener.startListen (line 14)
- AUGMENTED_ASSIGNMENT in MapZonesListener.startListen (line 15)
- AUGMENTED_ASSIGNMENT in MapZonesListener.startListen (line 16)
- IF in MapZonesListener.stopListen (line 20)
- AUGMENTED_ASSIGNMENT in MapZonesListener.stopListen (line 21)
- AUGMENTED_ASSIGNMENT in MapZonesListener.stopListen (line 22)
- AUGMENTED_ASSIGNMENT in MapZonesListener.stopListen (line 23)
- AUGMENTED_ASSIGNMENT in MapZonesListener.stopListen (line 24)
- AUGMENTED_ASSIGNMENT in MapZonesListener.stopListen (line 25)

## Name references

- dependency in MapZonesListener (line 7)
- IBattleSessionProvider in MapZonesListener (line 7)
- self in MapZonesListener.startListen (line 10)
- mapZones in MapZonesListener.startListen (line 11)
- mapZones in MapZonesListener.startListen (line 12)
- self in MapZonesListener.startListen (line 12)
- mapZones in MapZonesListener.startListen (line 13)
- self in MapZonesListener.startListen (line 13)
- mapZones in MapZonesListener.startListen (line 14)
- self in MapZonesListener.startListen (line 14)
- mapZones in MapZonesListener.startListen (line 15)
- self in MapZonesListener.startListen (line 15)
- mapZones in MapZonesListener.startListen (line 16)
- self in MapZonesListener.startListen (line 16)
- self in MapZonesListener.stopListen (line 19)
- mapZones in MapZonesListener.stopListen (line 20)
- mapZones in MapZonesListener.stopListen (line 21)
- self in MapZonesListener.stopListen (line 21)
- mapZones in MapZonesListener.stopListen (line 22)
- self in MapZonesListener.stopListen (line 22)
- mapZones in MapZonesListener.stopListen (line 23)
- self in MapZonesListener.stopListen (line 23)
- mapZones in MapZonesListener.stopListen (line 24)
- self in MapZonesListener.stopListen (line 24)
- mapZones in MapZonesListener.stopListen (line 25)
- self in MapZonesListener.stopListen (line 25)
