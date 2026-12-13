# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/page/header/user_info_model.py
- Source type: loose
- Package: 
- SHA-1: eaa6a7e35b960553e1d5bc9e7544c90e0ee89dad
- Status: **SOURCE_PARSED**
- Module: user_info_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- SteamEmailStatusEnum — class (line 5)
  - Bases: IntEnum
- SteamEmailStatusEnum.UNDEFINED — assignment (line 6)
- SteamEmailStatusEnum.ADD_NEEDED — assignment (line 7)
- SteamEmailStatusEnum.ADDED — assignment (line 8)
- SteamEmailStatusEnum.CONFIRMATION_SENT — assignment (line 9)
- SteamEmailStatusEnum.CONFIRMED — assignment (line 10)
- SteamEmailStatusEnum.PROCESSING — assignment (line 11)
- UserInfoModel — class (line 14)
  - Bases: ViewModel
- UserInfoModel.__slots__ — assignment (line 15)
- UserInfoModel.__init__ — method (line 17)
  - Arguments: self; properties; commands
  - Defaults: Num(n=11); Num(n=0)
- UserInfoModel.getUserName — method (line 20)
  - Arguments: self
- UserInfoModel.setUserName — method (line 23)
  - Arguments: self; value
- UserInfoModel.getBadgeID — method (line 26)
  - Arguments: self
- UserInfoModel.setBadgeID — method (line 29)
  - Arguments: self; value
- UserInfoModel.getIsInClan — method (line 32)
  - Arguments: self
- UserInfoModel.setIsInClan — method (line 35)
  - Arguments: self; value
- UserInfoModel.getClanAbbrev — method (line 38)
  - Arguments: self
- UserInfoModel.setClanAbbrev — method (line 41)
  - Arguments: self; value
- UserInfoModel.getSuffixBadgeID — method (line 44)
  - Arguments: self
- UserInfoModel.setSuffixBadgeID — method (line 47)
  - Arguments: self; value
- UserInfoModel.getRoleInClan — method (line 50)
  - Arguments: self
- UserInfoModel.setRoleInClan — method (line 53)
  - Arguments: self; value
- UserInfoModel.getEmail — method (line 56)
  - Arguments: self
- UserInfoModel.setEmail — method (line 59)
  - Arguments: self; value
- UserInfoModel.getAnonymized — method (line 62)
  - Arguments: self
- UserInfoModel.setAnonymized — method (line 65)
  - Arguments: self; value
- UserInfoModel.getSteamEmailStatus — method (line 68)
  - Arguments: self
- UserInfoModel.setSteamEmailStatus — method (line 71)
  - Arguments: self; value
- UserInfoModel.getHasSteamAccount — method (line 74)
  - Arguments: self
- UserInfoModel.setHasSteamAccount — method (line 77)
  - Arguments: self; value
- UserInfoModel.getTeamKiller — method (line 80)
  - Arguments: self
- UserInfoModel.setTeamKiller — method (line 83)
  - Arguments: self; value
- UserInfoModel._initialize — method (line 86)
  - Arguments: self

## Imports and inheritance

- user_info_model -> enum (IMPORTS, line 2)
- user_info_model -> frameworks.wulf (IMPORTS, line 3)
- user_info_model.SteamEmailStatusEnum -> IntEnum (INHERITS, line 5)
- user_info_model.UserInfoModel -> ViewModel (INHERITS, line 14)

## Function and method calls

