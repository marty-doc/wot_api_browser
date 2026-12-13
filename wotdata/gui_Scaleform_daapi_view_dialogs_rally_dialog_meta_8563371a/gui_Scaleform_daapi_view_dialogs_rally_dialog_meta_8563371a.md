# gui.Scaleform.daapi.view.dialogs.rally_dialog_meta runtime API

- Module: gui.Scaleform.daapi.view.dialogs.rally_dialog_meta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:38Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "CTRL_ENTITY_TYPE", 
    "CYBER_SPORT_ALIASES", 
    "DIALOG_BUTTON_ID", 
    "FUNCTIONAL_FLAG", 
    "I18nConfirmDialogButtons", 
    "I18nConfirmDialogMeta", 
    "I18nDialogMeta", 
    "I18nInfoDialogButtons", 
    "I18nInfoDialogMeta", 
    "LOG_DEBUG", 
    "PREBATTLE_ALIASES", 
    "PREBATTLE_TYPE", 
    "QUEUE_TYPE", 
    "RallyLeaveDisabledDialogMeta", 
    "RallyScopeConfirmDialogMeta", 
    "RallyScopeInfoDialogMeta", 
    "ShowDialogEvent", 
    "SimpleScope", 
    "StrongholdConfirmDialogMeta", 
    "UnitConfirmDialogMeta", 
    "VIEW_SCOPE", 
    "WINDOW_SCOPE", 
    "_C_TYPE", 
    "_DEFAULT_CONFIRM", 
    "_ENTITY_TO_ANOTHER_PREFIX", 
    "_INTRO_TO_ANOTHER_PREFIX", 
    "_P_TYPE", 
    "_Q_TYPE", 
    "_RallyConfirmDialogMeta", 
    "_RallyInfoDialogMeta", 
    "_RallyScopeDialogMeta", 
    "_VIEW_SCOPES", 
    "_createLeaveIntroMeta", 
    "_createLeaveRallyMeta", 
    "absolute_import", 
    "createLeaveInfoMeta", 
    "createLeavePreQueueMeta", 
    "createPrbIntroLeaveMeta", 
    "createPrbLeaveMeta", 
    "createUnitIntroLeaveMeta", 
    "createUnitLeaveMeta", 
    "makeEntityI18nKey"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.CTRL_ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.CYBER_SPORT_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_I18nConfirmDialogButtons__getButtonInfoObject", 
    "getLabels"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nInfoDialogButtons"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons._I18nConfirmDialogButtons__getButtonInfoObject

- Kind: method
- Signature: (self, buttonID, label, focused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons.getLabels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_makeString", 
    "getButtonLabels", 
    "getKey", 
    "getMessage", 
    "getTimer", 
    "getTitle", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta._makeString

- Kind: method
- Signature: (self, key, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getButtonLabels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getLabels"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ISimpleDialogButtonsMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogButtons.getLabels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogButtons"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.PREBATTLE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AUTO_INVITE_WINDOW_PY", 
    "BATTLE_SESSION_LIST_WINDOW_PY", 
    "BATTLE_SESSION_ROOM_WINDOW_PY", 
    "EPICBATTLE_LIST_VIEW_PY", 
    "EPIC_TRAINING_ROOM_VIEW_PY", 
    "EPIC_TRAINING_SETTINGS_WINDOW_PY", 
    "FALLOUT_SQUAD_VIEW_PY", 
    "FALLOUT_SQUAD_WINDOW_PY", 
    "PYTHON_ALIASES", 
    "SEND_INVITES_WINDOW_PY", 
    "TRAINING_ADDITIONAL_INFO_COMP7", 
    "TRAINING_LIST_VIEW_PY", 
    "TRAINING_ROOM_VIEW_PY", 
    "TRAINING_SETTINGS_WINDOW_PY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyLeaveDisabledDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyScopeInfoDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyScopeConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyScopeInfoDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.ShowDialogEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "SHOW_BUTTON_DLG", 
    "SHOW_CHECK_BOX_DIALOG", 
    "SHOW_CONFIRM_BOOSTER", 
    "SHOW_CONFIRM_C11N_BUY_DIALOG", 
    "SHOW_CONFIRM_C11N_SELL_DIALOG", 
    "SHOW_CONFIRM_MODULE", 
    "SHOW_CONFIRM_ORDER_DIALOG", 
    "SHOW_CYBER_SPORT_DIALOG", 
    "SHOW_EXCHANGE_DIALOG", 
    "SHOW_EXCHANGE_DIALOG_MODAL", 
    "SHOW_ICON_DIALOG", 
    "SHOW_ICON_PRICE_DIALOG", 
    "SHOW_PM_CONFIRMATION_DIALOG", 
    "SHOW_SIMPLE_DLG", 
    "SHOW_SYSTEM_MESSAGE_DIALOG", 
    "SHOW_USE_AWARD_SHEET_DIALOG"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SimpleScope__dependencedScopes", 
    "_SimpleScope__parentScope", 
    "_SimpleScope__scopeType", 
    "_setParentScope", 
    "addDependencedScope", 
    "getRecommendedScopeData", 
    "getScopeType", 
    "isInScope", 
    "isOwnerFor", 
    "searchOwnersFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope._setParentScope

- Kind: method
- Signature: (self, parentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.addDependencedScope

- Kind: method
- Signature: (self, simpleScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.getRecommendedScopeData

- Kind: method
- Signature: (self, currentScope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.getScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.isInScope

- Kind: method
- Signature: (self, scopeType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.isOwnerFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.searchOwnersFor

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.StrongholdConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.UnitConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._C_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LEGACY", 
    "PREQUEUE", 
    "UNIT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._DEFAULT_CONFIRM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._P_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._Q_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyConfirmDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyInfoDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nInfoDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta.getEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta.getViewScopeType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._createLeaveIntroMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._createLeaveRallyMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.createLeaveInfoMeta

- Kind: function
- Signature: (unlockCtx, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.createLeavePreQueueMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.createPrbIntroLeaveMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.createPrbLeaveMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.createUnitIntroLeaveMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.createUnitLeaveMeta

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.makeEntityI18nKey

- Kind: function
- Signature: (ctrlType, entityType, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.CTRL_ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.CYBER_SPORT_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons._I18nConfirmDialogButtons__getButtonInfoObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons.getLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogButtons — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nInfoDialogButtons (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta._makeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getButtonLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getTimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.SimpleDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogButtons — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogButtons.getLabels (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogButtons — INHERITS → gui.Scaleform.daapi.view.dialogs.ISimpleDialogButtonsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.I18nInfoDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.PREBATTLE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyLeaveDisabledDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyScopeInfoDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyScopeConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.RallyScopeInfoDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.ShowDialogEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope._setParentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.addDependencedScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.getRecommendedScopeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.getScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.isInScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.isOwnerFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope.searchOwnersFor (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.SimpleScope — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.StrongholdConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta.UnitConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._C_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyConfirmDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyInfoDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nInfoDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.rally_dialog_meta._RallyScopeDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:38Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 40 relationships.
