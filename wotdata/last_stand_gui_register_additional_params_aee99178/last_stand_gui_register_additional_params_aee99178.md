# last_stand.gui.register_additional_params runtime API

- Module: last_stand.gui.register_additional_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:33Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### last_stand.gui.register_additional_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "ActionTypes", 
    "CONDITION_ICON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FUNCTIONAL_FLAG", 
    "HANGAR_TANK_SETUP_SLOT_CM", 
    "ILSController", 
    "LAZY_CHANNEL", 
    "LSConsumableTooltipBuilder", 
    "LSDailyQuestDecorationMap", 
    "LSFittingTypes", 
    "LSHitDirectionController", 
    "LSHitDirectionControllerPlayer", 
    "LSPrbInviteHtmlTextFormatter", 
    "LSTankSetupConstants", 
    "LS_CM_HANDLER_TYPE", 
    "LS_TOOLTIP_SET", 
    "LastStandEntity", 
    "OpenTabWebApi", 
    "PANEL_SLOT_TOOLTIPS", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_TO_QUEUE_TYPE", 
    "QUEUE_TYPE", 
    "SoftException", 
    "TANK_SETUP_CARD_CM", 
    "TANK_SETUP_SLOT_CM", 
    "_ACTION_MAP", 
    "_CHANNEL_LAZY_ORDER", 
    "_LAZY_CLIENT_IDS", 
    "_SECTION_TO_FITTING_TYPE", 
    "_registerLSOpenTabWebApi", 
    "absolute_import", 
    "actions", 
    "addArenaGUITypeByQueueType", 
    "addQueueTypeToPrbSquadActionName", 
    "addQueueTypeToPrbType", 
    "addSupportedQueues", 
    "canSelectPrbEntity", 
    "checkAbilities", 
    "dependency", 
    "initAdditionalGuiTypes", 
    "registerAdditionalParams", 
    "registerConditionFormatterIcons", 
    "registerDailyQuestDecorationMap", 
    "registerHitDirectionController", 
    "registerIgnoredModeForAutoSelectVehicle", 
    "registerLazyChannelParam", 
    "registerLobbyTooltipsBuilders", 
    "registerPrbInviteHtmlFormatter", 
    "registerReadyVehicleChekers", 
    "registerTeamVoipSupport", 
    "viewvalues"
  ]
}

### last_stand.gui.register_additional_params.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.register_additional_params.ActionTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BUY_AND_INSTALL_LS_CONSUMABLES_ACTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.register_additional_params.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### last_stand.gui.register_additional_params.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.register_additional_params.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.register_additional_params.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.register_additional_params.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.register_additional_params.ILSController"
}

### last_stand.gui.register_additional_params.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.register_additional_params.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LAZY_CHANNEL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "LAST_STAND_GLOBAL_CHANNEL", 
    "LAST_STAND_GLOBAL_CHANNEL_EASY", 
    "LAST_STAND_GLOBAL_CHANNEL_HARD", 
    "LAST_STAND_GLOBAL_CHANNEL_MEDIUM", 
    "SPECIAL_BATTLES", 
    "XMPP_COMMON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getSlotItem", 
    "getEmptyTooltip", 
    "getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder"
  ]
}

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder._getSlotItem

- Kind: method
- Signature: (cls, vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LSConsumableTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getEmptyTooltip

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LSConsumableTooltipBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LSConsumableTooltipBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "currentSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LSFittingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LS_EQUIPMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.register_additional_params.LSHitDirectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "addHit"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController"
  ]
}

### last_stand.gui.register_additional_params.LSHitDirectionController.addHit

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LSHitDirectionController", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/hit_direction_ctrl/ls_ctrl.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "stopControl"
  ], 
  "bases": [
    "last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController"
  ]
}

### last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/controllers/hit_direction_ctrl/ls_ctrl.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "canAcceptInvite", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
  ]
}

### last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter.canAcceptInvite

