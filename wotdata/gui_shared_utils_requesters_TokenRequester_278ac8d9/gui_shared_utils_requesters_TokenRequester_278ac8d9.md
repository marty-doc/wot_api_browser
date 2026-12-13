# gui.shared.utils.requesters.TokenRequester runtime API

- Module: gui.shared.utils.requesters.TokenRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:47Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.TokenRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "REQUEST_COOLDOWN", 
    "SequenceIDGenerator", 
    "TOKEN_TYPE", 
    "TokenRequester", 
    "TokenResponse", 
    "_getAccountRepository", 
    "_logger", 
    "_tokenRqs", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "fini", 
    "getTokenRequester", 
    "isPlayerAccount", 
    "logging", 
    "partial", 
    "pickle", 
    "time", 
    "viewvalues"
  ]
}

### gui.shared.utils.requesters.TokenRequester.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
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

### gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator"
}

### gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator"
}

### gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator"
}

### gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator"
}

### gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator"
}

### gui.shared.utils.requesters.TokenRequester.TOKEN_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COOLDOWNS", 
    "SERVICE_NAMES", 
    "WGNI", 
    "WGNI_JWT", 
    "WOTB", 
    "WOTG", 
    "XMPPCS"
  ], 
  "bases": []
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_TokenRequester__clearTimeoutCb", 
    "_TokenRequester__idsGen", 
    "_TokenRequester__onTimeout", 
    "_getRequester", 
    "_loadTimeout", 
    "_onTokenReceived", 
    "canAllowRequest", 
    "clear", 
    "getReqCoolDown", 
    "isInProcess", 
    "lastResponseDelta", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester._TokenRequester__clearTimeoutCb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester._TokenRequester__onTimeout

- Kind: method
- Signature: (self, requestID, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester._getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester._loadTimeout

- Kind: method
- Signature: (self, requestID, tokenType, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester._onTokenReceived

- Kind: method
- Signature: (self, requestID, tokenType, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester.canAllowRequest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester.getReqCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester.isInProcess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester.lastResponseDelta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenRequester.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenRequester"
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_databaseID", 
    "_error", 
    "_receivedAt", 
    "_token", 
    "clear", 
    "getDatabaseID", 
    "getError", 
    "getToken", 
    "hasError", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenResponse"
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse.getDatabaseID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenResponse"
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse.getError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenResponse"
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse.getToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenResponse"
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse.hasError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenResponse"
}

### gui.shared.utils.requesters.TokenRequester.TokenResponse.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.TokenRequester.TokenResponse"
}

### gui.shared.utils.requesters.TokenRequester._getAccountRepository

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester._logger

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

### gui.shared.utils.requesters.TokenRequester._tokenRqs

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.shared.utils.requesters.TokenRequester.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester.getTokenRequester

- Kind: function
- Signature: (tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.TokenRequester.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.TokenRequester.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.max (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.next (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator — DECLARES_PROPERTY → gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator — DECLARES_PROPERTY → gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.shared.utils.requesters.TokenRequester.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester._TokenRequester__clearTimeoutCb (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester._TokenRequester__onTimeout (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester._getRequester (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester._loadTimeout (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester._onTokenReceived (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester.canAllowRequest (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester.getReqCoolDown (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester.isInProcess (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester.lastResponseDelta (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenRequester.request (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenResponse.clear (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenResponse.getDatabaseID (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenResponse.getError (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenResponse.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenResponse.hasError (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — DECLARES_METHOD → gui.shared.utils.requesters.TokenRequester.TokenResponse.isValid (Runtime class dictionary)
- gui.shared.utils.requesters.TokenRequester.TokenResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokenRequester.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.TokenRequester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.TokenRequester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.TokenRequester — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- gui.shared.utils.requesters.TokenRequester — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.utils.requesters.TokenRequester — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:47Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 31 relationships.
