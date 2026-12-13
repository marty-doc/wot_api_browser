# Static script analysis

- Source: scripts/client/server_side_replay/gui/impl/gen/view_models/views/lobby/player_model.py
- Source type: loose
- Package: 
- SHA-1: 078543d676b6ccd9a83dd25f31d2ff873357bc9a
- Status: **SOURCE_PARSED**
- Module: player_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PlayerModel — class (line 4)
  - Bases: ViewModel
- PlayerModel.__slots__ — assignment (line 5)
- PlayerModel.__init__ — method (line 7)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=0)
- PlayerModel.getSpaID — method (line 10)
  - Arguments: self
- PlayerModel.setSpaID — method (line 13)
  - Arguments: self; value
- PlayerModel.getUserName — method (line 16)
  - Arguments: self
- PlayerModel.setUserName — method (line 19)
  - Arguments: self; value
- PlayerModel.getClanTag — method (line 22)
  - Arguments: self
- PlayerModel.setClanTag — method (line 25)
  - Arguments: self; value
- PlayerModel.getClanTagColor — method (line 28)
  - Arguments: self
- PlayerModel.setClanTagColor — method (line 31)
  - Arguments: self; value
- PlayerModel.getBadgeID — method (line 34)
  - Arguments: self
- PlayerModel.setBadgeID — method (line 37)
  - Arguments: self; value
- PlayerModel.getSuffixBadgeID — method (line 40)
  - Arguments: self
- PlayerModel.setSuffixBadgeID — method (line 43)
  - Arguments: self; value
- PlayerModel._initialize — method (line 46)
  - Arguments: self

## Imports and inheritance

- player_model -> frameworks.wulf (IMPORTS, line 2)
- player_model.PlayerModel -> ViewModel (INHERITS, line 4)

## Function and method calls

- PlayerModel.__init__ -> super().__init__ (line 8)
- PlayerModel.__init__ -> super (line 8)
- PlayerModel.getSpaID -> self._getNumber (line 11)
- PlayerModel.setSpaID -> self._setNumber (line 14)
- PlayerModel.getUserName -> self._getString (line 17)
- PlayerModel.setUserName -> self._setString (line 20)
- PlayerModel.getClanTag -> self._getString (line 23)
- PlayerModel.setClanTag -> self._setString (line 26)
- PlayerModel.getClanTagColor -> self._getString (line 29)
- PlayerModel.setClanTagColor -> self._setString (line 32)
- PlayerModel.getBadgeID -> self._getString (line 35)
- PlayerModel.setBadgeID -> self._setString (line 38)
- PlayerModel.getSuffixBadgeID -> self._getString (line 41)
- PlayerModel.setSuffixBadgeID -> self._setString (line 44)
- PlayerModel._initialize -> super()._initialize (line 47)
- PlayerModel._initialize -> super (line 47)
- PlayerModel._initialize -> self._addNumberProperty (line 48)
- PlayerModel._initialize -> self._addStringProperty (line 49)
- PlayerModel._initialize -> self._addStringProperty (line 50)
- PlayerModel._initialize -> self._addStringProperty (line 51)
- PlayerModel._initialize -> self._addStringProperty (line 52)
- PlayerModel._initialize -> self._addStringProperty (line 53)

## Attribute access

- super().__init__ [LOAD] (line 8)
- self._getNumber [LOAD] (line 11)
- self._setNumber [LOAD] (line 14)
- self._getString [LOAD] (line 17)
- self._setString [LOAD] (line 20)
- self._getString [LOAD] (line 23)
- self._setString [LOAD] (line 26)
- self._getString [LOAD] (line 29)
- self._setString [LOAD] (line 32)
- self._getString [LOAD] (line 35)
- self._setString [LOAD] (line 38)
- self._getString [LOAD] (line 41)
- self._setString [LOAD] (line 44)
- super()._initialize [LOAD] (line 47)
- self._addNumberProperty [LOAD] (line 48)
- self._addStringProperty [LOAD] (line 49)
- self._addStringProperty [LOAD] (line 50)
- self._addStringProperty [LOAD] (line 51)
- self._addStringProperty [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)

## Control flow and exception handling

- RETURN in PlayerModel.getSpaID (line 11)
- RETURN in PlayerModel.getUserName (line 17)
- RETURN in PlayerModel.getClanTag (line 23)
- RETURN in PlayerModel.getClanTagColor (line 29)
- RETURN in PlayerModel.getBadgeID (line 35)
- RETURN in PlayerModel.getSuffixBadgeID (line 41)

## Name references

- super in PlayerModel.__init__ (line 8)
- PlayerModel in PlayerModel.__init__ (line 8)
- self in PlayerModel.__init__ (line 8)
- properties in PlayerModel.__init__ (line 8)
- commands in PlayerModel.__init__ (line 8)
- self in PlayerModel.getSpaID (line 11)
- self in PlayerModel.setSpaID (line 14)
- value in PlayerModel.setSpaID (line 14)
- self in PlayerModel.getUserName (line 17)
- self in PlayerModel.setUserName (line 20)
- value in PlayerModel.setUserName (line 20)
- self in PlayerModel.getClanTag (line 23)
- self in PlayerModel.setClanTag (line 26)
- value in PlayerModel.setClanTag (line 26)
- self in PlayerModel.getClanTagColor (line 29)
- self in PlayerModel.setClanTagColor (line 32)
- value in PlayerModel.setClanTagColor (line 32)
- self in PlayerModel.getBadgeID (line 35)
- self in PlayerModel.setBadgeID (line 38)
- value in PlayerModel.setBadgeID (line 38)
- self in PlayerModel.getSuffixBadgeID (line 41)
- self in PlayerModel.setSuffixBadgeID (line 44)
- value in PlayerModel.setSuffixBadgeID (line 44)
- super in PlayerModel._initialize (line 47)
- PlayerModel in PlayerModel._initialize (line 47)
- self in PlayerModel._initialize (line 47)
- self in PlayerModel._initialize (line 48)
- self in PlayerModel._initialize (line 49)
- self in PlayerModel._initialize (line 50)
- self in PlayerModel._initialize (line 51)
- self in PlayerModel._initialize (line 52)
- self in PlayerModel._initialize (line 53)
