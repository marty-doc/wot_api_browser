# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/ranked/year_leaderboard_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: b042d0dad5459a75c7d673227d52320ad5faacaa
- Status: **BYTECODE_DECOMPILED**
- Module: year_leaderboard_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- YearLeaderboardViewModel — class (line 5)
  - Bases: ViewModel
- YearLeaderboardViewModel.__slots__ — assignment (line 6)
- YearLeaderboardViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=1)
- YearLeaderboardViewModel.getPlayerName — method (line 11)
  - Arguments: self
- YearLeaderboardViewModel.setPlayerName — method (line 14)
  - Arguments: self; value
- YearLeaderboardViewModel.getPlayerClan — method (line 17)
  - Arguments: self
- YearLeaderboardViewModel.setPlayerClan — method (line 20)
  - Arguments: self; value
- YearLeaderboardViewModel.getPositionsTotal — method (line 23)
  - Arguments: self
- YearLeaderboardViewModel.setPositionsTotal — method (line 26)
  - Arguments: self; value
- YearLeaderboardViewModel.getPosition — method (line 29)
  - Arguments: self
- YearLeaderboardViewModel.setPosition — method (line 32)
  - Arguments: self; value
- YearLeaderboardViewModel.getRewardId — method (line 35)
  - Arguments: self
- YearLeaderboardViewModel.setRewardId — method (line 38)
  - Arguments: self; value
- YearLeaderboardViewModel.getBgImage — method (line 41)
  - Arguments: self
- YearLeaderboardViewModel.setBgImage — method (line 44)
  - Arguments: self; value
- YearLeaderboardViewModel._initialize — method (line 47)
  - Arguments: self

## Imports and inheritance

- year_leaderboard_view_model -> frameworks.wulf (IMPORTS, line 2)
- year_leaderboard_view_model -> gui.impl.gen (IMPORTS, line 3)
- year_leaderboard_view_model.YearLeaderboardViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- YearLeaderboardViewModel.__init__ -> super().__init__ (line 9)
- YearLeaderboardViewModel.__init__ -> super (line 9)
- YearLeaderboardViewModel.getPlayerName -> self._getString (line 12)
- YearLeaderboardViewModel.setPlayerName -> self._setString (line 15)
- YearLeaderboardViewModel.getPlayerClan -> self._getString (line 18)
- YearLeaderboardViewModel.setPlayerClan -> self._setString (line 21)
- YearLeaderboardViewModel.getPositionsTotal -> self._getNumber (line 24)
- YearLeaderboardViewModel.setPositionsTotal -> self._setNumber (line 27)
- YearLeaderboardViewModel.getPosition -> self._getNumber (line 30)
- YearLeaderboardViewModel.setPosition -> self._setNumber (line 33)
- YearLeaderboardViewModel.getRewardId -> self._getNumber (line 36)
- YearLeaderboardViewModel.setRewardId -> self._setNumber (line 39)
- YearLeaderboardViewModel.getBgImage -> self._getResource (line 42)
- YearLeaderboardViewModel.setBgImage -> self._setResource (line 45)
- YearLeaderboardViewModel._initialize -> super()._initialize (line 48)
- YearLeaderboardViewModel._initialize -> super (line 48)
- YearLeaderboardViewModel._initialize -> self._addStringProperty (line 49)
- YearLeaderboardViewModel._initialize -> self._addStringProperty (line 50)
- YearLeaderboardViewModel._initialize -> self._addNumberProperty (line 51)
- YearLeaderboardViewModel._initialize -> self._addNumberProperty (line 52)
- YearLeaderboardViewModel._initialize -> self._addNumberProperty (line 53)
- YearLeaderboardViewModel._initialize -> self._addResourceProperty (line 54)
- YearLeaderboardViewModel._initialize -> R.invalid (line 54)
- YearLeaderboardViewModel._initialize -> self._addCommand (line 55)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- self._getString [LOAD] (line 18)
- self._setString [LOAD] (line 21)
- self._getNumber [LOAD] (line 24)
- self._setNumber [LOAD] (line 27)
- self._getNumber [LOAD] (line 30)
- self._setNumber [LOAD] (line 33)
- self._getNumber [LOAD] (line 36)
- self._setNumber [LOAD] (line 39)
- self._getResource [LOAD] (line 42)
- self._setResource [LOAD] (line 45)
- super()._initialize [LOAD] (line 48)
- self._addStringProperty [LOAD] (line 49)
- self._addStringProperty [LOAD] (line 50)
- self._addNumberProperty [LOAD] (line 51)
- self._addNumberProperty [LOAD] (line 52)
- self._addNumberProperty [LOAD] (line 53)
- self._addResourceProperty [LOAD] (line 54)
- R.invalid [LOAD] (line 54)
- self.onLeaderboardBtnClick [STORE] (line 55)
- self._addCommand [LOAD] (line 55)

