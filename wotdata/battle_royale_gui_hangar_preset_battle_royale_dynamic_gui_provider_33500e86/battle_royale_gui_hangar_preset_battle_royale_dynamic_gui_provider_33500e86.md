# battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider runtime API

- Module: battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:14Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BattleRoyaleHangarDynamicGuiProvider", 
    "BattleRoyaleLobbyHeaderHelper", 
    "DefaultHangarDynamicGuiProvider", 
    "IPlatoonController", 
    "QUEUE_TYPE", 
    "absolute_import", 
    "dependency"
  ]
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BONUS_TYPES", 
    "_LOBBY_HEADER_HELPER", 
    "_QUEUE_TYPE", 
    "_platoonCtrl", 
    "getSuggestedBonusType"
  ], 
  "bases": [
    "gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider"
  ]
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/hangar_preset/battle_royale_dynamic_gui_provider.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_IN_SQUAD_TOOLTIP_KEY", 
    "_OUT_SQUAD_TOOLTIP_KEY", 
    "_getDisabledFightTooltipData", 
    "getFooterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper"
  ]
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper._getDisabledFightTooltipData

- Kind: method
- Signature: (cls, prbValidation, isInSquad)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prbValidation", 
      "isInSquad"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper.getFooterType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/header/helpers/controls_helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LOBBY_HEADER_HELPER", 
    "_MISSIONS_HELPER", 
    "_PRESETS_GETTER", 
    "_QUEUE_TYPE", 
    "_VEHICLE_AUTO_SEARCH_HELPER", 
    "_VEHICLE_MENU_HELPER", 
    "_VEHICLE_PLAYLISTS_HELPER", 
    "getPresetsGetter"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider"
  ]
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/default_dynamic_gui_provider.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.default_dynamic_gui_provider.DefaultHangarDynamicGuiProvider (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper._getDisabledFightTooltipData (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper.getFooterType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.BattleRoyaleLobbyHeaderHelper — INHERITS → gui.Scaleform.daapi.view.lobby.header.helpers.controls_helpers.DefaultLobbyHeaderHelper (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.DefaultHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.BaseHangarDynamicGuiProvider (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.canStartSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.cancelSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.createPlatoon (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.destroyUI (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getChannelController (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getFunctionalState (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPermissions (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPopoverParams (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntity (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getQueueType (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getSquadManStates (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInCoolDown (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInPlatoon (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInQueue (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isInSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.leavePlatoon (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.setPopoverParams (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.startSearch (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — DECLARES_METHOD → battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.hangar_preset.battle_royale_dynamic_gui_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:14Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 57 relationships.