- Kind: method
- Signature: (self, invite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invite"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/messenger/formatters/invites.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LSTankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.register_additional_params.LS_CM_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.register_additional_params.LastStandEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_LastStandEntity__difficultyLevelCtrl", 
    "_accountComponent", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_doDequeue", 
    "_doQueue", 
    "_exitFromQueueUI", 
    "_goToHangar", 
    "_goToQueueUI", 
    "_makeQueueCtxByAction", 
    "_updateEntityType", 
    "_updateVehiclesWatcher", 
    "currentQueueType", 
    "doSelectAction", 
    "fini", 
    "init", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "queue", 
    "storage"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity"
  ]
}

### last_stand.gui.register_additional_params.LastStandEntity._accountComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

### last_stand.gui.register_additional_params.LastStandEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._doDequeue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._doQueue

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._exitFromQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._goToQueueUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._makeQueueCtxByAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._updateEntityType

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.register_additional_params.LastStandEntity._updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity.currentQueueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity"
}

### last_stand.gui.register_additional_params.LastStandEntity.doSelectAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "woEvents"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/entities/pre_queue/entity.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.LastStandEntity.queue

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.LastStandEntity", 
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

### last_stand.gui.register_additional_params.OpenTabWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addTabIdCallback", 
    "getHandlers", 
    "last_stand", 
    "open_bundle", 
    "resource_well", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.ui.hangar.HangarTabWebApiMixin", 
    "web.web_client_api.ui.profile.ProfileTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin", 
    "web.web_client_api.ui.techtree.TechTreeTabWebApiMixin", 
    "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin", 
    "web.web_client_api.ui.missions.MissionsWebApiMixin", 
    "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
    "web.web_client_api.ui.shop.ShopWebApiMixin", 
    "web.web_client_api.ui.storage.StorageWebApiMixin", 
    "web.web_client_api.ui.strongholds.StrongholdsWebApiMixin", 
    "web.web_client_api.ui.missions.PersonalMissionsWebApiMixin", 
    "web.web_client_api.ui.badges.BadgesWebApiMixin", 
    "web.web_client_api.ui.frontline.OpenFrontLinePagesMixin", 
    "web.web_client_api.ui.referral.ReferralProgramPagesMixin", 
    "web.web_client_api.ui.maps_training.OpenMapsTrainingMixin", 
    "web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin", 
    "web.web_client_api.battle_pass.BattlePassWebApiMixin"
  ]
}

### last_stand.gui.register_additional_params.OpenTabWebApi.addTabIdCallback

