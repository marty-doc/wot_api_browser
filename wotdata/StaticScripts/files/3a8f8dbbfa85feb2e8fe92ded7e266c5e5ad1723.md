# Static script analysis

- Source: scripts/client/gui/shared/gui_items/dossier/achievements/abstract/class_progress.pyc
- Source type: loose
- Package: 
- SHA-1: 930bea236bd08b5c2b19a9adafc9e96ff888573e
- Status: **BYTECODE_DECOMPILED**
- Module: class_progress

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ClassProgressAchievement — class (line 8)
  - Bases: SimpleProgressAchievement
- ClassProgressAchievement.__slots__ — assignment (line 9)
- ClassProgressAchievement.MIN_LVL — assignment (line 10)
- ClassProgressAchievement.NO_LVL — assignment (line 11)
- ClassProgressAchievement.__init__ — method (line 13)
  - Arguments: self; name; block; dossier; value
  - Defaults: Name(id='None', ctx=Load())
- ClassProgressAchievement.getUserName — method (line 21)
  - Arguments: self
- ClassProgressAchievement.getValue — method (line 24)
  - Arguments: self
- ClassProgressAchievement.getI18nValue — method (line 27)
  - Arguments: self
- ClassProgressAchievement.getProgressValue — method (line 30)
  - Arguments: self
- ClassProgressAchievement.isInNear — method (line 37)
  - Arguments: self
- ClassProgressAchievement.getNotificationInfo — method (line 40)
  - Arguments: self
- ClassProgressAchievement.getNotificationInfo.notificationKey — assignment (line 41)
- ClassProgressAchievement.getIconName — method (line 46)
  - Arguments: self
- ClassProgressAchievement._getUserNameCtx — method (line 49)
  - Arguments: self
- ClassProgressAchievement._readLevelUpTotalValue — method (line 52)
  - Arguments: self; dossier
- ClassProgressAchievement._readLevelUpTotalValue.progressValue — assignment (line 55)
- ClassProgressAchievement._readLevelUpTotalValue.medalCfg — assignment (line 56)
- ClassProgressAchievement._readLevelUpTotalValue.maxMedalClass — assignment (line 57)
- ClassProgressAchievement._readLevelUpTotalValue.nextMedalClass — assignment (line 58)
- ClassProgressAchievement._readLevelUpTotalValue.nextMedalClassIndex — assignment (line 59)
- ClassProgressAchievement._readLevelUpValue — method (line 66)
  - Arguments: self; dossier
- ClassProgressAchievement._readCurrentProgressValue — method (line 71)
  - Arguments: self; dossier

## Imports and inheritance

- class_progress -> __future__ (IMPORTS, line 2)
- class_progress -> gui.impl (IMPORTS, line 3)
- class_progress -> gui.shared.gui_items.dossier.achievements.abstract.simple_progress (IMPORTS, line 4)
- class_progress -> helpers (IMPORTS, line 5)
- class_progress -> dossiers2.custom.config (IMPORTS, line 6)
- class_progress.ClassProgressAchievement -> SimpleProgressAchievement (INHERITS, line 8)

## Function and method calls

- ClassProgressAchievement.__init__ -> self._readCurrentProgressValue (line 15)
- ClassProgressAchievement.__init__ -> super().__init__ (line 18)
- ClassProgressAchievement.__init__ -> super (line 18)
- ClassProgressAchievement.getUserName -> super().getUserName (line 22)
- ClassProgressAchievement.getUserName -> super (line 22)
- ClassProgressAchievement.getUserName -> self._getUserNameCtx (line 22)
- ClassProgressAchievement.getI18nValue -> backport.getIntegralFormat (line 28)
- ClassProgressAchievement.getProgressValue -> float (line 35)
- ClassProgressAchievement.getProgressValue -> float (line 35)
- ClassProgressAchievement.isInNear -> self.getProgressValue (line 38)
- ClassProgressAchievement.getNotificationInfo -> self._getActualName (line 41)
- ClassProgressAchievement.getNotificationInfo -> i18n.doesTextExist (line 42)
- ClassProgressAchievement.getNotificationInfo -> i18n.makeString (line 43)
- ClassProgressAchievement._getUserNameCtx -> i18n.makeString (line 50)
- ClassProgressAchievement._readLevelUpTotalValue -> len (line 57)
- ClassProgressAchievement._readLevelUpValue -> max (line 69)
- ClassProgressAchievement._readLevelUpValue -> float (line 69)
- ClassProgressAchievement._readLevelUpValue -> float (line 69)

