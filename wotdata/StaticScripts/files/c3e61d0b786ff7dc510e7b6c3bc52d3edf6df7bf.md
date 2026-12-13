# Static script analysis

- Source: scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.pyc
- Source type: loose
- Package: 
- SHA-1: 0b107ab84b68fa5870480a7bea35c8ca910cbf2b
- Status: **BYTECODE_DECOMPILED**
- Module: receiving_rewards_model

Static evidence does not prove runtime loading, reachability or safety.

## Bytecode decompilation

- Status: success
- Code: OK
- Message: Bytecode statically decompiled; output was not executed.
- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- ReceivingRewardsModel — class (line 7)
  - Bases: NotificationBaseModel
- ReceivingRewardsModel.__slots__ — assignment (line 8)
- ReceivingRewardsModel.__init__ — method (line 10)
  - Arguments: self; properties; commands
  - Defaults: Num(n=6); Num(n=1)
- ReceivingRewardsModel.rewards — property (line 13)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ReceivingRewardsModel.getRewardsType — staticmethod (line 17)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ReceivingRewardsModel.hugeRewards — property (line 21)
  - Arguments: self
  - Decorators: Name(id='property', ctx=Load())
- ReceivingRewardsModel.getHugeRewardsType — staticmethod (line 25)
  - Decorators: Name(id='staticmethod', ctx=Load())
- ReceivingRewardsModel.getIsButtonDisabled — method (line 29)
  - Arguments: self
- ReceivingRewardsModel.setIsButtonDisabled — method (line 32)
  - Arguments: self; value
- ReceivingRewardsModel.getLevel — method (line 35)
  - Arguments: self
- ReceivingRewardsModel.setLevel — method (line 38)
  - Arguments: self; value
- ReceivingRewardsModel.getButtonAction — method (line 41)
  - Arguments: self
- ReceivingRewardsModel.setButtonAction — method (line 44)
  - Arguments: self; value
- ReceivingRewardsModel._initialize — method (line 47)
  - Arguments: self

## Imports and inheritance

- receiving_rewards_model -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.ho_constants (IMPORTS, line 2)
- receiving_rewards_model -> gui.impl.wrappers.user_list_model (IMPORTS, line 3)
- receiving_rewards_model -> gui.impl.gen.view_models.common.notification_base_model (IMPORTS, line 4)
- receiving_rewards_model -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.ho_reward_notification_model (IMPORTS, line 5)
- receiving_rewards_model.ReceivingRewardsModel -> NotificationBaseModel (INHERITS, line 7)

## Function and method calls

- ReceivingRewardsModel.__init__ -> super().__init__ (line 11)
- ReceivingRewardsModel.__init__ -> super (line 11)
- ReceivingRewardsModel.rewards -> self._getViewModel (line 15)
- ReceivingRewardsModel.hugeRewards -> self._getViewModel (line 23)
- ReceivingRewardsModel.getIsButtonDisabled -> self._getBool (line 30)
- ReceivingRewardsModel.setIsButtonDisabled -> self._setBool (line 33)
- ReceivingRewardsModel.getLevel -> self._getNumber (line 36)
- ReceivingRewardsModel.setLevel -> self._setNumber (line 39)
- ReceivingRewardsModel.getButtonAction -> ButtonActionType (line 42)
- ReceivingRewardsModel.getButtonAction -> self._getString (line 42)
- ReceivingRewardsModel.setButtonAction -> self._setString (line 45)
- ReceivingRewardsModel._initialize -> super()._initialize (line 48)
- ReceivingRewardsModel._initialize -> super (line 48)
- ReceivingRewardsModel._initialize -> self._addViewModelProperty (line 49)
- ReceivingRewardsModel._initialize -> UserListModel (line 49)
- ReceivingRewardsModel._initialize -> self._addViewModelProperty (line 50)
- ReceivingRewardsModel._initialize -> UserListModel (line 50)
- ReceivingRewardsModel._initialize -> self._addBoolProperty (line 51)
- ReceivingRewardsModel._initialize -> self._addNumberProperty (line 52)
- ReceivingRewardsModel._initialize -> self._addStringProperty (line 53)
- ReceivingRewardsModel._initialize -> self._addCommand (line 54)

