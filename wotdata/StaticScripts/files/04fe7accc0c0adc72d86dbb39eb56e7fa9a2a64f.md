# Static script analysis

- Source: scripts/client/one_time_gift/gui/impl/gen/view_models/views/lobby/one_time_gift_reward_view_model.py
- Source type: loose
- Package: 
- SHA-1: 38b86f3e49167f81efa4e1db911dab9e422cf7c2
- Status: **SOURCE_PARSED**
- Module: one_time_gift_reward_view_model

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- RewardType — class (line 7)
  - Bases: Enum
- RewardType.BRANCH_REWARD — assignment (line 8)
- RewardType.COLLECTORS_COMPENSATION_REWARD — assignment (line 9)
- RewardType.BONUS_VEHICLES_REWARD — assignment (line 10)
- RewardType.ADDITIONAL_REWARD — assignment (line 11)
- RewardType.WDR_COMPENSATION — assignment (line 12)
- OneTimeGiftRewardViewModel — class (line 15)
  - Bases: AwardsViewModel
- OneTimeGiftRewardViewModel.__slots__ — assignment (line 16)
- OneTimeGiftRewardViewModel.__init__ — method (line 18)
  - Arguments: self; properties; commands
  - Defaults: Num(n=13); Num(n=4)
- OneTimeGiftRewardViewModel.vehicleRewards — property (line 21)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- OneTimeGiftRewardViewModel.getVehicleRewardsType — staticmethod (line 25)
  - Decorators: Name(id='staticmethod', ctx=Load())
- OneTimeGiftRewardViewModel.getRewardType — method (line 29)
  - Arguments: self
- OneTimeGiftRewardViewModel.setRewardType — method (line 32)
  - Arguments: self; value
- OneTimeGiftRewardViewModel.getBoxRewardsCount — method (line 35)
  - Arguments: self
- OneTimeGiftRewardViewModel.setBoxRewardsCount — method (line 38)
  - Arguments: self; value
- OneTimeGiftRewardViewModel.getWdrCoinCount — method (line 41)
  - Arguments: self
- OneTimeGiftRewardViewModel.setWdrCoinCount — method (line 44)
  - Arguments: self; value
- OneTimeGiftRewardViewModel._initialize — method (line 47)
  - Arguments: self

## Imports and inheritance

- one_time_gift_reward_view_model -> enum (IMPORTS, line 2)
- one_time_gift_reward_view_model -> gui.impl.wrappers.user_list_model (IMPORTS, line 3)
- one_time_gift_reward_view_model -> one_time_gift.gui.impl.gen.view_models.views.lobby.vehicle_bonus_model (IMPORTS, line 4)
- one_time_gift_reward_view_model -> gui.impl.gen.view_models.views.lobby.common.awards_view_model (IMPORTS, line 5)
- one_time_gift_reward_view_model.RewardType -> Enum (INHERITS, line 7)
- one_time_gift_reward_view_model.OneTimeGiftRewardViewModel -> AwardsViewModel (INHERITS, line 15)

## Function and method calls

- OneTimeGiftRewardViewModel.__init__ -> super().__init__ (line 19)
- OneTimeGiftRewardViewModel.__init__ -> super (line 19)
- OneTimeGiftRewardViewModel.vehicleRewards -> self._getViewModel (line 23)
- OneTimeGiftRewardViewModel.getRewardType -> RewardType (line 30)
- OneTimeGiftRewardViewModel.getRewardType -> self._getString (line 30)
- OneTimeGiftRewardViewModel.setRewardType -> self._setString (line 33)
- OneTimeGiftRewardViewModel.getBoxRewardsCount -> self._getNumber (line 36)
- OneTimeGiftRewardViewModel.setBoxRewardsCount -> self._setNumber (line 39)
- OneTimeGiftRewardViewModel.getWdrCoinCount -> self._getNumber (line 42)
- OneTimeGiftRewardViewModel.setWdrCoinCount -> self._setNumber (line 45)
- OneTimeGiftRewardViewModel._initialize -> super()._initialize (line 48)
- OneTimeGiftRewardViewModel._initialize -> super (line 48)
- OneTimeGiftRewardViewModel._initialize -> self._addViewModelProperty (line 49)
- OneTimeGiftRewardViewModel._initialize -> UserListModel (line 49)
- OneTimeGiftRewardViewModel._initialize -> self._addStringProperty (line 50)
- OneTimeGiftRewardViewModel._initialize -> self._addNumberProperty (line 51)
- OneTimeGiftRewardViewModel._initialize -> self._addNumberProperty (line 52)
- OneTimeGiftRewardViewModel._initialize -> self._addCommand (line 53)