- UserInfoModel.__init__ -> super().__init__ (line 18)
- UserInfoModel.__init__ -> super (line 18)
- UserInfoModel.getUserName -> self._getString (line 21)
- UserInfoModel.setUserName -> self._setString (line 24)
- UserInfoModel.getBadgeID -> self._getNumber (line 27)
- UserInfoModel.setBadgeID -> self._setNumber (line 30)
- UserInfoModel.getIsInClan -> self._getBool (line 33)
- UserInfoModel.setIsInClan -> self._setBool (line 36)
- UserInfoModel.getClanAbbrev -> self._getString (line 39)
- UserInfoModel.setClanAbbrev -> self._setString (line 42)
- UserInfoModel.getSuffixBadgeID -> self._getNumber (line 45)
- UserInfoModel.setSuffixBadgeID -> self._setNumber (line 48)
- UserInfoModel.getRoleInClan -> self._getString (line 51)
- UserInfoModel.setRoleInClan -> self._setString (line 54)
- UserInfoModel.getEmail -> self._getString (line 57)
- UserInfoModel.setEmail -> self._setString (line 60)
- UserInfoModel.getAnonymized -> self._getBool (line 63)
- UserInfoModel.setAnonymized -> self._setBool (line 66)
- UserInfoModel.getSteamEmailStatus -> SteamEmailStatusEnum (line 69)
- UserInfoModel.getSteamEmailStatus -> self._getNumber (line 69)
- UserInfoModel.setSteamEmailStatus -> self._setNumber (line 72)
- UserInfoModel.getHasSteamAccount -> self._getBool (line 75)
- UserInfoModel.setHasSteamAccount -> self._setBool (line 78)
- UserInfoModel.getTeamKiller -> self._getBool (line 81)
- UserInfoModel.setTeamKiller -> self._setBool (line 84)
- UserInfoModel._initialize -> super()._initialize (line 87)
- UserInfoModel._initialize -> super (line 87)
- UserInfoModel._initialize -> self._addStringProperty (line 88)
- UserInfoModel._initialize -> self._addNumberProperty (line 89)
- UserInfoModel._initialize -> self._addBoolProperty (line 90)
- UserInfoModel._initialize -> self._addStringProperty (line 91)
- UserInfoModel._initialize -> self._addNumberProperty (line 92)
- UserInfoModel._initialize -> self._addStringProperty (line 93)
- UserInfoModel._initialize -> self._addStringProperty (line 94)
- UserInfoModel._initialize -> self._addBoolProperty (line 95)
- UserInfoModel._initialize -> self._addNumberProperty (line 96)
- UserInfoModel._initialize -> self._addBoolProperty (line 97)
- UserInfoModel._initialize -> self._addBoolProperty (line 98)

## Attribute access

- super().__init__ [LOAD] (line 18)
- self._getString [LOAD] (line 21)
- self._setString [LOAD] (line 24)
- self._getNumber [LOAD] (line 27)
- self._setNumber [LOAD] (line 30)
- self._getBool [LOAD] (line 33)
- self._setBool [LOAD] (line 36)
- self._getString [LOAD] (line 39)
- self._setString [LOAD] (line 42)
- self._getNumber [LOAD] (line 45)
- self._setNumber [LOAD] (line 48)
- self._getString [LOAD] (line 51)
- self._setString [LOAD] (line 54)
- self._getString [LOAD] (line 57)
- self._setString [LOAD] (line 60)
- self._getBool [LOAD] (line 63)
- self._setBool [LOAD] (line 66)
- self._getNumber [LOAD] (line 69)
- self._setNumber [LOAD] (line 72)
- value.value [LOAD] (line 72)
- self._getBool [LOAD] (line 75)
- self._setBool [LOAD] (line 78)
- self._getBool [LOAD] (line 81)
- self._setBool [LOAD] (line 84)
- super()._initialize [LOAD] (line 87)
- self._addStringProperty [LOAD] (line 88)
- self._addNumberProperty [LOAD] (line 89)
- self._addBoolProperty [LOAD] (line 90)
- self._addStringProperty [LOAD] (line 91)
- self._addNumberProperty [LOAD] (line 92)
- self._addStringProperty [LOAD] (line 93)
- self._addStringProperty [LOAD] (line 94)
- self._addBoolProperty [LOAD] (line 95)
- self._addNumberProperty [LOAD] (line 96)
- self._addBoolProperty [LOAD] (line 97)
- self._addBoolProperty [LOAD] (line 98)

## Control flow and exception handling

