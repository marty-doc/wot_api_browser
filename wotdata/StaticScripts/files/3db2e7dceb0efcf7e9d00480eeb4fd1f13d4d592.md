# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/battle_royale/battle_results/personal/personal_results_model.py
- Source type: loose
- Package: 
- SHA-1: d90547168b4978caeb6ff6d55815c043e0427e2a
- Status: **SOURCE_PARSED**
- Module: personal_results_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- PersonalResultsModel — class (line 7)
  - Bases: ViewModel
- PersonalResultsModel.__slots__ — assignment (line 8)
- PersonalResultsModel.__init__ — method (line 10)
  - Arguments: self; properties; commands
  - Defaults: Num(n=4); Num(n=0)
- PersonalResultsModel.getFinishResultLabel — method (line 13)
  - Arguments: self
- PersonalResultsModel.setFinishResultLabel — method (line 16)
  - Arguments: self; value
- PersonalResultsModel.getStatsList — method (line 19)
  - Arguments: self
- PersonalResultsModel.setStatsList — method (line 22)
  - Arguments: self; value
- PersonalResultsModel.getStatsListType — staticmethod (line 25)
  - Decorators: Name(id='staticmethod', ctx=Load())
- PersonalResultsModel.getBattleRewardsList — method (line 29)
  - Arguments: self
- PersonalResultsModel.setBattleRewardsList — method (line 32)
  - Arguments: self; value
- PersonalResultsModel.getBattleRewardsListType — staticmethod (line 35)
  - Decorators: Name(id='staticmethod', ctx=Load())
- PersonalResultsModel.getBattleRewardsListWithPremium — method (line 39)
  - Arguments: self
- PersonalResultsModel.setBattleRewardsListWithPremium — method (line 42)
  - Arguments: self; value
- PersonalResultsModel.getBattleRewardsListWithPremiumType — staticmethod (line 45)
  - Decorators: Name(id='staticmethod', ctx=Load())
- PersonalResultsModel._initialize — method (line 49)
  - Arguments: self

## Imports and inheritance

- personal_results_model -> frameworks.wulf (IMPORTS, line 2)
- personal_results_model -> gui.impl.gen (IMPORTS, line 3)
- personal_results_model -> gui.impl.gen.view_models.views.battle_royale.battle_results.personal.battle_reward_item_model (IMPORTS, line 4)
- personal_results_model -> gui.impl.gen.view_models.views.battle_royale.battle_results.personal.stat_item_model (IMPORTS, line 5)
- personal_results_model.PersonalResultsModel -> ViewModel (INHERITS, line 7)

## Function and method calls

- PersonalResultsModel.__init__ -> super().__init__ (line 11)
- PersonalResultsModel.__init__ -> super (line 11)
- PersonalResultsModel.getFinishResultLabel -> self._getResource (line 14)
- PersonalResultsModel.setFinishResultLabel -> self._setResource (line 17)
- PersonalResultsModel.getStatsList -> self._getArray (line 20)
- PersonalResultsModel.setStatsList -> self._setArray (line 23)
- PersonalResultsModel.getBattleRewardsList -> self._getArray (line 30)
- PersonalResultsModel.setBattleRewardsList -> self._setArray (line 33)
- PersonalResultsModel.getBattleRewardsListWithPremium -> self._getArray (line 40)
- PersonalResultsModel.setBattleRewardsListWithPremium -> self._setArray (line 43)
- PersonalResultsModel._initialize -> super()._initialize (line 50)
- PersonalResultsModel._initialize -> super (line 50)
- PersonalResultsModel._initialize -> self._addResourceProperty (line 51)
- PersonalResultsModel._initialize -> R.invalid (line 51)
- PersonalResultsModel._initialize -> self._addArrayProperty (line 52)
- PersonalResultsModel._initialize -> Array (line 52)
- PersonalResultsModel._initialize -> self._addArrayProperty (line 53)
- PersonalResultsModel._initialize -> Array (line 53)
- PersonalResultsModel._initialize -> self._addArrayProperty (line 54)
- PersonalResultsModel._initialize -> Array (line 54)

## Attribute access

- super().__init__ [LOAD] (line 11)
- self._getResource [LOAD] (line 14)
- self._setResource [LOAD] (line 17)
- self._getArray [LOAD] (line 20)
- self._setArray [LOAD] (line 23)
- self._getArray [LOAD] (line 30)
- self._setArray [LOAD] (line 33)
- self._getArray [LOAD] (line 40)
- self._setArray [LOAD] (line 43)
- super()._initialize [LOAD] (line 50)
- self._addResourceProperty [LOAD] (line 51)
- R.invalid [LOAD] (line 51)
- self._addArrayProperty [LOAD] (line 52)
- self._addArrayProperty [LOAD] (line 53)
- self._addArrayProperty [LOAD] (line 54)

## Control flow and exception handling

- RETURN in PersonalResultsModel.getFinishResultLabel (line 14)
- RETURN in PersonalResultsModel.getStatsList (line 20)
- RETURN in PersonalResultsModel.getStatsListType (line 27)
- RETURN in PersonalResultsModel.getBattleRewardsList (line 30)
- RETURN in PersonalResultsModel.getBattleRewardsListType (line 37)
- RETURN in PersonalResultsModel.getBattleRewardsListWithPremium (line 40)
- RETURN in PersonalResultsModel.getBattleRewardsListWithPremiumType (line 47)

## Name references

- super in PersonalResultsModel.__init__ (line 11)
- PersonalResultsModel in PersonalResultsModel.__init__ (line 11)
- self in PersonalResultsModel.__init__ (line 11)
- properties in PersonalResultsModel.__init__ (line 11)
- commands in PersonalResultsModel.__init__ (line 11)
- self in PersonalResultsModel.getFinishResultLabel (line 14)
- self in PersonalResultsModel.setFinishResultLabel (line 17)
- value in PersonalResultsModel.setFinishResultLabel (line 17)
- self in PersonalResultsModel.getStatsList (line 20)
- self in PersonalResultsModel.setStatsList (line 23)
- value in PersonalResultsModel.setStatsList (line 23)
- StatItemModel in PersonalResultsModel.getStatsListType (line 27)
- self in PersonalResultsModel.getBattleRewardsList (line 30)
- self in PersonalResultsModel.setBattleRewardsList (line 33)
- value in PersonalResultsModel.setBattleRewardsList (line 33)
- BattleRewardItemModel in PersonalResultsModel.getBattleRewardsListType (line 37)
- self in PersonalResultsModel.getBattleRewardsListWithPremium (line 40)
- self in PersonalResultsModel.setBattleRewardsListWithPremium (line 43)
- value in PersonalResultsModel.setBattleRewardsListWithPremium (line 43)
- BattleRewardItemModel in PersonalResultsModel.getBattleRewardsListWithPremiumType (line 47)
- super in PersonalResultsModel._initialize (line 50)
- PersonalResultsModel in PersonalResultsModel._initialize (line 50)
- self in PersonalResultsModel._initialize (line 50)
- self in PersonalResultsModel._initialize (line 51)
- R in PersonalResultsModel._initialize (line 51)
- self in PersonalResultsModel._initialize (line 52)
- Array in PersonalResultsModel._initialize (line 52)
- self in PersonalResultsModel._initialize (line 53)
- Array in PersonalResultsModel._initialize (line 53)
- self in PersonalResultsModel._initialize (line 54)
- Array in PersonalResultsModel._initialize (line 54)
