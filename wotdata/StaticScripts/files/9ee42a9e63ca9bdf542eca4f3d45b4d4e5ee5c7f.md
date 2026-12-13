# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/challenges/awards_view_model.py
- Source type: loose
- Package: 
- SHA-1: e9119339d732d3c3fc8824189d8903c1a7ad40b9
- Status: **SOURCE_PARSED**
- Module: awards_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- AwardsViewModel — class (line 5)
  - Bases: ViewModel
- AwardsViewModel.__slots__ — assignment (line 6)
- AwardsViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=5); Num(n=3)
- AwardsViewModel.getChallengeName — method (line 11)
  - Arguments: self
- AwardsViewModel.setChallengeName — method (line 14)
  - Arguments: self; value
- AwardsViewModel.getMainRewardType — method (line 17)
  - Arguments: self
- AwardsViewModel.setMainRewardType — method (line 20)
  - Arguments: self; value
- AwardsViewModel.getIsCompleted — method (line 23)
  - Arguments: self
- AwardsViewModel.setIsCompleted — method (line 26)
  - Arguments: self; value
- AwardsViewModel.getIsAvailable — method (line 29)
  - Arguments: self
- AwardsViewModel.setIsAvailable — method (line 32)
  - Arguments: self; value
- AwardsViewModel.getRewards — method (line 35)
  - Arguments: self
- AwardsViewModel.setRewards — method (line 38)
  - Arguments: self; value
- AwardsViewModel.getRewardsType — staticmethod (line 41)
  - Decorators: Name(id='staticmethod', ctx=Load())
- AwardsViewModel._initialize — method (line 45)
  - Arguments: self

## Imports and inheritance

- awards_view_model -> frameworks.wulf (IMPORTS, line 2)
- awards_view_model -> gui.impl.gen.view_models.views.lobby.challenges.bonus_model (IMPORTS, line 3)
- awards_view_model.AwardsViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- AwardsViewModel.__init__ -> super().__init__ (line 9)
- AwardsViewModel.__init__ -> super (line 9)
- AwardsViewModel.getChallengeName -> self._getString (line 12)
- AwardsViewModel.setChallengeName -> self._setString (line 15)
- AwardsViewModel.getMainRewardType -> self._getString (line 18)
- AwardsViewModel.setMainRewardType -> self._setString (line 21)
- AwardsViewModel.getIsCompleted -> self._getBool (line 24)
- AwardsViewModel.setIsCompleted -> self._setBool (line 27)
- AwardsViewModel.getIsAvailable -> self._getBool (line 30)
- AwardsViewModel.setIsAvailable -> self._setBool (line 33)
- AwardsViewModel.getRewards -> self._getArray (line 36)
- AwardsViewModel.setRewards -> self._setArray (line 39)
- AwardsViewModel._initialize -> super()._initialize (line 46)
- AwardsViewModel._initialize -> super (line 46)
- AwardsViewModel._initialize -> self._addStringProperty (line 47)
- AwardsViewModel._initialize -> self._addStringProperty (line 48)
- AwardsViewModel._initialize -> self._addBoolProperty (line 49)
- AwardsViewModel._initialize -> self._addBoolProperty (line 50)
- AwardsViewModel._initialize -> self._addArrayProperty (line 51)
- AwardsViewModel._initialize -> Array (line 51)
- AwardsViewModel._initialize -> self._addCommand (line 52)
- AwardsViewModel._initialize -> self._addCommand (line 53)
- AwardsViewModel._initialize -> self._addCommand (line 54)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getString [LOAD] (line 12)
- self._setString [LOAD] (line 15)
- self._getString [LOAD] (line 18)
- self._setString [LOAD] (line 21)
- self._getBool [LOAD] (line 24)
- self._setBool [LOAD] (line 27)
- self._getBool [LOAD] (line 30)
- self._setBool [LOAD] (line 33)
- self._getArray [LOAD] (line 36)
- self._setArray [LOAD] (line 39)
- super()._initialize [LOAD] (line 46)
- self._addStringProperty [LOAD] (line 47)
- self._addStringProperty [LOAD] (line 48)
- self._addBoolProperty [LOAD] (line 49)
- self._addBoolProperty [LOAD] (line 50)
- self._addArrayProperty [LOAD] (line 51)
- self.onClose [STORE] (line 52)
- self._addCommand [LOAD] (line 52)
- self.onHangar [STORE] (line 53)
- self._addCommand [LOAD] (line 53)
- self.onChallenges [STORE] (line 54)
- self._addCommand [LOAD] (line 54)

## Control flow and exception handling

- RETURN in AwardsViewModel.getChallengeName (line 12)
- RETURN in AwardsViewModel.getMainRewardType (line 18)
- RETURN in AwardsViewModel.getIsCompleted (line 24)
- RETURN in AwardsViewModel.getIsAvailable (line 30)
- RETURN in AwardsViewModel.getRewards (line 36)
- RETURN in AwardsViewModel.getRewardsType (line 43)
- ATTRIBUTE_ASSIGNMENT in AwardsViewModel._initialize (line 52)
- ATTRIBUTE_ASSIGNMENT in AwardsViewModel._initialize (line 53)
- ATTRIBUTE_ASSIGNMENT in AwardsViewModel._initialize (line 54)

## Name references

- super in AwardsViewModel.__init__ (line 9)
- AwardsViewModel in AwardsViewModel.__init__ (line 9)
- self in AwardsViewModel.__init__ (line 9)
- properties in AwardsViewModel.__init__ (line 9)
- commands in AwardsViewModel.__init__ (line 9)
- self in AwardsViewModel.getChallengeName (line 12)
- self in AwardsViewModel.setChallengeName (line 15)
- value in AwardsViewModel.setChallengeName (line 15)
- self in AwardsViewModel.getMainRewardType (line 18)
- self in AwardsViewModel.setMainRewardType (line 21)
- value in AwardsViewModel.setMainRewardType (line 21)
- self in AwardsViewModel.getIsCompleted (line 24)
- self in AwardsViewModel.setIsCompleted (line 27)
- value in AwardsViewModel.setIsCompleted (line 27)
- self in AwardsViewModel.getIsAvailable (line 30)
- self in AwardsViewModel.setIsAvailable (line 33)
- value in AwardsViewModel.setIsAvailable (line 33)
- self in AwardsViewModel.getRewards (line 36)
- self in AwardsViewModel.setRewards (line 39)
- value in AwardsViewModel.setRewards (line 39)
- BonusModel in AwardsViewModel.getRewardsType (line 43)
- super in AwardsViewModel._initialize (line 46)
- AwardsViewModel in AwardsViewModel._initialize (line 46)
- self in AwardsViewModel._initialize (line 46)
- self in AwardsViewModel._initialize (line 47)
- self in AwardsViewModel._initialize (line 48)
- self in AwardsViewModel._initialize (line 49)
- False in AwardsViewModel._initialize (line 49)
- self in AwardsViewModel._initialize (line 50)
- False in AwardsViewModel._initialize (line 50)
- self in AwardsViewModel._initialize (line 51)
- Array in AwardsViewModel._initialize (line 51)
- self in AwardsViewModel._initialize (line 52)
- self in AwardsViewModel._initialize (line 52)
- self in AwardsViewModel._initialize (line 53)
- self in AwardsViewModel._initialize (line 53)
- self in AwardsViewModel._initialize (line 54)
- self in AwardsViewModel._initialize (line 54)
