# gui.Scaleform.framework.managers.event_logging runtime API

- Module: gui.Scaleform.framework.managers.event_logging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:41:30Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework.managers.event_logging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "EVENT_LOG_CONSTANTS", 
    "EventLogManager", 
    "EventLogManagerMeta", 
    "LOG_DEBUG", 
    "LOG_LIMIT", 
    "LOG_WARNING", 
    "PACKAGE_LIMIT", 
    "REQUEST_COOLDOWN", 
    "absolute_import", 
    "itertools", 
    "time"
  ]
}

### gui.Scaleform.framework.managers.event_logging.EVENT_LOG_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
  "attribute_names": [
    "EVENT_CODES", 
    "EVENT_CODE_CLICK", 
    "EVENT_CODE_CONTEXT_MENU_HIDE", 
    "EVENT_CODE_CONTEXT_MENU_SHOW", 
    "EVENT_CODE_DATA", 
    "EVENT_CODE_DOUBLE_CLICK", 
    "EVENT_CODE_HANDLER_INPUT_KEY_DOWN", 
    "EVENT_CODE_HANDLER_INPUT_KEY_UP", 
    "EVENT_CODE_ITEM_BUTTON_CLICK", 
    "EVENT_CODE_ITEM_CLICK", 
    "EVENT_CODE_ITEM_DOUBLE_CLICK", 
    "EVENT_CODE_ITEM_DRAG_OUT", 
    "EVENT_CODE_ITEM_DRAG_OVER", 
    "EVENT_CODE_ITEM_INDEX_CHANGE", 
    "EVENT_CODE_ITEM_PRESS", 
    "EVENT_CODE_ITEM_RELEASE_OUTSIDE", 
    "EVENT_CODE_ITEM_RIGHT_CLICK", 
    "EVENT_CODE_ITEM_ROLL_OUT", 
    "EVENT_CODE_ITEM_ROLL_OVER", 
    "EVENT_CODE_MOUSE_DOWN", 
    "EVENT_CODE_MOUSE_UP", 
    "EVENT_CODE_ON_DROPDOWN_CLOSE", 
    "EVENT_CODE_ON_DROPDOWN_OPEN", 
    "EVENT_CODE_ON_TOOLTIP_HIDE", 
    "EVENT_CODE_ON_TOOLTIP_SHOW", 
    "EVENT_CODE_ON_WINDOW_CLOSE", 
    "EVENT_CODE_ON_WINDOW_MINIMIZE", 
    "EVENT_CODE_ON_WINDOW_OPEN", 
    "EVENT_CODE_ON_WINDOW_RESIZE", 
    "EVENT_CODE_ROLL_OUT", 
    "EVENT_CODE_ROLL_OVER", 
    "EVENT_CODE_VIEWSTAK_ITEM_HIDE", 
    "EVENT_CODE_VIEWSTAK_ITEM_SHOW", 
    "EVENT_CODE_VIEW_LOADED", 
    "EVENT_CODE_VIEW_UNLOADED", 
    "EVENT_TYPES", 
    "EVENT_TYPE_CLICK", 
    "EVENT_TYPE_CONTEXT_MENU_HIDE", 
    "EVENT_TYPE_CONTEXT_MENU_SHOW", 
    "EVENT_TYPE_DATA", 
    "EVENT_TYPE_DOUBLE_CLICK", 
    "EVENT_TYPE_HANDLER_INPUT_KEY_DOWN", 
    "EVENT_TYPE_HANDLER_INPUT_KEY_UP", 
    "EVENT_TYPE_ITEM_BUTTON_CLICK", 
    "EVENT_TYPE_ITEM_CLICK", 
    "EVENT_TYPE_ITEM_DOUBLE_CLICK", 
    "EVENT_TYPE_ITEM_DRAG_OUT", 
    "EVENT_TYPE_ITEM_DRAG_OVER", 
    "EVENT_TYPE_ITEM_INDEX_CHANGE", 
    "EVENT_TYPE_ITEM_PRESS", 
    "EVENT_TYPE_ITEM_RELEASE_OUTSIDE", 
    "EVENT_TYPE_ITEM_RIGHT_CLICK", 
    "EVENT_TYPE_ITEM_ROLL_OUT", 
    "EVENT_TYPE_ITEM_ROLL_OVER", 
    "EVENT_TYPE_MOUSE_DOWN", 
    "EVENT_TYPE_MOUSE_UP", 
    "EVENT_TYPE_ON_DROPDOWN_CLOSE", 
    "EVENT_TYPE_ON_DROPDOWN_OPEN", 
    "EVENT_TYPE_ON_TOOLTIP_HIDE", 
    "EVENT_TYPE_ON_TOOLTIP_SHOW", 
    "EVENT_TYPE_ON_WINDOW_CLOSE", 
    "EVENT_TYPE_ON_WINDOW_MINIMIZE", 
    "EVENT_TYPE_ON_WINDOW_OPEN", 
    "EVENT_TYPE_ON_WINDOW_RESIZE", 
    "EVENT_TYPE_ROLL_OUT", 
    "EVENT_TYPE_ROLL_OVER", 
    "EVENT_TYPE_SYSTEM_MESSAGE_HIDE", 
    "EVENT_TYPE_SYSTEM_MESSAGE_SHOW", 
    "EVENT_TYPE_VIEWSTAK_ITEM_HIDE", 
    "EVENT_TYPE_VIEWSTAK_ITEM_SHOW", 
    "EVENT_TYPE_VIEW_LOADED", 
    "EVENT_TYPE_VIEW_UNLOADED", 
    "IMAGINARY_UIID", 
    "SST_CONTEXT_MENU", 
    "SST_EVENT_LOG", 
    "SST_HANDLE_INPUT", 
    "SST_LOADER", 
    "SST_TOOLTIP", 
    "SST_UI_COMMON", 
    "SST_VIEWSTACK", 
    "SUB_SYSTEMS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventLogManager__addPackageToSendList", 
    "_EventLogManager__encodeEvent", 
    "_EventLogManager__sendPackageToServer", 
    "_EventLogManager__sendSavedPackageToServer", 
    "_populate", 
    "destroy", 
    "logEvent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.EventLogManagerMeta.EventLogManagerMeta"
  ]
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__addPackageToSendList

