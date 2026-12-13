# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/common/user_name_model.py
- Source type: loose
- Package: 
- SHA-1: b1c1e85d7f549b2a7cdba2077ba90e7d053df1e7
- Status: **SOURCE_PARSED**
- Module: user_name_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- UserNameModel — class (line 5)
  - Bases: ViewModel
- UserNameModel.__slots__ — assignment (line 6)
- UserNameModel.IGR_TYPE_NONE — assignment (line 7)
- UserNameModel.IGR_TYPE_BASE — assignment (line 8)
- UserNameModel.IGR_TYPE_PREMIUM — assignment (line 9)
- UserNameModel.__init__ — method (line 11)
  - Arguments: self; properties; commands
  - Defaults: Num(n=10); Num(n=0)
- UserNameModel.badge — property (line 14)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- UserNameModel.getBadgeType — staticmethod (line 18)
  - Decorators: Name(id='staticmethod', ctx=Load())
- UserNameModel.suffixBadge — property (line 22)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- UserNameModel.getSuffixBadgeType — staticmethod (line 26)
  - Decorators: Name(id='staticmethod', ctx=Load())
- UserNameModel.getUserName — method (line 30)
  - Arguments: self
- UserNameModel.setUserName — method (line 33)
  - Arguments: self; value
- UserNameModel.getHiddenUserName — method (line 36)
  - Arguments: self
- UserNameModel.setHiddenUserName — method (line 39)
  - Arguments: self; value
- UserNameModel.getClanAbbrev — method (line 42)
  - Arguments: self
- UserNameModel.setClanAbbrev — method (line 45)
  - Arguments: self; value
- UserNameModel.getIsFakeNameVisible — method (line 48)
  - Arguments: self
- UserNameModel.setIsFakeNameVisible — method (line 51)
  - Arguments: self; value
- UserNameModel.getIgrType — method (line 54)
  - Arguments: self
- UserNameModel.setIgrType — method (line 57)
  - Arguments: self; value
- UserNameModel.getIsTeamKiller — method (line 60)
  - Arguments: self
- UserNameModel.setIsTeamKiller — method (line 63)
  - Arguments: self; value
- UserNameModel.getIsKilled — method (line 66)
  - Arguments: self
- UserNameModel.setIsKilled — method (line 69)
  - Arguments: self; value
- UserNameModel.getDatabaseID — method (line 72)
  - Arguments: self
- UserNameModel.setDatabaseID — method (line 75)
  - Arguments: self; value
- UserNameModel._initialize — method (line 78)
  - Arguments: self

## Imports and inheritance

- user_name_model -> frameworks.wulf (IMPORTS, line 2)
- user_name_model -> gui.impl.gen.view_models.common.badge_model (IMPORTS, line 3)
- user_name_model.UserNameModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- UserNameModel.__init__ -> super().__init__ (line 12)
- UserNameModel.__init__ -> super (line 12)
- UserNameModel.badge -> self._getViewModel (line 16)
- UserNameModel.suffixBadge -> self._getViewModel (line 24)
- UserNameModel.getUserName -> self._getString (line 31)
- UserNameModel.setUserName -> self._setString (line 34)
- UserNameModel.getHiddenUserName -> self._getString (line 37)
- UserNameModel.setHiddenUserName -> self._setString (line 40)
- UserNameModel.getClanAbbrev -> self._getString (line 43)
- UserNameModel.setClanAbbrev -> self._setString (line 46)
- UserNameModel.getIsFakeNameVisible -> self._getBool (line 49)
- UserNameModel.setIsFakeNameVisible -> self._setBool (line 52)
- UserNameModel.getIgrType -> self._getNumber (line 55)
- UserNameModel.setIgrType -> self._setNumber (line 58)
- UserNameModel.getIsTeamKiller -> self._getBool (line 61)
- UserNameModel.setIsTeamKiller -> self._setBool (line 64)
- UserNameModel.getIsKilled -> self._getBool (line 67)
- UserNameModel.setIsKilled -> self._setBool (line 70)
- UserNameModel.getDatabaseID -> self._getNumber (line 73)
- UserNameModel.setDatabaseID -> self._setNumber (line 76)
- UserNameModel._initialize -> super()._initialize (line 79)
- UserNameModel._initialize -> super (line 79)
- UserNameModel._initialize -> self._addViewModelProperty (line 80)
- UserNameModel._initialize -> BadgeModel (line 80)
- UserNameModel._initialize -> self._addViewModelProperty (line 81)
- UserNameModel._initialize -> BadgeModel (line 81)
- UserNameModel._initialize -> self._addStringProperty (line 82)
- UserNameModel._initialize -> self._addStringProperty (line 83)
- UserNameModel._initialize -> self._addStringProperty (line 84)
- UserNameModel._initialize -> self._addBoolProperty (line 85)
- UserNameModel._initialize -> self._addNumberProperty (line 86)
- UserNameModel._initialize -> self._addBoolProperty (line 87)
- UserNameModel._initialize -> self._addBoolProperty (line 88)
- UserNameModel._initialize -> self._addNumberProperty (line 89)

## Attribute access

