# last_stand.gui.impl.lobby.platoon_members_view runtime API

- Module: last_stand.gui.impl.lobby.platoon_members_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:47Z
- Symbols: 222
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.platoon_members_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BonusState", 
    "CURRENT_QUEUE_TYPE_KEY", 
    "ChatSubview", 
    "DEFAULT_UNIT_DIFFICULTY_LEVELS", 
    "DifficultyDropdownItemModel", 
    "DifficultyLevel", 
    "ExtMembersView", 
    "ExtMembersWindowModel", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "IUnitListener", 
    "PREBATTLE_ACTION_NAME", 
    "PrebattleTypes", 
    "QUEUE_TYPE_TO_DIFFICULTY_LEVEL", 
    "R", 
    "SlotModel", 
    "SquadActionButtonStateVO", 
    "SquadMembersView", 
    "UNIT_DIFFICULTY_LEVELS_KEY", 
    "UNIT_LS_EXTRA_DATA_KEY", 
    "UNIT_RESTRICTION", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "closeViewsByID", 
    "dependency", 
    "getPlatoonSlotsData", 
    "i18n", 
    "isViewLoaded", 
    "slotsPlayerSortKey", 
    "viewvalues"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.BonusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.CURRENT_QUEUE_TYPE_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_ChatSubview__addListeners", 
    "_ChatSubview__addMessage", 
    "_ChatSubview__anonymizerController", 
    "_ChatSubview__clearMessages", 
    "_ChatSubview__onAnonymizerStateChanged", 
    "_ChatSubview__onChannelControllerChanged", 
    "_ChatSubview__onInputCleared", 
    "_ChatSubview__onSend", 
    "_ChatSubview__platoonCtrl", 
    "_ChatSubview__removeListeners", 
    "_ChatSubview__updateHeaderText", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "addMessageToView", 
    "onChannelControllerInited", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__clearMessages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged

- Kind: method
- Signature: (self, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged

- Kind: method
- Signature: (self, channelController)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelController"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onInputCleared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onSend

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.addMessageToView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "message", 
      "isHistoryMessage"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.onChannelControllerInited

- Kind: method
- Signature: (self, channelCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channelCtrl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/subview/platoon_chat_subview.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ChatSubview"
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getId", 
    "getIsDisabled", 
    "getLabel", 
    "getShowWarningIcon", 
    "setId", 
    "setIsDisabled", 
    "setLabel", 
    "setShowWarningIcon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getShowWarningIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setShowWarningIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/difficulty_dropdown_item_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_DROPDOWN_ORDER", 
    "_ExtMembersView__addPlayerDifficultyLevelNotification", 
    "_ExtMembersView__changeDifficulty", 
    "_ExtMembersView__getOrderedDropdownLevelsList", 
    "_ExtMembersView__initDifficultyDropdown", 
    "_ExtMembersView__isAvailableLevelForPlayers", 
    "_ExtMembersView__selectedLevel", 
    "_ExtMembersView__updateDropdownState", 
    "_ExtMembersView__updateLevelStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviews", 
    "_createHeaderInfoTooltip", 
    "_difficultyCtrl", 
    "_getActionButtonStateInfo", 
    "_getBonusState", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlots", 
    "_initWindowModeSpecificData", 
    "_layoutID", 
    "_onLoading", 
    "_onSwitchReady", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_slotModelClass", 
    "_updateCommandersDifficultyLevel", 
    "_updateFindPlayersButton", 
    "_updateMembers", 
    "_viewModelClass", 
    "getPrebattleType", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged"
  ], 
  "bases": [
    "gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__addPlayerDifficultyLevelNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "pInfo", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__changeDifficulty

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__getOrderedDropdownLevelsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__initDifficultyDropdown

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__isAvailableLevelForPlayers

- Kind: method
- Signature: (self, levelInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__selectedLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateDropdownState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateLevelStatus

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._createHeaderInfoTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getBonusState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._hasFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateCommandersDifficultyLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/platoon_members_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "eventDifficulty", 
    "getEventDifficultyType", 
    "getHasFreeSlots", 
    "getIsCommander", 
    "getIsInSearch", 
    "getSelectedDifficulty", 
    "getSelectionDisabled", 
    "setHasFreeSlots", 
    "setIsCommander", 
    "setIsInSearch", 
    "setSelectedDifficulty", 
    "setSelectionDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.eventDifficulty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getEventDifficultyType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getHasFreeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectedDifficulty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectionDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setHasFreeSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsCommander

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsInSearch

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectedDifficulty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectionDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/ext_members_window_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "errorCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extra"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "timeLeft"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pInfo", 
      "pPermissions"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flags"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "opCode", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.IUnitListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "vInfos"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/unit/listener.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LASTSTAND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getErrorType", 
    "getEstimatedTime", 
    "getInfoText", 
    "getIsDisabled", 
    "getIsEmpty", 
    "getIsInBattle", 
    "getIsSearching", 
    "getPlayerType", 
    "getPrebattleType", 
    "getSearchStartTime", 
    "getSlotId", 
    "getSlotLabelElements", 
    "getSlotLabelElementsType", 
    "player", 
    "setErrorType", 
    "setEstimatedTime", 
    "setInfoText", 
    "setIsDisabled", 
    "setIsEmpty", 
    "setIsInBattle", 
    "setIsSearching", 
    "setPrebattleType", 
    "setSearchStartTime", 
    "setSlotId", 
    "setSlotLabelElements"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getErrorType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getEstimatedTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getInfoText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsInBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsSearching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPlayerType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSearchStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElementsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel"
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setErrorType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setEstimatedTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setInfoText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsEmpty

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsInBattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsSearching

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setPrebattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSearchStartTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotLabelElements

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/platoon/slot_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getArenaStateStr", 
    "_getIdleStateStr", 
    "_getLabel", 
    "_getReadyValidInSlotStateStr", 
    "_isEnabled"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._isEnabled

- Kind: method
- Signature: (self, isValid, restriction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isValid", 
      "restriction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/squad_action_button_state_vo.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "_SquadMembersView__getActionButtonStateVO", 
    "_SquadMembersView__getClientID", 
    "_SquadMembersView__handleSetPrebattleCoolDown", 
    "_SquadMembersView__onAvailableTiersForSearchChanged", 
    "_SquadMembersView__onFocusChange", 
    "_SquadMembersView__onMinimized", 
    "_SquadMembersView__onPlayerSpeaking", 
    "_SquadMembersView__onServerSettingsChange", 
    "_SquadMembersView__onStatusChangedContextMenu", 
    "_SquadMembersView__onUserActionReceived", 
    "_SquadMembersView__onUsersReceived", 
    "_SquadMembersView__setPreBattleCarouselFocus", 
    "_SquadMembersView__setPreBattleCarouselOpened", 
    "_SquadMembersView__updateVoiceChatToggleState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSubviewToLayout", 
    "_addSubviews", 
    "_convertSlotLabelData", 
    "_createPremiumBonusModel", 
    "_createXpBonusModel", 
    "_eventsCache", 
    "_finalize", 
    "_getActionButtonStateInfo", 
    "_getEstimatedTimeInQueue", 
    "_getIsVehiclePremium", 
    "_getLayoutStyle", 
    "_getPlatoonSlotsData", 
    "_getTitle", 
    "_getWTRStatus", 
    "_getWindowInfoTooltipHeaderAndBody", 
    "_hasFreeSlot", 
    "_initWindowData", 
    "_initWindowModeSpecificData", 
    "_initialize", 
    "_isCommander", 
    "_itemsCache", 
    "_layoutID", 
    "_lobbyContext", 
    "_onFindPlayers", 
    "_onHidden", 
    "_onInviteFriends", 
    "_onLeavePlatoon", 
    "_onLoading", 
    "_onShown", 
    "_onSwitchReady", 
    "_onToggleMuteAll", 
    "_platoonCtrl", 
    "_prebattleType", 
    "_removeListeners", 
    "_setBonusInformation", 
    "_setHeaderBg", 
    "_setModeSlotSpecificData", 
    "_setNoBonusInformation", 
    "_setPlayerData", 
    "_setVehicleData", 
    "_slotModelClass", 
    "_updateButtons", 
    "_updateFindPlayersButton", 
    "_updateHeader", 
    "_updateMembers", 
    "_updateReadyButton", 
    "_viewModelClass", 
    "bwProto", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTipContent", 
    "getPrbEntityType", 
    "getPrebattleType", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking

- Kind: method
- Signature: (self, accountDBID, isSpeak)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "accountDBID", 
      "isSpeak"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 758, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu

- Kind: method
- Signature: (self, windowStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "windowStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived

- Kind: method
- Signature: (self, _, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus

- Kind: method
- Signature: (self, isFocusIn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFocusIn"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened

- Kind: method
- Signature: (self, isWindowOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWindowOpened"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviewToLayout

- Kind: method
- Signature: (self, subview)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subview"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._convertSlotLabelData

- Kind: method
- Signature: (slotLabelArray, slotLabelHtml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotLabelArray", 
      "slotLabelHtml"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createPremiumBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createXpBonusModel

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getActionButtonStateInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getIsVehiclePremium

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getLayoutStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWTRStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowModeSpecificData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._isCommander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onFindPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onInviteFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLeavePlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onSwitchReady

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onToggleMuteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setBonusInformation

- Kind: method
- Signature: (self, bonusState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setHeaderBg

- Kind: method
- Signature: (self, fileName, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fileName", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setModeSlotSpecificData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotData", 
      "slotModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setNoBonusInformation

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setPlayerData

- Kind: method
- Signature: (self, accID, isWTREnabled, slotData, playerData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "accID", 
      "isWTREnabled", 
      "slotData", 
      "playerData", 
      "slotModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setVehicleData

- Kind: method
- Signature: (self, slotData, slotModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotData", 
      "slotModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._slotModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateFindPlayersButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateReadyButton

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._viewModelClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrebattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/view/platoon_members_view.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView"
}

### last_stand.gui.impl.lobby.platoon_members_view.UNIT_DIFFICULTY_LEVELS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.platoon_members_view.UNIT_LS_EXTRA_DATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.platoon_members_view.UNIT_RESTRICTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "BAN_IS_SET", 
    "COMMANDER_VEHICLE_NOT_SELECTED", 
    "CURFEW", 
    "FORT_DISABLED", 
    "HAS_FROZEN_VEHICLES", 
    "INVALID_TOTAL_LEVEL", 
    "IS_IN_ARENA", 
    "IS_IN_IDLE", 
    "IS_IN_PRE_ARENA", 
    "LIMIT_LEVEL", 
    "LIMIT_NOT_ENOUGH_SUITABLE_VEHICLES", 
    "LIMIT_VEHICLE_CLASS", 
    "LIMIT_VEHICLE_TYPE", 
    "MAX_TOTAL_LEVEL", 
    "MIN_SLOTS", 
    "MIN_TOTAL_LEVEL", 
    "MODE_NOT_AVAILABLE", 
    "MODE_NOT_SET", 
    "MODE_NO_BATTLES", 
    "MODE_OFFLINE", 
    "NEED_PLAYERS_SEARCH", 
    "NOT_IN_SLOT", 
    "NOT_READY_IN_SLOTS", 
    "PLAY_LIMITS_IS_ACTIVE", 
    "RANK_RESTRICTION", 
    "ROTATION_GROUP_LOCKED", 
    "UNDEFINED", 
    "UNIT_INACTIVE_PERIPHERY_BATTLE", 
    "UNIT_INACTIVE_PERIPHERY_SORTIE", 
    "UNIT_INACTIVE_PERIPHERY_UNDEF", 
    "UNIT_IS_FULL", 
    "UNIT_IS_IN_PLAYERS_MATCHING", 
    "UNIT_IS_LOCKED", 
    "UNIT_MAINTENANCE", 
    "UNIT_MIN_CLAN_MEMBERS", 
    "UNIT_NOT_FULL", 
    "UNIT_WAITINGFORDATA", 
    "UNIT_WILL_SEARCH_PLAYERS", 
    "UNIT_WRONG_DATA", 
    "UNSUITABLE_VEHICLE", 
    "VEHICLES_GROUP_IS_FULL", 
    "VEHICLE_BROKEN", 
    "VEHICLE_CREW_NOT_FULL", 
    "VEHICLE_INVALID_LEVEL", 
    "VEHICLE_IS_IN_BATTLE", 
    "VEHICLE_LIMITS", 
    "VEHICLE_NOT_SELECTED", 
    "VEHICLE_NOT_VALID", 
    "VEHICLE_NOT_VALID_FOR_EVENT", 
    "VEHICLE_RENT_IS_OVER", 
    "VEHICLE_WRONG_MODE", 
    "XP_PENALTY_VEHICLE_LEVELS", 
    "ZERO_TOTAL_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.platoon_members_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.closeViewsByID

- Kind: function
- Signature: (layoutIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.getPlatoonSlotsData

- Kind: function
- Signature: (entity, queueType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "entity", 
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/platoon_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.isViewLoaded

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.slotsPlayerSortKey

- Kind: function
- Signature: (slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/platoon_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.platoon_members_view.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.platoon_members_view.BonusState — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__addMessage (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__clearMessages (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onAnonymizerStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onChannelControllerChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onInputCleared (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__onSend (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._ChatSubview__updateHeaderText (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.addMessageToView (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.onChannelControllerInited (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.ChatSubview.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ChatSubview — INHERITS → messenger.gui.gameface.view.gf_channel_view_interface.GFChannelViewInterface (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.getShowWarningIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel.setShowWarningIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyDropdownItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__addPlayerDifficultyLevelNotification (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__changeDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__getOrderedDropdownLevelsList (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__initDifficultyDropdown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__isAvailableLevelForPlayers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__selectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateDropdownState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._ExtMembersView__updateLevelStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._addSubviews (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._createHeaderInfoTooltip (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getActionButtonStateInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getBonusState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getTitle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._hasFreeSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._initWindowModeSpecificData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._onSwitchReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._setBonusInformation (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateCommandersDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateFindPlayersButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._updateMembers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.getPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._slotModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — INHERITS → gui.impl.lobby.platoon.view.platoon_members_view.SquadMembersView (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getEventDifficultyType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getHasFreeSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsCommander (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getIsInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.getSelectionDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setHasFreeSlots (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsCommander (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setIsInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectedDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.setSelectionDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel.eventDifficulty (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.ExtMembersWindowModel — INHERITS → gui.impl.gen.view_models.views.lobby.platoon.members_window_model.MembersWindowModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRejoin (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.PrebattleTypes — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getErrorType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getEstimatedTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getInfoText (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsEmpty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsInBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getIsSearching (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPlayerType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSearchStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElements (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.getSlotLabelElementsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setErrorType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setEstimatedTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setInfoText (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsEmpty (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsInBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setIsSearching (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSearchStartTime (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotId (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.setSlotLabelElements (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.SlotModel.player (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getArenaStateStr (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getIdleStateStr (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getLabel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._getReadyValidInSlotStateStr (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO._isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadActionButtonStateVO — INHERITS → gui.Scaleform.daapi.view.lobby.rally.action_button_state_vo.ActionButtonStateVO (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getActionButtonStateVO (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__getClientID (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__handleSetPrebattleCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onAvailableTiersForSearchChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onFocusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onMinimized (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onPlayerSpeaking (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onServerSettingsChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onStatusChangedContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUserActionReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__onUsersReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselFocus (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__setPreBattleCarouselOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._SquadMembersView__updateVoiceChatToggleState (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviewToLayout (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._addSubviews (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._convertSlotLabelData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createPremiumBonusModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._createXpBonusModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getActionButtonStateInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getEstimatedTimeInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getIsVehiclePremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getLayoutStyle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getTitle (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWTRStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._getWindowInfoTooltipHeaderAndBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initWindowModeSpecificData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._isCommander (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onFindPlayers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onHidden (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onInviteFriends (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLeavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onSwitchReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._onToggleMuteAll (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._removeListeners (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setBonusInformation (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setHeaderBg (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setModeSlotSpecificData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setNoBonusInformation (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setPlayerData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._setVehicleData (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateButtons (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateFindPlayersButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateHeader (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateMembers (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._updateReadyButton (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_METHOD → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.getPrebattleType (Runtime class dictionary)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._slotModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView._viewModelClass (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.SquadMembersView — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view.UNIT_RESTRICTION — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.platoon_members_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon_members_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.platoon_members_view — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:47Z | runtime_introspection | Read-only REPL inventory: 222 symbols and 224 relationships.
