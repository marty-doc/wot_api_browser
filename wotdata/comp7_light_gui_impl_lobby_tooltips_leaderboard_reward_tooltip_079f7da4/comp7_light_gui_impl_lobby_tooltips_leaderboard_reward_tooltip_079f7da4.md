# comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip runtime API

- Module: comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:19Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IComp7LightController", 
    "LeaderboardRewardTooltipModel", 
    "LeaderboardRewardTooltipView", 
    "R", 
    "State", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getServerUTCTime"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getSeasonEndTimestamp", 
    "getState", 
    "setSeasonEndTimestamp", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.getSeasonEndTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.setSeasonEndTimestamp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/gen/view_models/views/lobby/tooltips/leaderboard_reward_tooltip_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LeaderboardRewardTooltipView__comp7LightController", 
    "_LeaderboardRewardTooltipView__state", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillViewModel", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView._fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/leaderboard_reward_tooltip.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/tooltips/leaderboard_reward_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "INPROGRESS", 
    "SIMPLIFIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings"
}

### comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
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

- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.IComp7LightController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.getSeasonEndTimestamp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.getState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.setSeasonEndTimestamp (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel.setState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView._fillViewModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.LeaderboardRewardTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.State — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — DECLARES_METHOD → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.flags (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.model (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.proxy (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- comp7_light.gui.impl.lobby.tooltips.leaderboard_reward_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:19Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 58 relationships.
