# gui.anonymizer.contacts_uploader runtime API

- Module: gui.anonymizer.contacts_uploader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:39Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.anonymizer.contacts_uploader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountCommands", 
    "BattleUserActions", 
    "BigWorld", 
    "CLIENT_ACTION_ID", 
    "ContactsUploader", 
    "PROTO_TYPE", 
    "REQUEST_COOLDOWN", 
    "_logger", 
    "g_messengerEvents", 
    "logging", 
    "proto_getter", 
    "typing"
  ]
}

### gui.anonymizer.contacts_uploader.BattleUserActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_IGNORED", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.contacts_uploader.CLIENT_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.contacts_uploader.ContactsUploader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ContactsUploader__arenaUniqueID", 
    "_ContactsUploader__callbackID", 
    "_ContactsUploader__idToActions", 
    "_ContactsUploader__idToNames", 
    "_ContactsUploader__onFlushResponse", 
    "_ContactsUploader__tryUploadContact", 
    "_flushArenaRelations", 
    "_onShadowActionDone", 
    "_onShadowActionFailed", 
    "arenaUniqueID", 
    "fini", 
    "init", 
    "isProcessing", 
    "proto", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.contacts_uploader.ContactsUploader._ContactsUploader__onFlushResponse

- Kind: method
- Signature: (self, _, resultID, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "resultID", 
      "__"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader._ContactsUploader__tryUploadContact

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "leftActions"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader._flushArenaRelations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader._onShadowActionDone

- Kind: method
- Signature: (self, dbID, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "actionID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader._onShadowActionFailed

- Kind: method
- Signature: (self, dbID, actionID, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dbID", 
      "actionID", 
      "error"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader"
}

### gui.anonymizer.contacts_uploader.ContactsUploader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader.isProcessing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader"
}

### gui.anonymizer.contacts_uploader.ContactsUploader.start

- Kind: method
- Signature: (self, arenaUniqueID, contactsBlob)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "contactsBlob"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.ContactsUploader.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.ContactsUploader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/contacts_uploader.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.contacts_uploader.PROTO_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.contacts_uploader.REQUEST_COOLDOWN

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

### gui.anonymizer.contacts_uploader._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.anonymizer.contacts_uploader.proto_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.anonymizer.contacts_uploader.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.contacts_uploader.proto_getter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/__init__.py", 
    "first_line": 200, 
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

- gui.anonymizer.contacts_uploader.BattleUserActions — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.anonymizer.contacts_uploader.CLIENT_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader._ContactsUploader__onFlushResponse (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader._ContactsUploader__tryUploadContact (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader._flushArenaRelations (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader._onShadowActionDone (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader._onShadowActionFailed (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader.fini (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader.init (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader.start (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_METHOD → gui.anonymizer.contacts_uploader.ContactsUploader.stop (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_PROPERTY → gui.anonymizer.contacts_uploader.ContactsUploader.arenaUniqueID (Runtime property descriptor)
- gui.anonymizer.contacts_uploader.ContactsUploader — DECLARES_PROPERTY → gui.anonymizer.contacts_uploader.ContactsUploader.isProcessing (Runtime property descriptor)
- gui.anonymizer.contacts_uploader.ContactsUploader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.anonymizer.contacts_uploader.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.anonymizer.contacts_uploader.proto_getter — DECLARES_METHOD → gui.anonymizer.contacts_uploader.proto_getter.get (Runtime class dictionary)
- gui.anonymizer.contacts_uploader.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.anonymizer.contacts_uploader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.anonymizer.contacts_uploader — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.anonymizer.contacts_uploader — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.anonymizer.contacts_uploader — IMPORTS → logging (Runtime module namespace reference)
- gui.anonymizer.contacts_uploader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:39Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 22 relationships.