## Attribute access

- super().__init__ [LOAD] (line 11)
- self._getViewModel [LOAD] (line 15)
- self._getViewModel [LOAD] (line 23)
- self._getBool [LOAD] (line 30)
- self._setBool [LOAD] (line 33)
- self._getNumber [LOAD] (line 36)
- self._setNumber [LOAD] (line 39)
- self._getString [LOAD] (line 42)
- self._setString [LOAD] (line 45)
- value.value [LOAD] (line 45)
- super()._initialize [LOAD] (line 48)
- self._addViewModelProperty [LOAD] (line 49)
- self._addViewModelProperty [LOAD] (line 50)
- self._addBoolProperty [LOAD] (line 51)
- self._addNumberProperty [LOAD] (line 52)
- self._addStringProperty [LOAD] (line 53)
- self.onClick [STORE] (line 54)
- self._addCommand [LOAD] (line 54)

## Control flow and exception handling

- RETURN in ReceivingRewardsModel.rewards (line 15)
- RETURN in ReceivingRewardsModel.getRewardsType (line 19)
- RETURN in ReceivingRewardsModel.hugeRewards (line 23)
- RETURN in ReceivingRewardsModel.getHugeRewardsType (line 27)
- RETURN in ReceivingRewardsModel.getIsButtonDisabled (line 30)
- RETURN in ReceivingRewardsModel.getLevel (line 36)
- RETURN in ReceivingRewardsModel.getButtonAction (line 42)
- ATTRIBUTE_ASSIGNMENT in ReceivingRewardsModel._initialize (line 54)

## Name references

- super in ReceivingRewardsModel.__init__ (line 11)
- ReceivingRewardsModel in ReceivingRewardsModel.__init__ (line 11)
- self in ReceivingRewardsModel.__init__ (line 11)
- properties in ReceivingRewardsModel.__init__ (line 11)
- commands in ReceivingRewardsModel.__init__ (line 11)
- self in ReceivingRewardsModel.rewards (line 15)
- HoRewardNotificationModel in ReceivingRewardsModel.getRewardsType (line 19)
- self in ReceivingRewardsModel.hugeRewards (line 23)
- HoRewardNotificationModel in ReceivingRewardsModel.getHugeRewardsType (line 27)
- self in ReceivingRewardsModel.getIsButtonDisabled (line 30)
- self in ReceivingRewardsModel.setIsButtonDisabled (line 33)
- value in ReceivingRewardsModel.setIsButtonDisabled (line 33)
- self in ReceivingRewardsModel.getLevel (line 36)
- self in ReceivingRewardsModel.setLevel (line 39)
- value in ReceivingRewardsModel.setLevel (line 39)
- ButtonActionType in ReceivingRewardsModel.getButtonAction (line 42)
- self in ReceivingRewardsModel.getButtonAction (line 42)
- self in ReceivingRewardsModel.setButtonAction (line 45)
- value in ReceivingRewardsModel.setButtonAction (line 45)
- super in ReceivingRewardsModel._initialize (line 48)
- ReceivingRewardsModel in ReceivingRewardsModel._initialize (line 48)
- self in ReceivingRewardsModel._initialize (line 48)
- self in ReceivingRewardsModel._initialize (line 49)
- UserListModel in ReceivingRewardsModel._initialize (line 49)
- self in ReceivingRewardsModel._initialize (line 50)
- UserListModel in ReceivingRewardsModel._initialize (line 50)
- self in ReceivingRewardsModel._initialize (line 51)
- False in ReceivingRewardsModel._initialize (line 51)
- self in ReceivingRewardsModel._initialize (line 52)
- self in ReceivingRewardsModel._initialize (line 53)
- self in ReceivingRewardsModel._initialize (line 54)
- self in ReceivingRewardsModel._initialize (line 54)
