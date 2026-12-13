# Static script analysis

- Source: scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/seniority_awards_vehicles_view_model.pyc
- Source type: loose
- Package: 
- SHA-1: 7683fad9aa8a6656a9c42c7926136729c3d94cf4
- Status: **BYTECODE_DECOMPILED**
- Module: seniority_awards_vehicles_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ViewState — class (line 7)
  - Bases: Enum
- ViewState.SELECTION — assignment (line 8)
- ViewState.VIEW_REWARD_AFTER_SELECTION — assignment (line 9)
- ViewState.VIEW_REWARD — assignment (line 10)
- SeniorityAwardsVehiclesViewModel — class (line 13)
  - Bases: ViewModel
- SeniorityAwardsVehiclesViewModel.__slots__ — assignment (line 14)
- SeniorityAwardsVehiclesViewModel.__init__ — method (line 16)
  - Arguments: self; properties; commands
  - Defaults: Num(n=11); Num(n=5)
- SeniorityAwardsVehiclesViewModel.getCategory — method (line 19)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setCategory — method (line 22)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getMaxCategory — method (line 25)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setMaxCategory — method (line 28)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen — method (line 31)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen — method (line 34)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getYears — method (line 37)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setYears — method (line 40)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getVehicles — method (line 43)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setVehicles — method (line 46)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getVehiclesType — staticmethod (line 49)
  - Decorators: Name(id='staticmethod', ctx=Load())
- SeniorityAwardsVehiclesViewModel.getViewState — method (line 53)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setViewState — method (line 56)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount — method (line 59)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount — method (line 62)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount — method (line 65)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount — method (line 68)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getShopOnOpenState — method (line 71)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setShopOnOpenState — method (line 74)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getIsInitialFlow — method (line 77)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setIsInitialFlow — method (line 80)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable — method (line 83)
  - Arguments: self
- SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable — method (line 86)
  - Arguments: self; value
- SeniorityAwardsVehiclesViewModel._initialize — method (line 89)
  - Arguments: self

## Imports and inheritance

- seniority_awards_vehicles_view_model -> enum (IMPORTS, line 2)
- seniority_awards_vehicles_view_model -> gui.impl.gen.view_models.views.lobby.seniority_awards.enums (IMPORTS, line 3)
- seniority_awards_vehicles_view_model -> frameworks.wulf (IMPORTS, line 4)
- seniority_awards_vehicles_view_model -> gui.impl.gen.view_models.views.lobby.seniority_awards.seniority_awards_vehicle_model (IMPORTS, line 5)
- seniority_awards_vehicles_view_model.ViewState -> Enum (INHERITS, line 7)
- seniority_awards_vehicles_view_model.SeniorityAwardsVehiclesViewModel -> ViewModel (INHERITS, line 13)

## Function and method calls

- SeniorityAwardsVehiclesViewModel.__init__ -> super().__init__ (line 17)
- SeniorityAwardsVehiclesViewModel.__init__ -> super (line 17)
- SeniorityAwardsVehiclesViewModel.getCategory -> self._getString (line 20)
- SeniorityAwardsVehiclesViewModel.setCategory -> self._setString (line 23)
- SeniorityAwardsVehiclesViewModel.getMaxCategory -> self._getString (line 26)
- SeniorityAwardsVehiclesViewModel.setMaxCategory -> self._setString (line 29)
- SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen -> self._getBool (line 32)
- SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen -> self._setBool (line 35)
- SeniorityAwardsVehiclesViewModel.getYears -> self._getNumber (line 38)
- SeniorityAwardsVehiclesViewModel.setYears -> self._setNumber (line 41)
- SeniorityAwardsVehiclesViewModel.getVehicles -> self._getArray (line 44)
- SeniorityAwardsVehiclesViewModel.setVehicles -> self._setArray (line 47)
- SeniorityAwardsVehiclesViewModel.getViewState -> ViewState (line 54)
- SeniorityAwardsVehiclesViewModel.getViewState -> self._getString (line 54)
- SeniorityAwardsVehiclesViewModel.setViewState -> self._setString (line 57)
- SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount -> self._getNumber (line 60)
- SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount -> self._setNumber (line 63)
- SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount -> self._getNumber (line 66)
- SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount -> self._setNumber (line 69)
- SeniorityAwardsVehiclesViewModel.getShopOnOpenState -> ShopOnOpenState (line 72)
- SeniorityAwardsVehiclesViewModel.getShopOnOpenState -> self._getString (line 72)
- SeniorityAwardsVehiclesViewModel.setShopOnOpenState -> self._setString (line 75)
- SeniorityAwardsVehiclesViewModel.getIsInitialFlow -> self._getBool (line 78)
- SeniorityAwardsVehiclesViewModel.setIsInitialFlow -> self._setBool (line 81)
- SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable -> self._getBool (line 84)
- SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable -> self._setBool (line 87)
- SeniorityAwardsVehiclesViewModel._initialize -> super()._initialize (line 90)
- SeniorityAwardsVehiclesViewModel._initialize -> super (line 90)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addStringProperty (line 91)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addStringProperty (line 92)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addBoolProperty (line 93)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addNumberProperty (line 94)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addArrayProperty (line 95)
- SeniorityAwardsVehiclesViewModel._initialize -> Array (line 95)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addStringProperty (line 96)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addNumberProperty (line 97)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addNumberProperty (line 98)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addStringProperty (line 99)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addBoolProperty (line 100)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addBoolProperty (line 101)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addCommand (line 102)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addCommand (line 103)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addCommand (line 104)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addCommand (line 105)
- SeniorityAwardsVehiclesViewModel._initialize -> self._addCommand (line 106)

