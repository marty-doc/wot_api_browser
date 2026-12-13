# Static script analysis

- Source: scripts/client/gui/Scaleform/daapi/view/meta/PersonalMissionsOperationAwardsScreenMeta.py
- Source type: loose
- Package: 
- SHA-1: dafc9eb562645ec144e67aff8db2c26b90cf3821
- Status: **SOURCE_PARSED**
- Module: PersonalMissionsOperationAwardsScreenMeta

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PersonalMissionsOperationAwardsScreenMeta — class (line 4)
  - Bases: View
- PersonalMissionsOperationAwardsScreenMeta.onCloseWindow — method (line 6)
  - Arguments: self
- PersonalMissionsOperationAwardsScreenMeta.onPlaySound — method (line 9)
  - Arguments: self; soundType
- PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS — method (line 12)
  - Arguments: self; data
- PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS — method (line 16)
  - Arguments: self; awardData
- PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS — method (line 20)
  - Arguments: self; enabled
- PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS — method (line 24)
  - Arguments: self

## Imports and inheritance

- PersonalMissionsOperationAwardsScreenMeta -> gui.Scaleform.framework.entities.View (IMPORTS, line 2)
- PersonalMissionsOperationAwardsScreenMeta.PersonalMissionsOperationAwardsScreenMeta -> View (INHERITS, line 4)

## Function and method calls

- PersonalMissionsOperationAwardsScreenMeta.onCloseWindow -> self._printOverrideError (line 7)
- PersonalMissionsOperationAwardsScreenMeta.onPlaySound -> self._printOverrideError (line 10)
- PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS -> self._isDAAPIInited (line 13)
- PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS -> self.flashObject.as_setInitData (line 14)
- PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS -> self._isDAAPIInited (line 17)
- PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS -> self.flashObject.as_setAwardData (line 18)
- PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS -> self._isDAAPIInited (line 21)
- PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS -> self.flashObject.as_setCloseBtnEnabled (line 22)
- PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS -> self._isDAAPIInited (line 25)
- PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS -> self.flashObject.as_playAwardsAnimation (line 26)

## Attribute access

- self._printOverrideError [LOAD] (line 7)
- self._printOverrideError [LOAD] (line 10)
- self._isDAAPIInited [LOAD] (line 13)
- self.flashObject.as_setInitData [LOAD] (line 14)
- self.flashObject [LOAD] (line 14)
- self._isDAAPIInited [LOAD] (line 17)
- self.flashObject.as_setAwardData [LOAD] (line 18)
- self.flashObject [LOAD] (line 18)
- self._isDAAPIInited [LOAD] (line 21)
- self.flashObject.as_setCloseBtnEnabled [LOAD] (line 22)
- self.flashObject [LOAD] (line 22)
- self._isDAAPIInited [LOAD] (line 25)
- self.flashObject.as_playAwardsAnimation [LOAD] (line 26)
- self.flashObject [LOAD] (line 26)

## Control flow and exception handling

- IF in PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS (line 13)
- RETURN in PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS (line 14)
- IF in PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS (line 17)
- RETURN in PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS (line 18)
- IF in PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS (line 21)
- RETURN in PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS (line 22)
- IF in PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS (line 25)
- RETURN in PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS (line 26)

## Name references

- self in PersonalMissionsOperationAwardsScreenMeta.onCloseWindow (line 7)
- self in PersonalMissionsOperationAwardsScreenMeta.onPlaySound (line 10)
- self in PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS (line 13)
- self in PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS (line 14)
- data in PersonalMissionsOperationAwardsScreenMeta.as_setInitDataS (line 14)
- self in PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS (line 17)
- self in PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS (line 18)
- awardData in PersonalMissionsOperationAwardsScreenMeta.as_setAwardDataS (line 18)
- self in PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS (line 21)
- self in PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS (line 22)
- enabled in PersonalMissionsOperationAwardsScreenMeta.as_setCloseBtnEnabledS (line 22)
- self in PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS (line 25)
- self in PersonalMissionsOperationAwardsScreenMeta.as_playAwardsAnimationS (line 26)