- Kind: method
- Signature: (self, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__encodeEvent

- Kind: method
- Signature: (self, subSystemType, eventType, uiid, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "subSystemType", 
      "eventType", 
      "uiid", 
      "arg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__sendPackageToServer

- Kind: method
- Signature: (self, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__sendSavedPackageToServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManager.logEvent

- Kind: method
- Signature: (self, subSystemType, eventType, uiid, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "subSystemType", 
      "eventType", 
      "uiid", 
      "arg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/managers/event_logging.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setSystemEnabledS", 
    "logEvent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta.as_setSystemEnabledS

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/EventLogManagerMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta.logEvent

- Kind: method
- Signature: (self, subSystemType, eventType, uiid, arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "subSystemType", 
      "eventType", 
      "uiid", 
      "arg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/EventLogManagerMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.managers.event_logging.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.event_logging.LOG_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.framework.managers.event_logging.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.framework.managers.event_logging.PACKAGE_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.framework.managers.event_logging.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.managers.event_logging.EVENT_LOG_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta.as_setSystemEnabledS (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta.logEvent (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManagerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__addPackageToSendList (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__encodeEvent (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__sendPackageToServer (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager._EventLogManager__sendSavedPackageToServer (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager._populate (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager.destroy (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — DECLARES_METHOD → gui.Scaleform.framework.managers.event_logging.EventLogManager.logEvent (Runtime class dictionary)
- gui.Scaleform.framework.managers.event_logging.EventLogManager — INHERITS → gui.Scaleform.framework.entities.abstract.EventLogManagerMeta.EventLogManagerMeta (Runtime class __bases__)
- gui.Scaleform.framework.managers.event_logging — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.framework.managers.event_logging — IMPORTS → itertools (Runtime module namespace reference)
- gui.Scaleform.framework.managers.event_logging — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:41:30Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 15 relationships.