## Attribute access

- self._currentProgressValue [STORE] (line 15)
- self._readCurrentProgressValue [LOAD] (line 15)
- self._currentProgressValue [STORE] (line 17)
- super().__init__ [LOAD] (line 18)
- super().getUserName [LOAD] (line 22)
- self._getUserNameCtx [LOAD] (line 22)
- self._value [LOAD] (line 25)
- self.NO_LVL [LOAD] (line 25)
- backport.getIntegralFormat [LOAD] (line 28)
- self._value [LOAD] (line 28)
- self._progressValue [LOAD] (line 31)
- self._lvlUpTotalValue [LOAD] (line 33)
- self._lvlUpValue [LOAD] (line 35)
- self._lvlUpTotalValue [LOAD] (line 35)
- self.getProgressValue [LOAD] (line 38)
- self._lvlUpValue [LOAD] (line 38)
- self._getActualName [LOAD] (line 41)
- self._value [LOAD] (line 41)
- i18n.doesTextExist [LOAD] (line 42)
- i18n.makeString [LOAD] (line 43)
- self._name [LOAD] (line 47)
- self._value [LOAD] (line 47)
- self.MIN_LVL [LOAD] (line 47)
- i18n.makeString [LOAD] (line 50)
- self._value [LOAD] (line 50)
- self.MIN_LVL [LOAD] (line 50)
- self._name [LOAD] (line 53)
- self._progressValue [LOAD] (line 55)
- self.NO_LVL [LOAD] (line 55)
- self._name [LOAD] (line 56)
- self._progressValue [LOAD] (line 67)
- self._lvlUpTotalValue [LOAD] (line 69)
- self._currentProgressValue [LOAD] (line 69)

## Control flow and exception handling

- IF in ClassProgressAchievement.__init__ (line 14)
- ATTRIBUTE_ASSIGNMENT in ClassProgressAchievement.__init__ (line 15)
- ATTRIBUTE_ASSIGNMENT in ClassProgressAchievement.__init__ (line 17)
- RETURN in ClassProgressAchievement.__init__ (line 19)
- RETURN in ClassProgressAchievement.getUserName (line 22)
- RETURN in ClassProgressAchievement.getValue (line 25)
- RETURN in ClassProgressAchievement.getI18nValue (line 28)
- IF in ClassProgressAchievement.getProgressValue (line 31)
- RETURN in ClassProgressAchievement.getProgressValue (line 32)
- IF in ClassProgressAchievement.getProgressValue (line 33)
- RETURN in ClassProgressAchievement.getProgressValue (line 34)
- RETURN in ClassProgressAchievement.getProgressValue (line 35)
- RETURN in ClassProgressAchievement.isInNear (line 38)
- IF in ClassProgressAchievement.getNotificationInfo (line 42)
- RETURN in ClassProgressAchievement.getNotificationInfo (line 43)
- RETURN in ClassProgressAchievement.getNotificationInfo (line 44)
- RETURN in ClassProgressAchievement.getIconName (line 47)
- RETURN in ClassProgressAchievement._getUserNameCtx (line 50)
- IF in ClassProgressAchievement._readLevelUpTotalValue (line 53)
- RETURN in ClassProgressAchievement._readLevelUpTotalValue (line 54)
- IF in ClassProgressAchievement._readLevelUpTotalValue (line 60)
- RETURN in ClassProgressAchievement._readLevelUpTotalValue (line 61)
- IF in ClassProgressAchievement._readLevelUpTotalValue (line 62)
- RETURN in ClassProgressAchievement._readLevelUpTotalValue (line 63)
- RETURN in ClassProgressAchievement._readLevelUpTotalValue (line 64)
- IF in ClassProgressAchievement._readLevelUpValue (line 67)
- RETURN in ClassProgressAchievement._readLevelUpValue (line 68)
- RETURN in ClassProgressAchievement._readLevelUpValue (line 69)
- RETURN in ClassProgressAchievement._readCurrentProgressValue (line 72)

## Name references