## Attribute access

- super().__init__ [LOAD] (line 17)
- self._getString [LOAD] (line 20)
- self._setString [LOAD] (line 23)
- self._getString [LOAD] (line 26)
- self._setString [LOAD] (line 29)
- self._getBool [LOAD] (line 32)
- self._setBool [LOAD] (line 35)
- self._getNumber [LOAD] (line 38)
- self._setNumber [LOAD] (line 41)
- self._getArray [LOAD] (line 44)
- self._setArray [LOAD] (line 47)
- self._getString [LOAD] (line 54)
- self._setString [LOAD] (line 57)
- value.value [LOAD] (line 57)
- self._getNumber [LOAD] (line 60)
- self._setNumber [LOAD] (line 63)
- self._getNumber [LOAD] (line 66)
- self._setNumber [LOAD] (line 69)
- self._getString [LOAD] (line 72)
- self._setString [LOAD] (line 75)
- value.value [LOAD] (line 75)
- self._getBool [LOAD] (line 78)
- self._setBool [LOAD] (line 81)
- self._getBool [LOAD] (line 84)
- self._setBool [LOAD] (line 87)
- super()._initialize [LOAD] (line 90)
- self._addStringProperty [LOAD] (line 91)
- self._addStringProperty [LOAD] (line 92)
- self._addBoolProperty [LOAD] (line 93)
- self._addNumberProperty [LOAD] (line 94)
- self._addArrayProperty [LOAD] (line 95)
- self._addStringProperty [LOAD] (line 96)
- ViewState.VIEW_REWARD.value [LOAD] (line 96)
- ViewState.VIEW_REWARD [LOAD] (line 96)
- self._addNumberProperty [LOAD] (line 97)
- self._addNumberProperty [LOAD] (line 98)
- self._addStringProperty [LOAD] (line 99)
- ShopOnOpenState.DISABLED.value [LOAD] (line 99)
- ShopOnOpenState.DISABLED [LOAD] (line 99)
- self._addBoolProperty [LOAD] (line 100)
- self._addBoolProperty [LOAD] (line 101)
- self.onMoreRewards [STORE] (line 102)
- self._addCommand [LOAD] (line 102)
- self.onGoToHangar [STORE] (line 103)
- self._addCommand [LOAD] (line 103)
- self.onClose [STORE] (line 104)
- self._addCommand [LOAD] (line 104)
- self.onSelectVehicleReward [STORE] (line 105)
- self._addCommand [LOAD] (line 105)
- self.onShopBtnClick [STORE] (line 106)
- self._addCommand [LOAD] (line 106)

## Control flow and exception handling

- RETURN in SeniorityAwardsVehiclesViewModel.getCategory (line 20)
- RETURN in SeniorityAwardsVehiclesViewModel.getMaxCategory (line 26)
- RETURN in SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen (line 32)
- RETURN in SeniorityAwardsVehiclesViewModel.getYears (line 38)
- RETURN in SeniorityAwardsVehiclesViewModel.getVehicles (line 44)
- RETURN in SeniorityAwardsVehiclesViewModel.getVehiclesType (line 51)
- RETURN in SeniorityAwardsVehiclesViewModel.getViewState (line 54)
- RETURN in SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount (line 60)
- RETURN in SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount (line 66)
- RETURN in SeniorityAwardsVehiclesViewModel.getShopOnOpenState (line 72)
- RETURN in SeniorityAwardsVehiclesViewModel.getIsInitialFlow (line 78)
- RETURN in SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable (line 84)
- ATTRIBUTE_ASSIGNMENT in SeniorityAwardsVehiclesViewModel._initialize (line 102)
- ATTRIBUTE_ASSIGNMENT in SeniorityAwardsVehiclesViewModel._initialize (line 103)
- ATTRIBUTE_ASSIGNMENT in SeniorityAwardsVehiclesViewModel._initialize (line 104)
- ATTRIBUTE_ASSIGNMENT in SeniorityAwardsVehiclesViewModel._initialize (line 105)
- ATTRIBUTE_ASSIGNMENT in SeniorityAwardsVehiclesViewModel._initialize (line 106)

