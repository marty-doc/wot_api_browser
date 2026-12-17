# gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views runtime API

- Module: gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:59Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "IItemsCache", 
    "R", 
    "REQ_CRITERIA", 
    "SESSION_STATS", 
    "SessionBattleStatsView", 
    "SessionBattleStatsViewMeta", 
    "SessionVehicleStatsView", 
    "SessionVehicleStatsViewMeta", 
    "_VEH_LIST_LEN", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getDeltaAsData", 
    "getNationIcon", 
    "packBattleEfficiencyData", 
    "packLastBattleData", 
    "packTotalData", 
    "text_styles", 
    "toIntegral", 
    "toNiceNumber", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.ARENA_BONUS_TYPE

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLES_TAB", 
    "CURRENT_TAB", 
    "ECONOMIC_BLOCK_VIEW", 
    "ECONOMIC_BLOCK_VIEW_WITHOUT_SPENDING", 
    "ECONOMIC_BLOCK_VIEW_WITH_SPENDING", 
    "IS_NEEDED_SAVE_CURRENT_TAB", 
    "IS_NOT_NEEDED_RESET_STATS_EVERY_DAY", 
    "ONLY_ONCE_HINT_SHOWN_FIELD", 
    "SHOW_AVERAGE_DAMAGE", 
    "SHOW_AVERAGE_FRAGS", 
    "SHOW_AVERAGE_VEHICLE_LEVEL", 
    "SHOW_AVERAGE_XP", 
    "SHOW_BLOCKED_DAMAGE", 
    "SHOW_HELP_DAMAGE", 
    "SHOW_RATIO_DAMAGE", 
    "SHOW_RATIO_KILL", 
    "SHOW_SPOTTED", 
    "SHOW_SURVIVED_RATE", 
    "SHOW_WINS", 
    "SHOW_WIN_RATE", 
    "SHOW_WTR", 
    "VEHICLES_TAB", 
    "getAccountEfficiencyBlock", 
    "getCommonBlock", 
    "getEconomicBlockView", 
    "getEfficiencyBlock", 
    "getImmutableEfficiencyBlockParameters", 
    "getVehiclesEfficiencyBlock"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getAccountEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getCommonBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEconomicBlockView

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getImmutableEfficiencyBlockParameters

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getVehiclesEfficiencyBlock

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/settings_core/settings_constants.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SessionBattleStatsView__makeVO", 
    "_SessionBattleStatsView__updateViewHandler", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionBattleStatsViewMeta.SessionBattleStatsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__makeVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__updateViewHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView.updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SessionBattleStatsViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SessionVehicleStatsView__makeVO", 
    "_SessionVehicleStatsView__updateViewHandler", 
    "_dispose", 
    "_populate", 
    "_sortedVehiclesData", 
    "itemsCache", 
    "updateData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SessionVehicleStatsViewMeta.SessionVehicleStatsViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__makeVO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__updateViewHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._sortedVehiclesData

- Kind: method
- Signature: (self, vehiclesSortData, vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclesSortData", 
      "vehiclesData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView.updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/session_stats_views.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/SessionVehicleStatsViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views._VEH_LIST_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.getDeltaAsData

- Kind: function
- Signature: (deltaVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "deltaVal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.getNationIcon

- Kind: function
- Signature: (nationID, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.packBattleEfficiencyData

- Kind: function
- Signature: (data, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "parameters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.packLastBattleData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.packTotalData

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.toIntegral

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.toNiceNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "coef"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/session_stats/shared.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.viewitems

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
    "first_line": 272, 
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

- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getAccountEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getCommonBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEconomicBlockView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getImmutableEfficiencyBlockParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS.getVehiclesEfficiencyBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SESSION_STATS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._SessionBattleStatsView__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionBattleStatsView — INHERITS → gui.Scaleform.daapi.view.meta.SessionBattleStatsViewMeta.SessionBattleStatsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__updateViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._sortedVehiclesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView.updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView._SessionVehicleStatsView__makeVO (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views.SessionVehicleStatsView — INHERITS → gui.Scaleform.daapi.view.meta.SessionVehicleStatsViewMeta.SessionVehicleStatsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.session_stats.session_stats_views — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:59Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 43 relationships.
