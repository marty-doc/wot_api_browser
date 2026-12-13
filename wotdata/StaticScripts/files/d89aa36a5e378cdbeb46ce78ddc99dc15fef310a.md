# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/achievement_card_model.py
- Source type: loose
- Package: 
- SHA-1: 077c5bd7250591a797915a5c8b01668820a0c86d
- Status: **SOURCE_PARSED**
- Module: achievement_card_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AchievementCardModel — class (line 4)
  - Bases: DetailsModel
- AchievementCardModel.__slots__ — assignment (line 5)
- AchievementCardModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=26); Num(n=0)
- AchievementCardModel.getIsProgressive — method (line 10)
  - Arguments: self
- AchievementCardModel.setIsProgressive — method (line 13)
  - Arguments: self; value
- AchievementCardModel.getIsSingleStage — method (line 16)
  - Arguments: self
- AchievementCardModel.setIsSingleStage — method (line 19)
  - Arguments: self; value
- AchievementCardModel.getSpecificItemName — method (line 22)
  - Arguments: self
- AchievementCardModel.setSpecificItemName — method (line 25)
  - Arguments: self; value
- AchievementCardModel.getSpecificItemIconName — method (line 28)
  - Arguments: self
- AchievementCardModel.setSpecificItemIconName — method (line 31)
  - Arguments: self; value
- AchievementCardModel.getSpecificItemLevel — method (line 34)
  - Arguments: self
- AchievementCardModel.setSpecificItemLevel — method (line 37)
  - Arguments: self; value
- AchievementCardModel.getSpecificItemId — method (line 40)
  - Arguments: self
- AchievementCardModel.setSpecificItemId — method (line 43)
  - Arguments: self; value
- AchievementCardModel.getNewItemsCount — method (line 46)
  - Arguments: self
- AchievementCardModel.setNewItemsCount — method (line 49)
  - Arguments: self; value
- AchievementCardModel.getIsResearchable — method (line 52)
  - Arguments: self
- AchievementCardModel.setIsResearchable — method (line 55)
  - Arguments: self; value
- AchievementCardModel._initialize — method (line 58)
  - Arguments: self

## Imports and inheritance

- achievement_card_model -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.details_model (IMPORTS, line 2)
- achievement_card_model.AchievementCardModel -> DetailsModel (INHERITS, line 4)

## Function and method calls

