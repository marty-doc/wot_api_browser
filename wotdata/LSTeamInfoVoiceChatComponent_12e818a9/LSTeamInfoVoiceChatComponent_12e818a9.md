# LSTeamInfoVoiceChatComponent runtime API

- Module: LSTeamInfoVoiceChatComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:21Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### LSTeamInfoVoiceChatComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "LSKeys", 
    "LSTeamInfoVoiceChatComponent", 
    "REQUEST_COOLDOWN", 
    "VOIP", 
    "absolute_import", 
    "avatar_getter", 
    "typing"
  ]
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/script_component/DynamicScriptComponent.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSTeamInfoVoiceChatComponent.DynamicScriptComponent"
}

### LSTeamInfoVoiceChatComponent.LSKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "VOIP_CONNECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### LSTeamInfoVoiceChatComponent.LSKeys.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSKeys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSKeys.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSKeys", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "static"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_control/arena_info/arena_vos.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSTeamInfoVoiceChatComponent__invalidateTeamVivoxChannel", 
    "_LSTeamInfoVoiceChatComponent__onJoinedVoipChannel", 
    "_LSTeamInfoVoiceChatComponent__onLeftVoipChannel", 
    "_LSTeamInfoVoiceChatComponent__updateVivoxPresence", 
    "_LSTeamInfoVoiceChatComponent__updateVoipConnection", 
    "_onAvatarReady", 
    "onDestroy", 
    "set_teamVivoxChannel"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__invalidateTeamVivoxChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onJoinedVoipChannel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onLeftVoipChannel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVivoxPresence

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVoipConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.set_teamVivoxChannel

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSTeamInfoVoiceChatComponent.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### LSTeamInfoVoiceChatComponent.REQUEST_COOLDOWN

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

- LSTeamInfoVoiceChatComponent.CallbackDelayer — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSTeamInfoVoiceChatComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSTeamInfoVoiceChatComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSTeamInfoVoiceChatComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSTeamInfoVoiceChatComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.LSKeys — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSKeys.getKeys (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSKeys — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSKeys.getSortingKeys (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSKeys — INHERITS → enum.Enum (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__invalidateTeamVivoxChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onJoinedVoipChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__onLeftVoipChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVivoxPresence (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._LSTeamInfoVoiceChatComponent__updateVoipConnection (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent._onAvatarReady (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.onDestroy (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — DECLARES_METHOD → LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent.set_teamVivoxChannel (Runtime class dictionary)
- LSTeamInfoVoiceChatComponent.LSTeamInfoVoiceChatComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSTeamInfoVoiceChatComponent — IMPORTS → VOIP (Runtime module namespace reference)
- LSTeamInfoVoiceChatComponent — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- LSTeamInfoVoiceChatComponent — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:21Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
