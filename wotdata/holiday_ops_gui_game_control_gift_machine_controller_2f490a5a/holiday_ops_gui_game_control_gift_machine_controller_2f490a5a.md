# holiday_ops.gui.game_control.gift_machine_controller runtime API

- Module: holiday_ops.gui.game_control.gift_machine_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:50Z
- Symbols: 183
- Resources: 0

## Runtime symbols

### holiday_ops.gui.game_control.gift_machine_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Configs", 
    "Event", 
    "EventManager", 
    "GiftMachineController", 
    "GuestsQuestsTokens", 
    "HolidayOps", 
    "HolidayOpsAtmospherePresenter", 
    "ICelebrityController", 
    "IGiftMachineController", 
    "IHolidayOpsController", 
    "ILobbyContext", 
    "ISystemMessages", 
    "MachineState", 
    "NotificationPriorityLevel", 
    "SCH_CLIENT_MSG_TYPE", 
    "SyncDataKeys", 
    "SystemMessages", 
    "_CAN_APPLY_COIN_STATES", 
    "_CAN_SKIP_ANIM_STATES", 
    "_LOOTBOXES_TOOLTIP_CONFIG_NAME", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getCoinID", 
    "getHolidayOpsSetting", 
    "logging", 
    "server_settings"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.EventManager"
}

### holiday_ops.gui.game_control.gift_machine_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_GiftMachineController__canApplyCoin", 
    "_GiftMachineController__canBuy", 
    "_GiftMachineController__canRedButtonPress", 
    "_GiftMachineController__canSkipAnim", 
    "_GiftMachineController__celebrityController", 
    "_GiftMachineController__clear", 
    "_GiftMachineController__hoController", 
    "_GiftMachineController__lobbyContext", 
    "_GiftMachineController__onDataUpdated", 
    "_GiftMachineController__onSettingsChanged", 
    "_GiftMachineController__showSysMessageMachineAvailable", 
    "_GiftMachineController__systemMessages", 
    "_GiftMachineController__updateApplyCoinState", 
    "_GiftMachineController__updateLootListInfo", 
    "_GiftMachineController__updateRedButtonState", 
    "_GiftMachineController__updateState", 
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "fini", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IGiftMachineController"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canApplyCoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canRedButtonPress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canSkipAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__showSysMessageMachineAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateApplyCoinState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateRedButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canApplyCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canRedButtonPress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canSkipAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.getLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.goToBuyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyCoinVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyingCoinsAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isGiftMachineBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.machineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setInRequestState

- Kind: method
- Signature: (self, isInRequest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInRequest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setMachineState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.updateGiftMachineBusyStatus

- Kind: method
- Signature: (self, isBusy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBusy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/game_control/gift_machine_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "guestName", 
      "actionType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/ho_constants.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestNames", 
      "actionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "guestNames", 
      "actionTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guestNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canApplyCoin", 
    "canRedButtonPress", 
    "canSkipAnim", 
    "getLootListInfo", 
    "goToBuyState", 
    "isBuyCoinVisited", 
    "isBuyingCoinsAvailable", 
    "isEnable", 
    "isGiftMachineBusy", 
    "machineState", 
    "onBuyStateChanged", 
    "onGoToBuyTokens", 
    "onLootListInfoUpdated", 
    "onLootListInfoWindowStateChanged", 
    "onRedButtonPress", 
    "onRedButtonStateChanged", 
    "onSkipAnimStateChanged", 
    "setInRequestState", 
    "setMachineState", 
    "updateGiftMachineBusyStatus"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canApplyCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canRedButtonPress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canSkipAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.getLootListInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.goToBuyState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyCoinVisited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyingCoinsAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isGiftMachineBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.machineState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setInRequestState

- Kind: method
- Signature: (self, isInRequest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInRequest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setMachineState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.updateGiftMachineBusyStatus

- Kind: method
- Signature: (self, isBusy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBusy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController"
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext"
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages"
}

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.MachineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BUYTOKENS", 
    "ERROR", 
    "IDLE", 
    "RAREREWARD", 
    "RAREREWARDPREQUEL", 
    "REWARD", 
    "REWARDPREQUEL", 
    "SKIPRAREREWARDPREQUEL", 
    "SKIPREWARDPREQUEL", 
    "SKIPSPECIALREWARDPREQUEL", 
    "SPECIALREWARD", 
    "SPECIALREWARDPREQUEL", 
    "SPECIALREWARDPREVIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller.SyncDataKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.game_control.gift_machine_controller._LOOTBOXES_TOOLTIP_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.game_control.gift_machine_controller._logger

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

### holiday_ops.gui.game_control.gift_machine_controller.getCoinID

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
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/gift_machine_helper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.game_control.gift_machine_controller.getHolidayOpsSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 286, 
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

- holiday_ops.gui.game_control.gift_machine_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.Event — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.Event.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canApplyCoin (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canBuy (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canRedButtonPress (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__canSkipAnim (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__onSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__showSysMessageMachineAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateApplyCoinState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateLootListInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateRedButtonState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController._GiftMachineController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.GiftMachineController — INHERITS → holiday_ops.skeletons.game_control.IGiftMachineController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.getLootListInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.goToBuyState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setInRequestState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.setMachineState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.updateGiftMachineBusyStatus (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canApplyCoin (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canRedButtonPress (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.canSkipAnim (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyCoinVisited (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isBuyingCoinsAvailable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isEnable (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.isGiftMachineBusy (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController.machineState (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IGiftMachineController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages — DECLARES_PROPERTY → holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.gui.game_control.gift_machine_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.MachineState — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel — DECLARES_METHOD → holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.gui.game_control.gift_machine_controller.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller.SyncDataKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.gift_machine_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.gift_machine_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.game_control.gift_machine_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.gift_machine_controller — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- holiday_ops.gui.game_control.gift_machine_controller — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:50Z | runtime_introspection | Read-only REPL inventory: 183 symbols and 184 relationships.
