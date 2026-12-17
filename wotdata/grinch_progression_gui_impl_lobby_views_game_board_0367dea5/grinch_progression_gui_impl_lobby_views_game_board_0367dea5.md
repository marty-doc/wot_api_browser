# grinch_progression.gui.impl.lobby.views.game_board runtime API

- Module: grinch_progression.gui.impl.lobby.views.game_board
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:15Z
- Symbols: 719
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.views.game_board

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "AbilityModel", 
    "AbilityTooltipView", 
    "Array", 
    "ChaptersTooltipView", 
    "ClientSelectableCameraObject", 
    "EventInfoModel", 
    "GAME_BOARD_SOUND_SPACE", 
    "GameBoardView", 
    "GameBoardViewModel", 
    "GameBoardWindow", 
    "HintsHelper", 
    "IEventsCache", 
    "IGrinchController", 
    "IGrinchProgressionController", 
    "IHangarSpace", 
    "IItemsCache", 
    "ISettingsCore", 
    "Notifiable", 
    "R", 
    "RewardRarity", 
    "RewardState", 
    "RewardsModel", 
    "SimpleNotifier", 
    "TankCardModel", 
    "Vehicle", 
    "VehicleRoleStr", 
    "VehicleStates", 
    "ViewComponent", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_AMMO_COUNT", 
    "_AMMO_START_IDX", 
    "_EQUIPMENT_COUNT", 
    "_EQUIPMENT_START_IDX", 
    "_INVALID_STEP_ID", 
    "_TANK_NAME_TO_VEH_ROLE", 
    "_TANK_ORDER", 
    "_TANK_ORDER_LOOKUP", 
    "_TOTAL_PANEL_SLOTS", 
    "_logger", 
    "absolute_import", 
    "adisp", 
    "areAllQuestsCompleted", 
    "args2params", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "g_prbCtrlEvents", 
    "getAvailableForClaimingSteps", 
    "getCompletedQuests", 
    "getCurrentVehicle", 
    "getDailyModifiersQuest", 
    "getGrinchUIDataPacker", 
    "getReadableKey", 
    "getSpecialQuestQuests", 
    "getTankRoleStr", 
    "getWeekendQuests", 
    "logging", 
    "setCompletedQuests", 
    "setCurrentVehicle", 
    "showGameBoardProgressionInfoView", 
    "showLobbyMenu", 
    "showModeSelectorWindow", 
    "time_utils", 
    "typing", 
    "updateRewardBonuses", 
    "vehicleRoleStrToModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getDebuffDuration", 
    "getDescription", 
    "getDuration", 
    "getIntCD", 
    "getKeyString", 
    "getPosition", 
    "getRadius", 
    "getResourceKey", 
    "getRole", 
    "setDebuffDuration", 
    "setDescription", 
    "setDuration", 
    "setIntCD", 
    "setKeyString", 
    "setPosition", 
    "setRadius", 
    "setResourceKey", 
    "setRole"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDebuffDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getKeyString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getResourceKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDebuffDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setKeyString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRadius

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setResourceKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/ability_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AbilityTooltipView__getAbilityData", 
    "_AbilityTooltipView__intCD", 
    "_AbilityTooltipView__itemsCache", 
    "_AbilityTooltipView__keyString", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView._AbilityTooltipView__getAbilityData

- Kind: method
- Signature: (self, ability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ability"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/tooltips/ability_tooltip_view.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/tooltips/ability_tooltip_view.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView"
}

### grinch_progression.gui.impl.lobby.views.game_board.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ChaptersTooltipView__grinchCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/tooltips/chapter_info_tooltip_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView"
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.deselectAll

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onDeselect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onMouseClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onSelect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject"
}

### grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.switchCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "clickedObject", 
      "cameraName", 
      "instantly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/ClientSelectableCameraObject.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GAME_BOARD_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_COMMON_SOUND_SPACE", 
    "_GameBoardView__eventsCache", 
    "_GameBoardView__getEquipmentAbilityModel", 
    "_GameBoardView__getGunAbilityModel", 
    "_GameBoardView__getKeyString", 
    "_GameBoardView__getModiferValue", 
    "_GameBoardView__getSeasonByChapterID", 
    "_GameBoardView__getTimer", 
    "_GameBoardView__getVehicleState", 
    "_GameBoardView__gpController", 
    "_GameBoardView__grinchCtrl", 
    "_GameBoardView__hangarSpace", 
    "_GameBoardView__itemsCache", 
    "_GameBoardView__onChangeTank", 
    "_GameBoardView__onClaimReward", 
    "_GameBoardView__onClose", 
    "_GameBoardView__onCompletedMissionShown", 
    "_GameBoardView__onDataUpdated", 
    "_GameBoardView__onOpenLobbyMenu", 
    "_GameBoardView__onShowGameBoardInfo", 
    "_GameBoardView__onVehicleChanged", 
    "_GameBoardView__onVehicleClientStateChanged", 
    "_GameBoardView__onVehicleLockUpdated", 
    "_GameBoardView__onViewLoaded", 
    "_GameBoardView__selectVehicle", 
    "_GameBoardView__selectVehicleByCD", 
    "_GameBoardView__settingsCore", 
    "_GameBoardView__timerUpdate", 
    "_GameBoardView__update", 
    "_GameBoardView__updateHeader", 
    "_GameBoardView__updateIsLastDay", 
    "_GameBoardView__updateMissions", 
    "_GameBoardView__updateRewards", 
    "_GameBoardView__updateTanksCards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addRepeatableReward", 
    "_finalize", 
    "_getEvents", 
    "_getSortedVehicles", 
    "_onLoading", 
    "_subscribe", 
    "_unsubscribe", 
    "createToolTipContent", 
    "destroy", 
    "onClaimReward", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getEquipmentAbilityModel