- super().__init__ [LOAD] (line 12)
- self._getViewModel [LOAD] (line 16)
- self._getViewModel [LOAD] (line 24)
- self._getString [LOAD] (line 31)
- self._setString [LOAD] (line 34)
- self._getString [LOAD] (line 37)
- self._setString [LOAD] (line 40)
- self._getString [LOAD] (line 43)
- self._setString [LOAD] (line 46)
- self._getBool [LOAD] (line 49)
- self._setBool [LOAD] (line 52)
- self._getNumber [LOAD] (line 55)
- self._setNumber [LOAD] (line 58)
- self._getBool [LOAD] (line 61)
- self._setBool [LOAD] (line 64)
- self._getBool [LOAD] (line 67)
- self._setBool [LOAD] (line 70)
- self._getNumber [LOAD] (line 73)
- self._setNumber [LOAD] (line 76)
- super()._initialize [LOAD] (line 79)
- self._addViewModelProperty [LOAD] (line 80)
- self._addViewModelProperty [LOAD] (line 81)
- self._addStringProperty [LOAD] (line 82)
- self._addStringProperty [LOAD] (line 83)
- self._addStringProperty [LOAD] (line 84)
- self._addBoolProperty [LOAD] (line 85)
- self._addNumberProperty [LOAD] (line 86)
- self._addBoolProperty [LOAD] (line 87)
- self._addBoolProperty [LOAD] (line 88)
- self._addNumberProperty [LOAD] (line 89)

## Control flow and exception handling

- RETURN in UserNameModel.badge (line 16)
- RETURN in UserNameModel.getBadgeType (line 20)
- RETURN in UserNameModel.suffixBadge (line 24)
- RETURN in UserNameModel.getSuffixBadgeType (line 28)
- RETURN in UserNameModel.getUserName (line 31)
- RETURN in UserNameModel.getHiddenUserName (line 37)
- RETURN in UserNameModel.getClanAbbrev (line 43)
- RETURN in UserNameModel.getIsFakeNameVisible (line 49)
- RETURN in UserNameModel.getIgrType (line 55)
- RETURN in UserNameModel.getIsTeamKiller (line 61)
- RETURN in UserNameModel.getIsKilled (line 67)
- RETURN in UserNameModel.getDatabaseID (line 73)

## Name references

- super in UserNameModel.__init__ (line 12)
- UserNameModel in UserNameModel.__init__ (line 12)
- self in UserNameModel.__init__ (line 12)
- properties in UserNameModel.__init__ (line 12)
- commands in UserNameModel.__init__ (line 12)
- self in UserNameModel.badge (line 16)
- BadgeModel in UserNameModel.getBadgeType (line 20)
- self in UserNameModel.suffixBadge (line 24)
- BadgeModel in UserNameModel.getSuffixBadgeType (line 28)
- self in UserNameModel.getUserName (line 31)
- self in UserNameModel.setUserName (line 34)
- value in UserNameModel.setUserName (line 34)
- self in UserNameModel.getHiddenUserName (line 37)
- self in UserNameModel.setHiddenUserName (line 40)
- value in UserNameModel.setHiddenUserName (line 40)
- self in UserNameModel.getClanAbbrev (line 43)
- self in UserNameModel.setClanAbbrev (line 46)
- value in UserNameModel.setClanAbbrev (line 46)
- self in UserNameModel.getIsFakeNameVisible (line 49)
- self in UserNameModel.setIsFakeNameVisible (line 52)
- value in UserNameModel.setIsFakeNameVisible (line 52)
- self in UserNameModel.getIgrType (line 55)
- self in UserNameModel.setIgrType (line 58)
- value in UserNameModel.setIgrType (line 58)
- self in UserNameModel.getIsTeamKiller (line 61)
- self in UserNameModel.setIsTeamKiller (line 64)
- value in UserNameModel.setIsTeamKiller (line 64)
- self in UserNameModel.getIsKilled (line 67)
- self in UserNameModel.setIsKilled (line 70)
- value in UserNameModel.setIsKilled (line 70)
- self in UserNameModel.getDatabaseID (line 73)
- self in UserNameModel.setDatabaseID (line 76)
- value in UserNameModel.setDatabaseID (line 76)
- super in UserNameModel._initialize (line 79)
- UserNameModel in UserNameModel._initialize (line 79)
- self in UserNameModel._initialize (line 79)
- self in UserNameModel._initialize (line 80)
- BadgeModel in UserNameModel._initialize (line 80)
- self in UserNameModel._initialize (line 81)
- BadgeModel in UserNameModel._initialize (line 81)
- self in UserNameModel._initialize (line 82)
- self in UserNameModel._initialize (line 83)
- self in UserNameModel._initialize (line 84)
- self in UserNameModel._initialize (line 85)
- False in UserNameModel._initialize (line 85)
- self in UserNameModel._initialize (line 86)
- self in UserNameModel._initialize (line 87)
- False in UserNameModel._initialize (line 87)
- self in UserNameModel._initialize (line 88)
- False in UserNameModel._initialize (line 88)
- self in UserNameModel._initialize (line 89)
