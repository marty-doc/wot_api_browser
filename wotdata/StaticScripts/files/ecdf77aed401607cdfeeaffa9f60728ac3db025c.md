# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/VehicleBasePreviewMeta.py
- Source type: loose
- Package: 
- SHA-1: c090dd79bd44b24ece9608a203dff8280adc8d21
- Status: **SOURCE_PARSED**
- Module: VehicleBasePreviewMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- VehicleBasePreviewMeta — class (line 4)
  - Bases: View
- VehicleBasePreviewMeta.onBackClick — method (line 6)
  - Arguments: self
- VehicleBasePreviewMeta.onOpenInfoTab — method (line 9)
  - Arguments: self; index
- VehicleBasePreviewMeta.as_setDataS — method (line 12)
  - Arguments: self; data
- VehicleBasePreviewMeta.as_setAdditionalInfoS — method (line 16)
  - Arguments: self; info
- VehicleBasePreviewMeta.as_show3DSceneTooltipS — method (line 20)
  - Arguments: self; id; args
- VehicleBasePreviewMeta.as_hide3DSceneTooltipS — method (line 24)
  - Arguments: self
- VehicleBasePreviewMeta.as_setTopPanelS — method (line 28)
  - Arguments: self; linkage
- VehicleBasePreviewMeta.as_setBottomPanelS — method (line 32)
  - Arguments: self; linkage

## Imports and inheritance

- VehicleBasePreviewMeta -> gui.Scaleform.framework.entities.View (IMPORTS, line 2)
- VehicleBasePreviewMeta.VehicleBasePreviewMeta -> View (INHERITS, line 4)

## Function and method calls

- VehicleBasePreviewMeta.onBackClick -> self._printOverrideError (line 7)
- VehicleBasePreviewMeta.onOpenInfoTab -> self._printOverrideError (line 10)
- VehicleBasePreviewMeta.as_setDataS -> self._isDAAPIInited (line 13)
- VehicleBasePreviewMeta.as_setDataS -> self.flashObject.as_setData (line 14)
- VehicleBasePreviewMeta.as_setAdditionalInfoS -> self._isDAAPIInited (line 17)
- VehicleBasePreviewMeta.as_setAdditionalInfoS -> self.flashObject.as_setAdditionalInfo (line 18)
- VehicleBasePreviewMeta.as_show3DSceneTooltipS -> self._isDAAPIInited (line 21)
- VehicleBasePreviewMeta.as_show3DSceneTooltipS -> self.flashObject.as_show3DSceneTooltip (line 22)
- VehicleBasePreviewMeta.as_hide3DSceneTooltipS -> self._isDAAPIInited (line 25)
- VehicleBasePreviewMeta.as_hide3DSceneTooltipS -> self.flashObject.as_hide3DSceneTooltip (line 26)
- VehicleBasePreviewMeta.as_setTopPanelS -> self._isDAAPIInited (line 29)
- VehicleBasePreviewMeta.as_setTopPanelS -> self.flashObject.as_setTopPanel (line 30)
- VehicleBasePreviewMeta.as_setBottomPanelS -> self._isDAAPIInited (line 33)
- VehicleBasePreviewMeta.as_setBottomPanelS -> self.flashObject.as_setBottomPanel (line 34)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setData [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setAdditionalInfo [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_show3DSceneTooltip [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_hide3DSceneTooltip [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)
- self._isDAAPIInited [LOAD] (line 29)
- self.flashObject.as_setTopPanel [LOAD] (line 30)
- self.flashObject [LOAD] (line 30)
- self._isDAAPIInited [LOAD] (line 33)
- self.flashObject.as_setBottomPanel [LOAD] (line 34)
- self.flashObject [LOAD] (line 34)

## Control flow and exception handling

- IF in VehicleBasePreviewMeta.as_setDataS (line 13)
- RETURN in VehicleBasePreviewMeta.as_setDataS (line 14)
- IF in VehicleBasePreviewMeta.as_setAdditionalInfoS (line 17)
- RETURN in VehicleBasePreviewMeta.as_setAdditionalInfoS (line 18)
- IF in VehicleBasePreviewMeta.as_show3DSceneTooltipS (line 21)
- RETURN in VehicleBasePreviewMeta.as_show3DSceneTooltipS (line 22)
- IF in VehicleBasePreviewMeta.as_hide3DSceneTooltipS (line 25)
- RETURN in VehicleBasePreviewMeta.as_hide3DSceneTooltipS (line 26)
- IF in VehicleBasePreviewMeta.as_setTopPanelS (line 29)
- RETURN in VehicleBasePreviewMeta.as_setTopPanelS (line 30)
- IF in VehicleBasePreviewMeta.as_setBottomPanelS (line 33)
- RETURN in VehicleBasePreviewMeta.as_setBottomPanelS (line 34)

## Name references

- self in VehicleBasePreviewMeta.onBackClick (line 7)
- self in VehicleBasePreviewMeta.onOpenInfoTab (line 10)
- self in VehicleBasePreviewMeta.as_setDataS (line 13)
- self in VehicleBasePreviewMeta.as_setDataS (line 14)
- data in VehicleBasePreviewMeta.as_setDataS (line 14)
- self in VehicleBasePreviewMeta.as_setAdditionalInfoS (line 17)
- self in VehicleBasePreviewMeta.as_setAdditionalInfoS (line 18)
- info in VehicleBasePreviewMeta.as_setAdditionalInfoS (line 18)
- self in VehicleBasePreviewMeta.as_show3DSceneTooltipS (line 21)
- self in VehicleBasePreviewMeta.as_show3DSceneTooltipS (line 22)
- id in VehicleBasePreviewMeta.as_show3DSceneTooltipS (line 22)
- args in VehicleBasePreviewMeta.as_show3DSceneTooltipS (line 22)
- self in VehicleBasePreviewMeta.as_hide3DSceneTooltipS (line 25)
- self in VehicleBasePreviewMeta.as_hide3DSceneTooltipS (line 26)
- self in VehicleBasePreviewMeta.as_setTopPanelS (line 29)
- self in VehicleBasePreviewMeta.as_setTopPanelS (line 30)
- linkage in VehicleBasePreviewMeta.as_setTopPanelS (line 30)
- self in VehicleBasePreviewMeta.as_setBottomPanelS (line 33)
- self in VehicleBasePreviewMeta.as_setBottomPanelS (line 34)
- linkage in VehicleBasePreviewMeta.as_setBottomPanelS (line 34)