## Name references

- super in SeniorityAwardsVehiclesViewModel.__init__ (line 17)
- SeniorityAwardsVehiclesViewModel in SeniorityAwardsVehiclesViewModel.__init__ (line 17)
- self in SeniorityAwardsVehiclesViewModel.__init__ (line 17)
- properties in SeniorityAwardsVehiclesViewModel.__init__ (line 17)
- commands in SeniorityAwardsVehiclesViewModel.__init__ (line 17)
- self in SeniorityAwardsVehiclesViewModel.getCategory (line 20)
- self in SeniorityAwardsVehiclesViewModel.setCategory (line 23)
- value in SeniorityAwardsVehiclesViewModel.setCategory (line 23)
- self in SeniorityAwardsVehiclesViewModel.getMaxCategory (line 26)
- self in SeniorityAwardsVehiclesViewModel.setMaxCategory (line 29)
- value in SeniorityAwardsVehiclesViewModel.setMaxCategory (line 29)
- self in SeniorityAwardsVehiclesViewModel.getShowWelcomeScreen (line 32)
- self in SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen (line 35)
- value in SeniorityAwardsVehiclesViewModel.setShowWelcomeScreen (line 35)
- self in SeniorityAwardsVehiclesViewModel.getYears (line 38)
- self in SeniorityAwardsVehiclesViewModel.setYears (line 41)
- value in SeniorityAwardsVehiclesViewModel.setYears (line 41)
- self in SeniorityAwardsVehiclesViewModel.getVehicles (line 44)
- self in SeniorityAwardsVehiclesViewModel.setVehicles (line 47)
- value in SeniorityAwardsVehiclesViewModel.setVehicles (line 47)
- SeniorityAwardsVehicleModel in SeniorityAwardsVehiclesViewModel.getVehiclesType (line 51)
- ViewState in SeniorityAwardsVehiclesViewModel.getViewState (line 54)
- self in SeniorityAwardsVehiclesViewModel.getViewState (line 54)
- self in SeniorityAwardsVehiclesViewModel.setViewState (line 57)
- value in SeniorityAwardsVehiclesViewModel.setViewState (line 57)
- self in SeniorityAwardsVehiclesViewModel.getAvailableRewardsCount (line 60)
- self in SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount (line 63)
- value in SeniorityAwardsVehiclesViewModel.setAvailableRewardsCount (line 63)
- self in SeniorityAwardsVehiclesViewModel.getSpecialCurrencyCount (line 66)
- self in SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount (line 69)
- value in SeniorityAwardsVehiclesViewModel.setSpecialCurrencyCount (line 69)
- ShopOnOpenState in SeniorityAwardsVehiclesViewModel.getShopOnOpenState (line 72)
- self in SeniorityAwardsVehiclesViewModel.getShopOnOpenState (line 72)
- self in SeniorityAwardsVehiclesViewModel.setShopOnOpenState (line 75)
- value in SeniorityAwardsVehiclesViewModel.setShopOnOpenState (line 75)
- self in SeniorityAwardsVehiclesViewModel.getIsInitialFlow (line 78)
- self in SeniorityAwardsVehiclesViewModel.setIsInitialFlow (line 81)
- value in SeniorityAwardsVehiclesViewModel.setIsInitialFlow (line 81)
- self in SeniorityAwardsVehiclesViewModel.getIsOtgRewardsAvailable (line 84)
- self in SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable (line 87)
- value in SeniorityAwardsVehiclesViewModel.setIsOtgRewardsAvailable (line 87)
- super in SeniorityAwardsVehiclesViewModel._initialize (line 90)
- SeniorityAwardsVehiclesViewModel in SeniorityAwardsVehiclesViewModel._initialize (line 90)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 90)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 91)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 92)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 93)
- False in SeniorityAwardsVehiclesViewModel._initialize (line 93)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 94)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 95)
- Array in SeniorityAwardsVehiclesViewModel._initialize (line 95)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 96)
- ViewState in SeniorityAwardsVehiclesViewModel._initialize (line 96)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 97)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 98)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 99)
- ShopOnOpenState in SeniorityAwardsVehiclesViewModel._initialize (line 99)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 100)
- False in SeniorityAwardsVehiclesViewModel._initialize (line 100)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 101)
- False in SeniorityAwardsVehiclesViewModel._initialize (line 101)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 102)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 102)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 103)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 103)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 104)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 104)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 105)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 105)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 106)
- self in SeniorityAwardsVehiclesViewModel._initialize (line 106)