## Control flow and exception handling

- RETURN in YearLeaderboardViewModel.getPlayerName (line 12)
- RETURN in YearLeaderboardViewModel.getPlayerClan (line 18)
- RETURN in YearLeaderboardViewModel.getPositionsTotal (line 24)
- RETURN in YearLeaderboardViewModel.getPosition (line 30)
- RETURN in YearLeaderboardViewModel.getRewardId (line 36)
- RETURN in YearLeaderboardViewModel.getBgImage (line 42)
- ATTRIBUTE_ASSIGNMENT in YearLeaderboardViewModel._initialize (line 55)

## Name references

- super in YearLeaderboardViewModel.__init__ (line 9)
- YearLeaderboardViewModel in YearLeaderboardViewModel.__init__ (line 9)
- self in YearLeaderboardViewModel.__init__ (line 9)
- properties in YearLeaderboardViewModel.__init__ (line 9)
- commands in YearLeaderboardViewModel.__init__ (line 9)
- self in YearLeaderboardViewModel.getPlayerName (line 12)
- self in YearLeaderboardViewModel.setPlayerName (line 15)
- value in YearLeaderboardViewModel.setPlayerName (line 15)
- self in YearLeaderboardViewModel.getPlayerClan (line 18)
- self in YearLeaderboardViewModel.setPlayerClan (line 21)
- value in YearLeaderboardViewModel.setPlayerClan (line 21)
- self in YearLeaderboardViewModel.getPositionsTotal (line 24)
- self in YearLeaderboardViewModel.setPositionsTotal (line 27)
- value in YearLeaderboardViewModel.setPositionsTotal (line 27)
- self in YearLeaderboardViewModel.getPosition (line 30)
- self in YearLeaderboardViewModel.setPosition (line 33)
- value in YearLeaderboardViewModel.setPosition (line 33)
- self in YearLeaderboardViewModel.getRewardId (line 36)
- self in YearLeaderboardViewModel.setRewardId (line 39)
- value in YearLeaderboardViewModel.setRewardId (line 39)
- self in YearLeaderboardViewModel.getBgImage (line 42)
- self in YearLeaderboardViewModel.setBgImage (line 45)
- value in YearLeaderboardViewModel.setBgImage (line 45)
- super in YearLeaderboardViewModel._initialize (line 48)
- YearLeaderboardViewModel in YearLeaderboardViewModel._initialize (line 48)
- self in YearLeaderboardViewModel._initialize (line 48)
- self in YearLeaderboardViewModel._initialize (line 49)
- self in YearLeaderboardViewModel._initialize (line 50)
- self in YearLeaderboardViewModel._initialize (line 51)
- self in YearLeaderboardViewModel._initialize (line 52)
- self in YearLeaderboardViewModel._initialize (line 53)
- self in YearLeaderboardViewModel._initialize (line 54)
- R in YearLeaderboardViewModel._initialize (line 54)
- self in YearLeaderboardViewModel._initialize (line 55)
- self in YearLeaderboardViewModel._initialize (line 55)