- Kind: method
- Signature: (cls, tabId, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tabId", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.OpenTabWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.OpenTabWebApi.last_stand

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.register_additional_params.OpenTabWebApi.open_bundle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.register_additional_params.OpenTabWebApi.resource_well

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.register_additional_params.OpenTabWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME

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

### last_stand.gui.register_additional_params.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.register_additional_params.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.QUEUE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.register_additional_params.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### last_stand.gui.register_additional_params._registerLSOpenTabWebApi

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
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.addArenaGUITypeByQueueType

- Kind: function
- Signature: (queueType, arenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "arenaGuiType", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.addQueueTypeToPrbSquadActionName

- Kind: function
- Signature: (queueType, prbSquadActionName, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "prbSquadActionName", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/platoon/platoon_config.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.addQueueTypeToPrbType

- Kind: function
- Signature: (queueType, prbType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "queueType", 
      "prbType", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.addSupportedQueues

- Kind: function
- Signature: (queueType, prbEntity, canSelectPrbEntityFun, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "queueType", 
      "prbEntity", 
      "canSelectPrbEntityFun", 
      "personality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.canSelectPrbEntity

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

### last_stand.gui.register_additional_params.checkAbilities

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.register_additional_params.initAdditionalGuiTypes

- Kind: function
- Signature: (guiConstants, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiConstants", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerAdditionalParams

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerConditionFormatterIcons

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
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerDailyQuestDecorationMap

- Kind: function
- Signature: (personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerHitDirectionController

- Kind: function
- Signature: (guiType, hitDirectionType, hitDirectionPlayerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "guiType", 
      "hitDirectionType", 
      "hitDirectionPlayerType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerIgnoredModeForAutoSelectVehicle

- Kind: function
- Signature: (modeFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "modeFlags"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerLazyChannelParam

- Kind: function
- Signature: (extChannelConst, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extChannelConst", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/register_additional_params.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerLobbyTooltipsBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "builders"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerPrbInviteHtmlFormatter

- Kind: function
- Signature: (prbType, formatterCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prbType", 
      "formatterCls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerReadyVehicleChekers

- Kind: function
- Signature: (queueType, listCheckerFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "listCheckerFunc"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.registerTeamVoipSupport

- Kind: function
- Signature: (guiType, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "guiType", 
      "status"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.register_additional_params.viewvalues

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

- last_stand.gui.register_additional_params.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- last_stand.gui.register_additional_params.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.ActionTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_METHOD → last_stand.gui.register_additional_params.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.register_additional_params.ILSController — DECLARES_PROPERTY → last_stand.gui.register_additional_params.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.register_additional_params.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.register_additional_params.LAZY_CHANNEL — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder — DECLARES_METHOD → last_stand.gui.register_additional_params.LSConsumableTooltipBuilder._getSlotItem (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder — DECLARES_METHOD → last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getEmptyTooltip (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder — DECLARES_METHOD → last_stand.gui.register_additional_params.LSConsumableTooltipBuilder.getVehicle (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSConsumableTooltipBuilder — INHERITS → gui.impl.lobby.tank_setup.backports.tooltips.ConsumableToolitpBuilder (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSFittingTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer — DECLARES_METHOD → last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer.stopControl (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSHitDirectionControllerPlayer — INHERITS → last_stand.gui.battle_control.controllers.hit_direction_ctrl.ls_ctrl.LSHitDirectionController (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSHitDirectionController — DECLARES_METHOD → last_stand.gui.register_additional_params.LSHitDirectionController.addHit (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSHitDirectionController — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.ctrl.HitDirectionController (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter — DECLARES_METHOD → last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- last_stand.gui.register_additional_params.LSPrbInviteHtmlTextFormatter — INHERITS → gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- last_stand.gui.register_additional_params.LSTankSetupConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.LS_CM_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._doDequeue (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._doQueue (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._exitFromQueueUI (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._goToQueueUI (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._makeQueueCtxByAction (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity._updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity.doSelectAction (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity.fini (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity.init (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_METHOD → last_stand.gui.register_additional_params.LastStandEntity.queue (Runtime class dictionary)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_PROPERTY → last_stand.gui.register_additional_params.LastStandEntity._accountComponent (Runtime property descriptor)
- last_stand.gui.register_additional_params.LastStandEntity — DECLARES_PROPERTY → last_stand.gui.register_additional_params.LastStandEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.register_additional_params.LastStandEntity — INHERITS → gui.prb_control.entities.base.pre_queue.entity.PreQueueEntity (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — DECLARES_METHOD → last_stand.gui.register_additional_params.OpenTabWebApi.addTabIdCallback (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi — DECLARES_METHOD → last_stand.gui.register_additional_params.OpenTabWebApi.getHandlers (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi — DECLARES_METHOD → last_stand.gui.register_additional_params.OpenTabWebApi.last_stand (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi — DECLARES_METHOD → last_stand.gui.register_additional_params.OpenTabWebApi.open_bundle (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi — DECLARES_METHOD → last_stand.gui.register_additional_params.OpenTabWebApi.resource_well (Runtime class dictionary)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.battle_pass.BattlePassWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.badges.BadgesWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.barracks.BarracksWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.battle_royale.OpenBattleRoyaleHangarMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.frontline.OpenFrontLinePagesMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.hangar.HangarTabWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.maps_training.OpenMapsTrainingMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.MissionsWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.missions.PersonalMissionsWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.profile.ProfileTabWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.referral.ReferralProgramPagesMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.shop.ShopWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.storage.StorageWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.strongholds.StrongholdsWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.techtree.TechTreeTabWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.OpenTabWebApi — INHERITS → web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.register_additional_params.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.QUEUE_TYPE — INHERITS → constants.QUEUE_TYPE (Runtime class __bases__)
- last_stand.gui.register_additional_params.QUEUE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.register_additional_params.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- last_stand.gui.register_additional_params — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.register_additional_params — IMPORTS → last_stand.gui.shared.gui_items.items_actions.actions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:33Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 90 relationships.