- Kind: method
- Signature: (self, eqId, index, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eqId", 
      "index", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getGunAbilityModel

- Kind: method
- Signature: (self, vehicle, index, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "index", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getKeyString

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getModiferValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getSeasonByChapterID

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getVehicleState

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onChangeTank

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onClaimReward

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onCompletedMissionShown

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onOpenLobbyMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onShowGameBoardInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleLockUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__selectVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__selectVehicleByCD

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateIsLastDay

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateMissions

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateRewards

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateTanksCards

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._addRepeatableReward

- Kind: method
- Signature: (self, rewardsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._getSortedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.onClaimReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView", 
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

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardView"
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_initialize", 
    "getEventEndDate", 
    "getEventStartDate", 
    "getHintState", 
    "getIsHintVisible", 
    "getIsLastDay", 
    "getIsTabSwitching", 
    "getMaxPoints", 
    "getMissionRefreshTime", 
    "getMissions", 
    "getMissionsType", 
    "getPoints", 
    "getPrevPoints", 
    "getRewards", 
    "getRewardsType", 
    "getSelectedVehicleIntCD", 
    "getTankCards", 
    "getTankCardsType", 
    "getTankProgression", 
    "onChangeTank", 
    "onClaimReward", 
    "onClose", 
    "onCompletedMissionShown", 
    "onOpenLobbyMenu", 
    "onSetHeaderFooterVisibility", 
    "onShowGameBoardInfo", 
    "onViewLoaded", 
    "setEventEndDate", 
    "setEventStartDate", 
    "setHintState", 
    "setIsHintVisible", 
    "setIsLastDay", 
    "setIsTabSwitching", 
    "setMaxPoints", 
    "setMissionRefreshTime", 
    "setMissions", 
    "setPoints", 
    "setPrevPoints", 
    "setRewards", 
    "setSelectedVehicleIntCD", 
    "setTankCards", 
    "setTankProgression"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getHintState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsHintVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsLastDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsTabSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionRefreshTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getSelectedVehicleIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventEndDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventStartDate

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setHintState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsHintVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsLastDay

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsTabSwitching

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissionRefreshTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPrevPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setSelectedVehicleIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankCards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/game_board_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.GameBoardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HintsHelper__gpController", 
    "_HintsHelper__setState", 
    "_grinchController", 
    "clear", 
    "hideHint", 
    "hintState", 
    "isHintVisible", 
    "updateState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper._HintsHelper__setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.HintsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.HintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.hideHint

- Kind: method
- Signature: (self, hintId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.HintsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hintId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.hintState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.HintsHelper"
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.isHintVisible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.HintsHelper"
}

### grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.HintsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/hints_helper.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IEventsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getConfig", 
    "getEndDate", 
    "getSquadConfig", 
    "getStartDate", 
    "isAvailable", 
    "isEnabled", 
    "isEventPrbActive", 
    "isFrozen", 
    "onConfigChanged", 
    "onPrimeTimeStatusUpdated", 
    "onSeasonStatusUpdated", 
    "prbHintManager", 
    "selectMode", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getEndDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getSquadConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getStartDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isEventPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.prbHintManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController"
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.selectMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/skeletons/battle_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace"
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.IItemsCache"
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore"
}

### grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardRarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "EPIC", 
    "RARE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "CLAIMED", 
    "NOTAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getDescription", 
    "getIconName", 
    "getId", 
    "getName", 
    "getPrice", 
    "getRarity", 
    "getState", 
    "getStep", 
    "setAmount", 
    "setDescription", 
    "setIconName", 
    "setId", 
    "setName", 
    "setPrice", 
    "setRarity", 
    "setState", 
    "setStep"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setStep

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getAbilities", 
    "getAbilitiesType", 
    "getBonusPoints", 
    "getIntCD", 
    "getIsAllDailyMissionsCompleted", 
    "getResourceKey", 
    "getRole", 
    "getVehicleState", 
    "setAbilities", 
    "setBonusPoints", 
    "setIntCD", 
    "setIsAllDailyMissionsCompleted", 
    "setResourceKey", 
    "setRole", 
    "setVehicleState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getAbilities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getAbilitiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getBonusPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getIsAllDailyMissionsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getResourceKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getVehicleState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setAbilities

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setBonusPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setIsAllDailyMissionsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setResourceKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setVehicleState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.TankCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/tank_card_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Vehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.VehicleRoleStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "ASSAULT", 
    "CARRIER", 
    "SUPPORT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.VehicleStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "INBATTLE", 
    "INPLATOON", 
    "NOTSUITABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent"
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.game_board.WindowImpl"
}

### grinch_progression.gui.impl.lobby.views.game_board._AMMO_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._AMMO_START_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._EQUIPMENT_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._EQUIPMENT_START_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._INVALID_STEP_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._TOTAL_PANEL_SLOTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_progression.gui.impl.lobby.views.game_board._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### grinch_progression.gui.impl.lobby.views.game_board.areAllQuestsCompleted

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### grinch_progression.gui.impl.lobby.views.game_board.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### grinch_progression.gui.impl.lobby.views.game_board.getAvailableForClaimingSteps

- Kind: function
- Signature: (activeChaptersConfig, progression, tokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "activeChaptersConfig", 
      "progression", 
      "tokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/common/grinch_progression_common/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getCompletedQuests

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getCurrentVehicle

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getDailyModifiersQuest

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getGrinchUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_packer.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getSpecialQuestQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getTankRoleStr

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/game_board.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.getWeekendQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.setCompletedQuests

- Kind: function
- Signature: (newSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "newSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.setCurrentVehicle

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/account_helpers/account_settings.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.showGameBoardProgressionInfoView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.showLobbyMenu

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.showModeSelectorWindow

- Kind: function
- Signature: (provider=, subSelectorCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "provider", 
      "subSelectorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.updateRewardBonuses

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.impl.lobby.views.game_board.vehicleRoleStrToModel

- Kind: function
- Signature: (roleStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roleStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDebuffDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getPosition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRadius (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.getRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDebuffDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setPosition (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRadius (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityModel.setRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView._AbilityTooltipView__getAbilityData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.AbilityTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addArray (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addBool (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addMap (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addNumber (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addReal (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addResource (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.addViewModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.getValue (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.invalidate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.remove (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.removeValues (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.reserve (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setArray (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setBool (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setMap (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setNumber (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setReal (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setResource (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.setViewModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Array.transaction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ChaptersTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject.state (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ClientSelectableCameraObject — INHERITS → ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getDateTimeString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getStatus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getTillTimeString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel.getTimerMsg (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getEventStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getHintState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsHintVisible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsLastDay (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getIsTabSwitching (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMaxPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionRefreshTime (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getMissionsType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getPrevPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getRewardsType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getSelectedVehicleIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankCardsType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.getTankProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setEventStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setHintState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsHintVisible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsLastDay (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setIsTabSwitching (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMaxPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissionRefreshTime (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setPrevPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setSelectedVehicleIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankCards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel.setTankProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getEquipmentAbilityModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getGunAbilityModel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getKeyString (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getModiferValue (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getSeasonByChapterID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getTimer (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__getVehicleState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onChangeTank (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onClaimReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onClose (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onCompletedMissionShown (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onDataUpdated (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onOpenLobbyMenu (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onShowGameBoardInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleClientStateChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onVehicleLockUpdated (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__onViewLoaded (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__selectVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__selectVehicleByCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__timerUpdate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateHeader (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateIsLastDay (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._GameBoardView__updateTanksCards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._addRepeatableReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._getSortedVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._subscribe (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView._unsubscribe (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.createToolTipContent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.destroy (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.onClaimReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.GameBoardView.viewModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardView — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.GameBoardWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.HintsHelper._HintsHelper__setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.hideHint (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.updateState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.hintState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.HintsHelper.isHintVisible (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.HintsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActionEntities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getActiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAffectedAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAllQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBattleQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getBoosterAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCompensation (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getCurrentEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getDailyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEconomicsAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getFutureEvents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getGroups (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getHiddenQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getItemAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getMotiveQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPersonalMissions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getPremiumQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getProgressiveReward (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRankedQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getRentAction (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.start (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.stop (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.dailyQuests (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.isStarted (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.prefetcher (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.questsProgress (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IEventsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getEndDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getSquadConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.getStartDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isEventPrbActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.isFrozen (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.selectMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.selectRandomMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IGrinchController.prbHintManager (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.destroy (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getAnchorParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.refreshSpace (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.removeVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.inited (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isModelLoaded (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isPremium (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.space (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceID (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spaceInited (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.spacePath (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.videoCameraController (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace.visibilityMask (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.onDisconnected (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.update (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.items (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.IItemsCache.waitForSync (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySetting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applySettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.applyStorages (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clear (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.clearStorages (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.confirmChanges (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getApplyMethod (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.getSetting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isSettingChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.packSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.previewSetting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.revertSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.interfaceScale (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.isReady (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.options (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.serverSettings (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore.storages (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Notifiable.addNotificator (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Notifiable.addNotificators (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Notifiable.clearNotification (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Notifiable.startNotification (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Notifiable.stopNotification (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.RewardRarity — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.RewardState — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getAmount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getIconName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getRarity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.getStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setAmount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setIconName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setRarity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.RewardsModel.setStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getAbilities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getAbilitiesType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getBonusPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getIsAllDailyMissionsCompleted (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.getVehicleState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setAbilities (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setBonusPoints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setIsAllDailyMissionsCompleted (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setResourceKey (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setRole (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.TankCardModel.setVehicleState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.TankCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.VehicleRoleStr — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.VehicleStates — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__createModules (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._buildCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._calcSellPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._compare (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getDescriptor (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._getShortInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._mayPurchase (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parseCompDescr (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._parserOptDevs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._sortByType (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.calcCrewBonuses (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.checkUndamagedState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clearCustomState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clearPostProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.copyCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.createAppliedOutfits (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnchors (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBonusCamo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getCustomState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerTag (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getExtraIconInfo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getGUIEmblemID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getMechanics (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getNewC11nItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getOutfitComponent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPerfectCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackage (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getShopIcon (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getSimilarCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlocksDescr (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBonusCamo (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasDisclaimer (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasLimitedRestore (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasLockMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasStyle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.initCrew (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgression (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.installPostProgressionItem (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquipFull (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoadFull (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomStateSet (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isGroupReady (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPreviewAllowed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRecentlyRestored (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestoreAvailable (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRestorePossible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotExists (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationApplied (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayPurchase (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRent (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRestore (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgressionAvailability (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setCustomState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setOutfits (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.activeInNationGroup (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ammoMaxSize (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ammoMinSize (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleAbilities (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.battleBoosters (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.bonuses (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.buyPrices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canNotBeSold (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canSell (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canTradeIn (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.canTradeOff (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.chassis (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.clanLock (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.compactDescr (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.consumables (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.crew (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.crewIndices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.currentSeasonRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.dailyXPFactor (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.discountPercentage (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.engine (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.fuelTank (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.fullDescription (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.groupIDs (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.gun (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasBattleTurrets (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasConsumables (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasCrew (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasModulesToSelect (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasNationGroup (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasOptionalDevices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasRentPackages (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasShells (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.hasTurrets (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.health (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.icon (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconContour (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconSmall (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconUnique (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.iconUniqueLight (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.invID (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAlive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoEmpty (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoFull (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoEquip (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoLoad (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRentStyle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoRepair (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAutoReturn (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isAwaitingBattle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isBroken (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCollectible (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewFull (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewHidden (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isCrewLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabled (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledForBuy (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEarnCrystals (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isElite (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEquipmentLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isEvent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isExternalRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFavorite (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeExchange (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFreeXpReserve (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isFullyElite (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInBattle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInPrebattle (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInUnit (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isModeHidden (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isObserver (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isOutfitLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionActive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPostProgressionExists (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPremium (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPremiumIGR (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isPurchased (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToFight (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentPromotion (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRentable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRented (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRoleSlotActive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isScout (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSeasonRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSecret (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSelected (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isSpecial (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isStorageHidden (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecom (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomDealOver (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTelecomRent (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeInAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnique (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnrecoverable (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWheeledTech (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isWotPlus (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.isXPToTman (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lastCrew (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.level (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.lock (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.longUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.maxRentDuration (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.minRentDuration (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.minRentPrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.miscAttrs (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.modelState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.modules (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.name (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.optDevices (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.outfits (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.postProgression (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.radio (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentCompensation (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentExpiryState (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentExpiryTime (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftBattles (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftTime (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentLeftWins (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentPackages (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsActive (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rentalIsOver (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.repairCost (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.restorePrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.role (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActions (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleActionsLabels (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.roleLabel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupIdx (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.rotationGroupNum (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableShortUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.searchableUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.settings (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.setupLayouts (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shells (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.shortUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tags (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPrice (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.turret (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.type (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeBigIconResource (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeDescr (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeOfLockingArena (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.typeUserName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.unlockedBy (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.userName (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.Vehicle.xp (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._constructChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._finalize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getChildComponents (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._getRoot (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._initChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._onLoading (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._prepareChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._registerChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._removeChildren (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._setChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent._unregisterChild (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.getChildByPosId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.isEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.prepare (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.setEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependencies (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.ViewComponent.dependents (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting._Waiting__getWaiting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.cancelCallback (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.close (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.getSuspendedWaiting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.getWaiting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.getWaitingView (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.hide (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.isOpened (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.isResumeLocked (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.isSuspended (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.isVisible (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.resume (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.rollback (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.show (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.snapshort (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.Waiting.suspend (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onClosed (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReady (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl._onMinimize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.cascade (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.center (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.move (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.area (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.game_board.WindowImpl.windowModel (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.game_board.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.game_board — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- grinch_progression.gui.impl.lobby.views.game_board — IMPORTS → adisp (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board — IMPORTS → gui.shared.events (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board — IMPORTS → logging (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.game_board — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:15Z | runtime_introspection | Read-only REPL inventory: 719 symbols and 701 relationships.