- dossier in ClassProgressAchievement.__init__ (line 14)
- None in ClassProgressAchievement.__init__ (line 14)
- self in ClassProgressAchievement.__init__ (line 15)
- self in ClassProgressAchievement.__init__ (line 15)
- dossier in ClassProgressAchievement.__init__ (line 15)
- self in ClassProgressAchievement.__init__ (line 17)
- super in ClassProgressAchievement.__init__ (line 18)
- ClassProgressAchievement in ClassProgressAchievement.__init__ (line 18)
- self in ClassProgressAchievement.__init__ (line 18)
- name in ClassProgressAchievement.__init__ (line 18)
- block in ClassProgressAchievement.__init__ (line 18)
- dossier in ClassProgressAchievement.__init__ (line 18)
- value in ClassProgressAchievement.__init__ (line 18)
- super in ClassProgressAchievement.getUserName (line 22)
- ClassProgressAchievement in ClassProgressAchievement.getUserName (line 22)
- self in ClassProgressAchievement.getUserName (line 22)
- self in ClassProgressAchievement.getUserName (line 22)
- self in ClassProgressAchievement.getValue (line 25)
- self in ClassProgressAchievement.getValue (line 25)
- backport in ClassProgressAchievement.getI18nValue (line 28)
- self in ClassProgressAchievement.getI18nValue (line 28)
- self in ClassProgressAchievement.getProgressValue (line 31)
- self in ClassProgressAchievement.getProgressValue (line 33)
- float in ClassProgressAchievement.getProgressValue (line 35)
- self in ClassProgressAchievement.getProgressValue (line 35)
- float in ClassProgressAchievement.getProgressValue (line 35)
- self in ClassProgressAchievement.getProgressValue (line 35)
- self in ClassProgressAchievement.isInNear (line 38)
- self in ClassProgressAchievement.isInNear (line 38)
- self in ClassProgressAchievement.getNotificationInfo (line 41)
- self in ClassProgressAchievement.getNotificationInfo (line 41)
- i18n in ClassProgressAchievement.getNotificationInfo (line 42)
- notificationKey in ClassProgressAchievement.getNotificationInfo (line 42)
- i18n in ClassProgressAchievement.getNotificationInfo (line 43)
- notificationKey in ClassProgressAchievement.getNotificationInfo (line 43)
- self in ClassProgressAchievement.getIconName (line 47)
- self in ClassProgressAchievement.getIconName (line 47)
- self in ClassProgressAchievement.getIconName (line 47)
- i18n in ClassProgressAchievement._getUserNameCtx (line 50)
- self in ClassProgressAchievement._getUserNameCtx (line 50)
- self in ClassProgressAchievement._getUserNameCtx (line 50)
- self in ClassProgressAchievement._readLevelUpTotalValue (line 53)
- RECORD_CONFIGS in ClassProgressAchievement._readLevelUpTotalValue (line 53)
- self in ClassProgressAchievement._readLevelUpTotalValue (line 55)
- self in ClassProgressAchievement._readLevelUpTotalValue (line 55)
- RECORD_CONFIGS in ClassProgressAchievement._readLevelUpTotalValue (line 56)
- self in ClassProgressAchievement._readLevelUpTotalValue (line 56)
- len in ClassProgressAchievement._readLevelUpTotalValue (line 57)
- medalCfg in ClassProgressAchievement._readLevelUpTotalValue (line 57)
- progressValue in ClassProgressAchievement._readLevelUpTotalValue (line 58)
- maxMedalClass in ClassProgressAchievement._readLevelUpTotalValue (line 59)
- nextMedalClass in ClassProgressAchievement._readLevelUpTotalValue (line 59)
- nextMedalClass in ClassProgressAchievement._readLevelUpTotalValue (line 60)
- nextMedalClass in ClassProgressAchievement._readLevelUpTotalValue (line 62)
- maxMedalClass in ClassProgressAchievement._readLevelUpTotalValue (line 62)
- medalCfg in ClassProgressAchievement._readLevelUpTotalValue (line 63)
- nextMedalClassIndex in ClassProgressAchievement._readLevelUpTotalValue (line 63)
- self in ClassProgressAchievement._readLevelUpValue (line 67)
- max in ClassProgressAchievement._readLevelUpValue (line 69)
- float in ClassProgressAchievement._readLevelUpValue (line 69)
- self in ClassProgressAchievement._readLevelUpValue (line 69)
- float in ClassProgressAchievement._readLevelUpValue (line 69)
- self in ClassProgressAchievement._readLevelUpValue (line 69)
