# Static script analysis

- Source: scripts/client/gui/shared/gui_items/dossier/achievements/mark_of_mastery.pyc
- Source type: loose
- Package: 
- SHA-1: 812107df634374c734cec1032b89b8fd3c4dc29b
- Status: **BYTECODE_DECOMPILED**
- Module: mark_of_mastery

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- MASTERY_IS_NOT_ACHIEVED — assignment (line 7)
- isMarkOfMasteryAchieved — function (line 9)
  - Arguments: markOfMasterVal
- MarkOfMasteryAchievement — class (line 13)
  - Bases: ClassProgressAchievement
- MarkOfMasteryAchievement.__slots__ — assignment (line 14)
- MarkOfMasteryAchievement.MARK_OF_MASTERY — class (line 16)
  - Bases: CONST_CONTAINER
- MarkOfMasteryAchievement.MARK_OF_MASTERY.MASTER — assignment (line 17)
- MarkOfMasteryAchievement.MARK_OF_MASTERY.STEP_1 — assignment (line 18)
- MarkOfMasteryAchievement.MARK_OF_MASTERY.STEP_2 — assignment (line 19)
- MarkOfMasteryAchievement.MARK_OF_MASTERY.STEP_3 — assignment (line 20)
- MarkOfMasteryAchievement.__init__ — method (line 22)
  - Arguments: self; dossier; value
  - Defaults: Name(id='None', ctx=Load())
- MarkOfMasteryAchievement.getMarkOfMastery — method (line 28)
  - Arguments: self
- MarkOfMasteryAchievement.getPrevMarkOfMastery — method (line 31)
  - Arguments: self
- MarkOfMasteryAchievement.setPrevMarkOfMastery — method (line 34)
  - Arguments: self; prevMarkOfMastery
- MarkOfMasteryAchievement.getCompDescr — method (line 37)
  - Arguments: self
- MarkOfMasteryAchievement.setCompDescr — method (line 40)
  - Arguments: self; compDescr
- MarkOfMasteryAchievement.getIconName — method (line 43)
  - Arguments: self
- MarkOfMasteryAchievement._getUserNameCtx — method (line 48)
  - Arguments: self

## Imports and inheritance

- mark_of_mastery -> __future__ (IMPORTS, line 2)
- mark_of_mastery -> dossiers2.ui.achievements (IMPORTS, line 3)
- mark_of_mastery -> gui.shared.gui_items.dossier.achievements.abstract (IMPORTS, line 4)
- mark_of_mastery -> helpers (IMPORTS, line 5)
- mark_of_mastery -> shared_utils (IMPORTS, line 6)
- mark_of_mastery.MarkOfMasteryAchievement -> ClassProgressAchievement (INHERITS, line 13)
- mark_of_mastery.MarkOfMasteryAchievement.MARK_OF_MASTERY -> CONST_CONTAINER (INHERITS, line 16)

## Function and method calls

- MarkOfMasteryAchievement.__init__ -> super().__init__ (line 23)
- MarkOfMasteryAchievement.__init__ -> super (line 23)
- MarkOfMasteryAchievement._getUserNameCtx -> i18n.makeString (line 49)

## Attribute access

- super().__init__ [LOAD] (line 23)
- _AB.TOTAL [LOAD] (line 23)
- self.__prevMarkOfMastery [STORE] (line 24)
- self.MIN_LVL [LOAD] (line 24)
- self.__compDescr [STORE] (line 25)
- self._value [LOAD] (line 29)
- self.__prevMarkOfMastery [LOAD] (line 32)
- self.__prevMarkOfMastery [STORE] (line 35)
- self.__compDescr [LOAD] (line 38)
- self.__compDescr [STORE] (line 41)
- self.__prevMarkOfMastery [LOAD] (line 44)
- self._value [LOAD] (line 44)
- self._value [LOAD] (line 45)
- self.MIN_LVL [LOAD] (line 45)
- self._value [LOAD] (line 46)
- self.MIN_LVL [LOAD] (line 46)
- i18n.makeString [LOAD] (line 49)
- self._value [LOAD] (line 49)
- self.MIN_LVL [LOAD] (line 49)

## Control flow and exception handling

- RETURN in isMarkOfMasteryAchieved (line 10)
- ATTRIBUTE_ASSIGNMENT in MarkOfMasteryAchievement.__init__ (line 24)
- ATTRIBUTE_ASSIGNMENT in MarkOfMasteryAchievement.__init__ (line 25)
- RETURN in MarkOfMasteryAchievement.__init__ (line 26)
- RETURN in MarkOfMasteryAchievement.getMarkOfMastery (line 29)
- RETURN in MarkOfMasteryAchievement.getPrevMarkOfMastery (line 32)
- ATTRIBUTE_ASSIGNMENT in MarkOfMasteryAchievement.setPrevMarkOfMastery (line 35)
- RETURN in MarkOfMasteryAchievement.getCompDescr (line 38)
- ATTRIBUTE_ASSIGNMENT in MarkOfMasteryAchievement.setCompDescr (line 41)
- IF in MarkOfMasteryAchievement.getIconName (line 44)
- RETURN in MarkOfMasteryAchievement.getIconName (line 45)
- RETURN in MarkOfMasteryAchievement.getIconName (line 46)
- RETURN in MarkOfMasteryAchievement._getUserNameCtx (line 49)

## Name references

- markOfMasterVal in isMarkOfMasteryAchieved (line 10)
- MASTERY_IS_NOT_ACHIEVED in isMarkOfMasteryAchieved (line 10)
- super in MarkOfMasteryAchievement.__init__ (line 23)
- MarkOfMasteryAchievement in MarkOfMasteryAchievement.__init__ (line 23)
- self in MarkOfMasteryAchievement.__init__ (line 23)
- MARK_OF_MASTERY in MarkOfMasteryAchievement.__init__ (line 23)
- _AB in MarkOfMasteryAchievement.__init__ (line 23)
- dossier in MarkOfMasteryAchievement.__init__ (line 23)
- value in MarkOfMasteryAchievement.__init__ (line 23)
- self in MarkOfMasteryAchievement.__init__ (line 24)
- self in MarkOfMasteryAchievement.__init__ (line 24)
- self in MarkOfMasteryAchievement.__init__ (line 25)
- None in MarkOfMasteryAchievement.__init__ (line 25)
- self in MarkOfMasteryAchievement.getMarkOfMastery (line 29)
- self in MarkOfMasteryAchievement.getPrevMarkOfMastery (line 32)
- self in MarkOfMasteryAchievement.setPrevMarkOfMastery (line 35)
- prevMarkOfMastery in MarkOfMasteryAchievement.setPrevMarkOfMastery (line 35)
- self in MarkOfMasteryAchievement.getCompDescr (line 38)
- self in MarkOfMasteryAchievement.setCompDescr (line 41)
- compDescr in MarkOfMasteryAchievement.setCompDescr (line 41)
- self in MarkOfMasteryAchievement.getIconName (line 44)
- self in MarkOfMasteryAchievement.getIconName (line 44)
- self in MarkOfMasteryAchievement.getIconName (line 45)
- self in MarkOfMasteryAchievement.getIconName (line 45)
- self in MarkOfMasteryAchievement.getIconName (line 46)
- self in MarkOfMasteryAchievement.getIconName (line 46)
- i18n in MarkOfMasteryAchievement._getUserNameCtx (line 49)
- self in MarkOfMasteryAchievement._getUserNameCtx (line 49)
- self in MarkOfMasteryAchievement._getUserNameCtx (line 49)