- AchievementCardModel.__init__ -> super().__init__ (line 8)
- AchievementCardModel.__init__ -> super (line 8)
- AchievementCardModel.getIsProgressive -> self._getBool (line 11)
- AchievementCardModel.setIsProgressive -> self._setBool (line 14)
- AchievementCardModel.getIsSingleStage -> self._getBool (line 17)
- AchievementCardModel.setIsSingleStage -> self._setBool (line 20)
- AchievementCardModel.getSpecificItemName -> self._getString (line 23)
- AchievementCardModel.setSpecificItemName -> self._setString (line 26)
- AchievementCardModel.getSpecificItemIconName -> self._getString (line 29)
- AchievementCardModel.setSpecificItemIconName -> self._setString (line 32)
- AchievementCardModel.getSpecificItemLevel -> self._getNumber (line 35)
- AchievementCardModel.setSpecificItemLevel -> self._setNumber (line 38)
- AchievementCardModel.getSpecificItemId -> self._getNumber (line 41)
- AchievementCardModel.setSpecificItemId -> self._setNumber (line 44)
- AchievementCardModel.getNewItemsCount -> self._getNumber (line 47)
- AchievementCardModel.setNewItemsCount -> self._setNumber (line 50)
- AchievementCardModel.getIsResearchable -> self._getBool (line 53)
- AchievementCardModel.setIsResearchable -> self._setBool (line 56)
- AchievementCardModel._initialize -> super()._initialize (line 59)
- AchievementCardModel._initialize -> super (line 59)
- AchievementCardModel._initialize -> self._addBoolProperty (line 60)
- AchievementCardModel._initialize -> self._addBoolProperty (line 61)
- AchievementCardModel._initialize -> self._addStringProperty (line 62)
- AchievementCardModel._initialize -> self._addStringProperty (line 63)
- AchievementCardModel._initialize -> self._addNumberProperty (line 64)
- AchievementCardModel._initialize -> self._addNumberProperty (line 65)
- AchievementCardModel._initialize -> self._addNumberProperty (line 66)
- AchievementCardModel._initialize -> self._addBoolProperty (line 67)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getBool [LOAD] (line 11)
- self._setBool [LOAD] (line 14)
- self._getBool [LOAD] (line 17)
- self._setBool [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- self._getNumber [LOAD] (line 35)
- self._setNumber [LOAD] (line 38)
- self._getNumber [LOAD] (line 41)
- self._setNumber [LOAD] (line 44)
- self._getNumber [LOAD] (line 47)
- self._setNumber [LOAD] (line 50)
- self._getBool [LOAD] (line 53)
- self._setBool [LOAD] (line 56)
- super()._initialize [LOAD] (line 59)
- self._addBoolProperty [LOAD] (line 60)
- self._addBoolProperty [LOAD] (line 61)
- self._addStringProperty [LOAD] (line 62)
- self._addStringProperty [LOAD] (line 63)
- self._addNumberProperty [LOAD] (line 64)
- self._addNumberProperty [LOAD] (line 65)
- self._addNumberProperty [LOAD] (line 66)
- self._addBoolProperty [LOAD] (line 67)

## Control flow and exception handling

- RETURN in AchievementCardModel.getIsProgressive (line 11)
- RETURN in AchievementCardModel.getIsSingleStage (line 17)
- RETURN in AchievementCardModel.getSpecificItemName (line 23)
- RETURN in AchievementCardModel.getSpecificItemIconName (line 29)
- RETURN in AchievementCardModel.getSpecificItemLevel (line 35)
- RETURN in AchievementCardModel.getSpecificItemId (line 41)
- RETURN in AchievementCardModel.getNewItemsCount (line 47)
- RETURN in AchievementCardModel.getIsResearchable (line 53)

## Name references

- super in AchievementCardModel.__init__ (line 8)
- AchievementCardModel in AchievementCardModel.__init__ (line 8)
- self in AchievementCardModel.__init__ (line 8)
- properties in AchievementCardModel.__init__ (line 8)
- commands in AchievementCardModel.__init__ (line 8)
- self in AchievementCardModel.getIsProgressive (line 11)
- self in AchievementCardModel.setIsProgressive (line 14)
- value in AchievementCardModel.setIsProgressive (line 14)
- self in AchievementCardModel.getIsSingleStage (line 17)
- self in AchievementCardModel.setIsSingleStage (line 20)
- value in AchievementCardModel.setIsSingleStage (line 20)
- self in AchievementCardModel.getSpecificItemName (line 23)
- self in AchievementCardModel.setSpecificItemName (line 26)
- value in AchievementCardModel.setSpecificItemName (line 26)
- self in AchievementCardModel.getSpecificItemIconName (line 29)
- self in AchievementCardModel.setSpecificItemIconName (line 32)
- value in AchievementCardModel.setSpecificItemIconName (line 32)
- self in AchievementCardModel.getSpecificItemLevel (line 35)
- self in AchievementCardModel.setSpecificItemLevel (line 38)
- value in AchievementCardModel.setSpecificItemLevel (line 38)
- self in AchievementCardModel.getSpecificItemId (line 41)
- self in AchievementCardModel.setSpecificItemId (line 44)
- value in AchievementCardModel.setSpecificItemId (line 44)
- self in AchievementCardModel.getNewItemsCount (line 47)
- self in AchievementCardModel.setNewItemsCount (line 50)
- value in AchievementCardModel.setNewItemsCount (line 50)
- self in AchievementCardModel.getIsResearchable (line 53)
- self in AchievementCardModel.setIsResearchable (line 56)
- value in AchievementCardModel.setIsResearchable (line 56)
- super in AchievementCardModel._initialize (line 59)
- AchievementCardModel in AchievementCardModel._initialize (line 59)
- self in AchievementCardModel._initialize (line 59)
- self in AchievementCardModel._initialize (line 60)
- True in AchievementCardModel._initialize (line 60)
- self in AchievementCardModel._initialize (line 61)
- False in AchievementCardModel._initialize (line 61)
- self in AchievementCardModel._initialize (line 62)
- self in AchievementCardModel._initialize (line 63)
- self in AchievementCardModel._initialize (line 64)
- self in AchievementCardModel._initialize (line 65)
- self in AchievementCardModel._initialize (line 66)
- self in AchievementCardModel._initialize (line 67)
- False in AchievementCardModel._initialize (line 67)
