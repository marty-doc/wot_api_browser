# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/VehicleSelectorPopupMeta.pyc
- Source type: loose
- Package: 
- SHA-1: 4b70dbf007b0d100808fbbd47ed88eeff759cb5a
- Status: **BYTECODE_DECOMPILED**
- Module: VehicleSelectorPopupMeta

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleSelectorPopupMeta — class (line 4)
  - Bases: AbstractWindowView
- VehicleSelectorPopupMeta.onFiltersUpdate — method (line 6)
  - Arguments: self; nation; vehicleType; isMain; level; compatibleOnly
- VehicleSelectorPopupMeta.onSelectVehicles — method (line 9)
  - Arguments: self; items
- VehicleSelectorPopupMeta.as_setFiltersDataS — method (line 12)
  - Arguments: self; data
- VehicleSelectorPopupMeta.as_setListDataS — method (line 16)
  - Arguments: self; listData; selectedItems
- VehicleSelectorPopupMeta.as_setListRendererS — method (line 20)
  - Arguments: self; listRenderer
- VehicleSelectorPopupMeta.as_setListModeS — method (line 24)
  - Arguments: self; isMultipleSelect
- VehicleSelectorPopupMeta.as_setTextsS — method (line 28)
  - Arguments: self; titleText; infoText; selectButtonLabel; cancelButtonLabel

## Imports and inheritance

- VehicleSelectorPopupMeta -> gui.Scaleform.framework.entities.abstract.AbstractWindowView (IMPORTS, line 2)
- VehicleSelectorPopupMeta.VehicleSelectorPopupMeta -> AbstractWindowView (INHERITS, line 4)

## Function and method calls

- VehicleSelectorPopupMeta.onFiltersUpdate -> self._printOverrideError (line 7)
- VehicleSelectorPopupMeta.onSelectVehicles -> self._printOverrideError (line 10)
- VehicleSelectorPopupMeta.as_setFiltersDataS -> self._isDAAPIInited (line 13)
- VehicleSelectorPopupMeta.as_setFiltersDataS -> self.flashObject.as_setFiltersData (line 14)
- VehicleSelectorPopupMeta.as_setListDataS -> self._isDAAPIInited (line 17)
- VehicleSelectorPopupMeta.as_setListDataS -> self.flashObject.as_setListData (line 18)
- VehicleSelectorPopupMeta.as_setListRendererS -> self._isDAAPIInited (line 21)
- VehicleSelectorPopupMeta.as_setListRendererS -> self.flashObject.as_setListRenderer (line 22)
- VehicleSelectorPopupMeta.as_setListModeS -> self._isDAAPIInited (line 25)
- VehicleSelectorPopupMeta.as_setListModeS -> self.flashObject.as_setListMode (line 26)
- VehicleSelectorPopupMeta.as_setTextsS -> self._isDAAPIInited (line 29)
- VehicleSelectorPopupMeta.as_setTextsS -> self.flashObject.as_setTexts (line 30)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setFiltersData [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setListData [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_setListRenderer [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_setListMode [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)
- self._isDAAPIInited [LOAD] (line 29)
- self.flashObject.as_setTexts [LOAD] (line 30)
- self.flashObject [LOAD] (line 30)

## Control flow and exception handling

- IF in VehicleSelectorPopupMeta.as_setFiltersDataS (line 13)
- RETURN in VehicleSelectorPopupMeta.as_setFiltersDataS (line 14)
- IF in VehicleSelectorPopupMeta.as_setListDataS (line 17)
- RETURN in VehicleSelectorPopupMeta.as_setListDataS (line 18)
- IF in VehicleSelectorPopupMeta.as_setListRendererS (line 21)
- RETURN in VehicleSelectorPopupMeta.as_setListRendererS (line 22)
- IF in VehicleSelectorPopupMeta.as_setListModeS (line 25)
- RETURN in VehicleSelectorPopupMeta.as_setListModeS (line 26)
- IF in VehicleSelectorPopupMeta.as_setTextsS (line 29)
- RETURN in VehicleSelectorPopupMeta.as_setTextsS (line 30)

## Name references

- self in VehicleSelectorPopupMeta.onFiltersUpdate (line 7)
- self in VehicleSelectorPopupMeta.onSelectVehicles (line 10)
- self in VehicleSelectorPopupMeta.as_setFiltersDataS (line 13)
- self in VehicleSelectorPopupMeta.as_setFiltersDataS (line 14)
- data in VehicleSelectorPopupMeta.as_setFiltersDataS (line 14)
- self in VehicleSelectorPopupMeta.as_setListDataS (line 17)
- self in VehicleSelectorPopupMeta.as_setListDataS (line 18)
- listData in VehicleSelectorPopupMeta.as_setListDataS (line 18)
- selectedItems in VehicleSelectorPopupMeta.as_setListDataS (line 18)
- self in VehicleSelectorPopupMeta.as_setListRendererS (line 21)
- self in VehicleSelectorPopupMeta.as_setListRendererS (line 22)
- listRenderer in VehicleSelectorPopupMeta.as_setListRendererS (line 22)
- self in VehicleSelectorPopupMeta.as_setListModeS (line 25)
- self in VehicleSelectorPopupMeta.as_setListModeS (line 26)
- isMultipleSelect in VehicleSelectorPopupMeta.as_setListModeS (line 26)
- self in VehicleSelectorPopupMeta.as_setTextsS (line 29)
- self in VehicleSelectorPopupMeta.as_setTextsS (line 30)
- titleText in VehicleSelectorPopupMeta.as_setTextsS (line 30)
- infoText in VehicleSelectorPopupMeta.as_setTextsS (line 30)
- selectButtonLabel in VehicleSelectorPopupMeta.as_setTextsS (line 30)
- cancelButtonLabel in VehicleSelectorPopupMeta.as_setTextsS (line 30)