## Attribute access

- super().__init__ [LOAD] (line 19)
- self._getViewModel [LOAD] (line 23)
- self._getString [LOAD] (line 30)
- self._setString [LOAD] (line 33)
- value.value [LOAD] (line 33)
- self._getNumber [LOAD] (line 36)
- self._setNumber [LOAD] (line 39)
- self._getNumber [LOAD] (line 42)
- self._setNumber [LOAD] (line 45)
- super()._initialize [LOAD] (line 48)
- self._addViewModelProperty [LOAD] (line 49)
- self._addStringProperty [LOAD] (line 50)
- self._addNumberProperty [LOAD] (line 51)
- self._addNumberProperty [LOAD] (line 52)
- self.onShopBtnClick [STORE] (line 53)
- self._addCommand [LOAD] (line 53)

## Control flow and exception handling

- RETURN in OneTimeGiftRewardViewModel.vehicleRewards (line 23)
- RETURN in OneTimeGiftRewardViewModel.getVehicleRewardsType (line 27)
- RETURN in OneTimeGiftRewardViewModel.getRewardType (line 30)
- RETURN in OneTimeGiftRewardViewModel.getBoxRewardsCount (line 36)
- RETURN in OneTimeGiftRewardViewModel.getWdrCoinCount (line 42)
- ATTRIBUTE_ASSIGNMENT in OneTimeGiftRewardViewModel._initialize (line 53)

## Name references

- super in OneTimeGiftRewardViewModel.__init__ (line 19)
- OneTimeGiftRewardViewModel in OneTimeGiftRewardViewModel.__init__ (line 19)
- self in OneTimeGiftRewardViewModel.__init__ (line 19)
- properties in OneTimeGiftRewardViewModel.__init__ (line 19)
- commands in OneTimeGiftRewardViewModel.__init__ (line 19)
- self in OneTimeGiftRewardViewModel.vehicleRewards (line 23)
- VehicleBonusModel in OneTimeGiftRewardViewModel.getVehicleRewardsType (line 27)
- RewardType in OneTimeGiftRewardViewModel.getRewardType (line 30)
- self in OneTimeGiftRewardViewModel.getRewardType (line 30)
- self in OneTimeGiftRewardViewModel.setRewardType (line 33)
- value in OneTimeGiftRewardViewModel.setRewardType (line 33)
- self in OneTimeGiftRewardViewModel.getBoxRewardsCount (line 36)
- self in OneTimeGiftRewardViewModel.setBoxRewardsCount (line 39)
- value in OneTimeGiftRewardViewModel.setBoxRewardsCount (line 39)
- self in OneTimeGiftRewardViewModel.getWdrCoinCount (line 42)
- self in OneTimeGiftRewardViewModel.setWdrCoinCount (line 45)
- value in OneTimeGiftRewardViewModel.setWdrCoinCount (line 45)
- super in OneTimeGiftRewardViewModel._initialize (line 48)
- OneTimeGiftRewardViewModel in OneTimeGiftRewardViewModel._initialize (line 48)
- self in OneTimeGiftRewardViewModel._initialize (line 48)
- self in OneTimeGiftRewardViewModel._initialize (line 49)
- UserListModel in OneTimeGiftRewardViewModel._initialize (line 49)
- self in OneTimeGiftRewardViewModel._initialize (line 50)
- self in OneTimeGiftRewardViewModel._initialize (line 51)
- self in OneTimeGiftRewardViewModel._initialize (line 52)
- self in OneTimeGiftRewardViewModel._initialize (line 53)
- self in OneTimeGiftRewardViewModel._initialize (line 53)
