# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_reward_view_model.py
- Source type: loose
- Package: 
- SHA-1: 8ff6a05f20473983fb96162a19235bd7a0f2535c
- Status: **SOURCE_PARSED**
- Module: battle_matters_main_reward_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- BattleMattersMainRewardViewModel — class (line 5)
  - Bases: ViewModel
- BattleMattersMainRewardViewModel.__slots__ — assignment (line 6)
- BattleMattersMainRewardViewModel.__init__ — method (line 8)
  - Arguments: self; properties; commands
  - Defaults: Num(n=1); Num(n=4)
- BattleMattersMainRewardViewModel.getVehicles — method (line 11)
  - Arguments: self
- BattleMattersMainRewardViewModel.setVehicles — method (line 14)
  - Arguments: self; value
- BattleMattersMainRewardViewModel.getVehiclesType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- BattleMattersMainRewardViewModel._initialize — method (line 21)
  - Arguments: self

## Imports and inheritance

- battle_matters_main_reward_view_model -> frameworks.wulf (IMPORTS, line 2)
- battle_matters_main_reward_view_model -> gui.impl.gen.view_models.views.lobby.battle_matters.battle_matters_vehicle_model (IMPORTS, line 3)
- battle_matters_main_reward_view_model.BattleMattersMainRewardViewModel -> ViewModel (INHERITS, line 5)

## Function and method calls

- BattleMattersMainRewardViewModel.__init__ -> super().__init__ (line 9)
- BattleMattersMainRewardViewModel.__init__ -> super (line 9)
- BattleMattersMainRewardViewModel.getVehicles -> self._getArray (line 12)
- BattleMattersMainRewardViewModel.setVehicles -> self._setArray (line 15)
- BattleMattersMainRewardViewModel._initialize -> super()._initialize (line 22)
- BattleMattersMainRewardViewModel._initialize -> super (line 22)
- BattleMattersMainRewardViewModel._initialize -> self._addArrayProperty (line 23)
- BattleMattersMainRewardViewModel._initialize -> Array (line 23)
- BattleMattersMainRewardViewModel._initialize -> self._addCommand (line 24)
- BattleMattersMainRewardViewModel._initialize -> self._addCommand (line 25)
- BattleMattersMainRewardViewModel._initialize -> self._addCommand (line 26)
- BattleMattersMainRewardViewModel._initialize -> self._addCommand (line 27)

## Attribute access

- super().__init__ [LOAD] (line 9)
- self._getArray [LOAD] (line 12)
- self._setArray [LOAD] (line 15)
- super()._initialize [LOAD] (line 22)
- self._addArrayProperty [LOAD] (line 23)
- self.onShowView [STORE] (line 24)
- self._addCommand [LOAD] (line 24)
- self.onPreview [STORE] (line 25)
- self._addCommand [LOAD] (line 25)
- self.onBack [STORE] (line 26)
- self._addCommand [LOAD] (line 26)
- self.onClose [STORE] (line 27)
- self._addCommand [LOAD] (line 27)

## Control flow and exception handling

- RETURN in BattleMattersMainRewardViewModel.getVehicles (line 12)
- RETURN in BattleMattersMainRewardViewModel.getVehiclesType (line 19)
- ATTRIBUTE_ASSIGNMENT in BattleMattersMainRewardViewModel._initialize (line 24)
- ATTRIBUTE_ASSIGNMENT in BattleMattersMainRewardViewModel._initialize (line 25)
- ATTRIBUTE_ASSIGNMENT in BattleMattersMainRewardViewModel._initialize (line 26)
- ATTRIBUTE_ASSIGNMENT in BattleMattersMainRewardViewModel._initialize (line 27)

## Name references

- super in BattleMattersMainRewardViewModel.__init__ (line 9)
- BattleMattersMainRewardViewModel in BattleMattersMainRewardViewModel.__init__ (line 9)
- self in BattleMattersMainRewardViewModel.__init__ (line 9)
- properties in BattleMattersMainRewardViewModel.__init__ (line 9)
- commands in BattleMattersMainRewardViewModel.__init__ (line 9)
- self in BattleMattersMainRewardViewModel.getVehicles (line 12)
- self in BattleMattersMainRewardViewModel.setVehicles (line 15)
- value in BattleMattersMainRewardViewModel.setVehicles (line 15)
- BattleMattersVehicleModel in BattleMattersMainRewardViewModel.getVehiclesType (line 19)
- super in BattleMattersMainRewardViewModel._initialize (line 22)
- BattleMattersMainRewardViewModel in BattleMattersMainRewardViewModel._initialize (line 22)
- self in BattleMattersMainRewardViewModel._initialize (line 22)
- self in BattleMattersMainRewardViewModel._initialize (line 23)
- Array in BattleMattersMainRewardViewModel._initialize (line 23)
- self in BattleMattersMainRewardViewModel._initialize (line 24)
- self in BattleMattersMainRewardViewModel._initialize (line 24)
- self in BattleMattersMainRewardViewModel._initialize (line 25)
- self in BattleMattersMainRewardViewModel._initialize (line 25)
- self in BattleMattersMainRewardViewModel._initialize (line 26)
- self in BattleMattersMainRewardViewModel._initialize (line 26)
- self in BattleMattersMainRewardViewModel._initialize (line 27)
- self in BattleMattersMainRewardViewModel._initialize (line 27)