- RETURN in UserInfoModel.getUserName (line 21)
- RETURN in UserInfoModel.getBadgeID (line 27)
- RETURN in UserInfoModel.getIsInClan (line 33)
- RETURN in UserInfoModel.getClanAbbrev (line 39)
- RETURN in UserInfoModel.getSuffixBadgeID (line 45)
- RETURN in UserInfoModel.getRoleInClan (line 51)
- RETURN in UserInfoModel.getEmail (line 57)
- RETURN in UserInfoModel.getAnonymized (line 63)
- RETURN in UserInfoModel.getSteamEmailStatus (line 69)
- RETURN in UserInfoModel.getHasSteamAccount (line 75)
- RETURN in UserInfoModel.getTeamKiller (line 81)

## Name references

- super in UserInfoModel.__init__ (line 18)
- UserInfoModel in UserInfoModel.__init__ (line 18)
- self in UserInfoModel.__init__ (line 18)
- properties in UserInfoModel.__init__ (line 18)
- commands in UserInfoModel.__init__ (line 18)
- self in UserInfoModel.getUserName (line 21)
- self in UserInfoModel.setUserName (line 24)
- value in UserInfoModel.setUserName (line 24)
- self in UserInfoModel.getBadgeID (line 27)
- self in UserInfoModel.setBadgeID (line 30)
- value in UserInfoModel.setBadgeID (line 30)
- self in UserInfoModel.getIsInClan (line 33)
- self in UserInfoModel.setIsInClan (line 36)
- value in UserInfoModel.setIsInClan (line 36)
- self in UserInfoModel.getClanAbbrev (line 39)
- self in UserInfoModel.setClanAbbrev (line 42)
- value in UserInfoModel.setClanAbbrev (line 42)
- self in UserInfoModel.getSuffixBadgeID (line 45)
- self in UserInfoModel.setSuffixBadgeID (line 48)
- value in UserInfoModel.setSuffixBadgeID (line 48)
- self in UserInfoModel.getRoleInClan (line 51)
- self in UserInfoModel.setRoleInClan (line 54)
- value in UserInfoModel.setRoleInClan (line 54)
- self in UserInfoModel.getEmail (line 57)
- self in UserInfoModel.setEmail (line 60)
- value in UserInfoModel.setEmail (line 60)
- self in UserInfoModel.getAnonymized (line 63)
- self in UserInfoModel.setAnonymized (line 66)
- value in UserInfoModel.setAnonymized (line 66)
- SteamEmailStatusEnum in UserInfoModel.getSteamEmailStatus (line 69)
- self in UserInfoModel.getSteamEmailStatus (line 69)
- self in UserInfoModel.setSteamEmailStatus (line 72)
- value in UserInfoModel.setSteamEmailStatus (line 72)
- self in UserInfoModel.getHasSteamAccount (line 75)
- self in UserInfoModel.setHasSteamAccount (line 78)
- value in UserInfoModel.setHasSteamAccount (line 78)
- self in UserInfoModel.getTeamKiller (line 81)
- self in UserInfoModel.setTeamKiller (line 84)
- value in UserInfoModel.setTeamKiller (line 84)
- super in UserInfoModel._initialize (line 87)
- UserInfoModel in UserInfoModel._initialize (line 87)
- self in UserInfoModel._initialize (line 87)
- self in UserInfoModel._initialize (line 88)
- self in UserInfoModel._initialize (line 89)
- self in UserInfoModel._initialize (line 90)
- False in UserInfoModel._initialize (line 90)
- self in UserInfoModel._initialize (line 91)
- self in UserInfoModel._initialize (line 92)
- self in UserInfoModel._initialize (line 93)
- self in UserInfoModel._initialize (line 94)
- self in UserInfoModel._initialize (line 95)
- False in UserInfoModel._initialize (line 95)
- self in UserInfoModel._initialize (line 96)
- self in UserInfoModel._initialize (line 97)
- False in UserInfoModel._initialize (line 97)
- self in UserInfoModel._initialize (line 98)
- False in UserInfoModel._initialize (line 98)
