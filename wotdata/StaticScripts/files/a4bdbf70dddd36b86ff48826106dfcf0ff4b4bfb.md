# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/StagedJetBoostersWidgetMeta.py
- Source type: loose
- Package: 
- SHA-1: 8e411d27ee11a039a707bf0a87ac548d9ec41910
- Status: **SOURCE_PARSED**
- Module: StagedJetBoostersWidgetMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- StagedJetBoostersWidgetMeta — class (line 4)
  - Bases: VehicleMechanicWidget
- StagedJetBoostersWidgetMeta.as_setCountS — method (line 6)
  - Arguments: self; count
- StagedJetBoostersWidgetMeta.as_setProgressS — method (line 10)
  - Arguments: self; progress
- StagedJetBoostersWidgetMeta.as_updateLayoutS — method (line 14)
  - Arguments: self; x; y
- StagedJetBoostersWidgetMeta.as_setMovementInfoS — method (line 18)
  - Arguments: self; direction

## Imports and inheritance

- StagedJetBoostersWidgetMeta -> gui.Scaleform.daapi.view.battle.shared.vehicle_mechanics.mechanic_widgets.vehicle_mechanic_widget (IMPORTS, line 2)
- StagedJetBoostersWidgetMeta.StagedJetBoostersWidgetMeta -> VehicleMechanicWidget (INHERITS, line 4)

## Function and method calls

- StagedJetBoostersWidgetMeta.as_setCountS -> self._isDAAPIInited (line 7)
- StagedJetBoostersWidgetMeta.as_setCountS -> self.flashObject.as_setCount (line 8)
- StagedJetBoostersWidgetMeta.as_setProgressS -> self._isDAAPIInited (line 11)
- StagedJetBoostersWidgetMeta.as_setProgressS -> self.flashObject.as_setProgress (line 12)
- StagedJetBoostersWidgetMeta.as_updateLayoutS -> self._isDAAPIInited (line 15)
- StagedJetBoostersWidgetMeta.as_updateLayoutS -> self.flashObject.as_updateLayout (line 16)
- StagedJetBoostersWidgetMeta.as_setMovementInfoS -> self._isDAAPIInited (line 19)
- StagedJetBoostersWidgetMeta.as_setMovementInfoS -> self.flashObject.as_setMovementInfo (line 20)

## Attribute access

- self._isDAAPIInited [LOAD] (line 7)
- self.flashObject.as_setCount [LOAD] (line 8)
- self.flashObject [LOAD] (line 8)
- self._isDAAPIInited [LOAD] (line 11)
- self.flashObject.as_setProgress [LOAD] (line 12)
- self.flashObject [LOAD] (line 12)
- self._isDAAPIInited [LOAD] (line 15)
- self.flashObject.as_updateLayout [LOAD] (line 16)
- self.flashObject [LOAD] (line 16)
- self._isDAAPIInited [LOAD] (line 19)
- self.flashObject.as_setMovementInfo [LOAD] (line 20)
- self.flashObject [LOAD] (line 20)

## Control flow and exception handling

- IF in StagedJetBoostersWidgetMeta.as_setCountS (line 7)
- RETURN in StagedJetBoostersWidgetMeta.as_setCountS (line 8)
- IF in StagedJetBoostersWidgetMeta.as_setProgressS (line 11)
- RETURN in StagedJetBoostersWidgetMeta.as_setProgressS (line 12)
- IF in StagedJetBoostersWidgetMeta.as_updateLayoutS (line 15)
- RETURN in StagedJetBoostersWidgetMeta.as_updateLayoutS (line 16)
- IF in StagedJetBoostersWidgetMeta.as_setMovementInfoS (line 19)
- RETURN in StagedJetBoostersWidgetMeta.as_setMovementInfoS (line 20)

## Name references

- self in StagedJetBoostersWidgetMeta.as_setCountS (line 7)
- self in StagedJetBoostersWidgetMeta.as_setCountS (line 8)
- count in StagedJetBoostersWidgetMeta.as_setCountS (line 8)
- self in StagedJetBoostersWidgetMeta.as_setProgressS (line 11)
- self in StagedJetBoostersWidgetMeta.as_setProgressS (line 12)
- progress in StagedJetBoostersWidgetMeta.as_setProgressS (line 12)
- self in StagedJetBoostersWidgetMeta.as_updateLayoutS (line 15)
- self in StagedJetBoostersWidgetMeta.as_updateLayoutS (line 16)
- x in StagedJetBoostersWidgetMeta.as_updateLayoutS (line 16)
- y in StagedJetBoostersWidgetMeta.as_updateLayoutS (line 16)
- self in StagedJetBoostersWidgetMeta.as_setMovementInfoS (line 19)
- self in StagedJetBoostersWidgetMeta.as_setMovementInfoS (line 20)
- direction in StagedJetBoostersWidgetMeta.as_setMovementInfoS (line 20)
