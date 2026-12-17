# VOIP.VOIPManager runtime API

- Module: VOIP.VOIPManager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:20Z
- Symbols: 207
- Resources: 0

## Runtime symbols

### VOIP.VOIPManager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "CLIENT_INACTIVITY_TIMEOUT", 
    "Event", 
    "ISettingsCore", 
    "MessengerStorageDescriptor", 
    "MutedFindCriteria", 
    "PROTO_TYPE", 
    "SOUND", 
    "STATE", 
    "Settings", 
    "SoundGroups", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "UsersStorage", 
    "VOIPCommon", 
    "VOIPFsm", 
    "VOIPHandler", 
    "VOIPManager", 
    "VOIP_CREDS_MODE_CHANNEL_REFRESH", 
    "VOIP_SUPPORTED_API", 
    "_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_BACK_OFF_MAX_DELAY", 
    "_BACK_OFF_MIN_DELAY", 
    "_BACK_OFF_MODIFIER", 
    "_LOG_DIGITS", 
    "_LOG_REPEAT_BURST", 
    "_LOG_REPEAT_KEYS_MAX", 
    "_LOG_REPEAT_WINDOW", 
    "_logger", 
    "absolute_import", 
    "backoff", 
    "dependency", 
    "g_messengerEvents", 
    "getPlayerDatabaseID", 
    "logging", 
    "proto_getter", 
    "range", 
    "re", 
    "round_py2_style_int", 
    "viewitems"
  ]
}

### VOIP.VOIPManager.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### VOIP.VOIPManager.CLIENT_INACTIVITY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

### VOIP.VOIPManager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

### VOIP.VOIPManager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

### VOIP.VOIPManager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

### VOIP.VOIPManager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.ISettingsCore"
}

### VOIP.VOIPManager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.MessengerStorageDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### VOIP.VOIPManager.MessengerStorageDescriptor.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.MessengerStorageDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/descriptor.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.MutedFindCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.shared_find_criteria.UserTagsFindCriteria"
  ]
}

### VOIP.VOIPManager.PROTO_TYPE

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

### VOIP.VOIPManager.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### VOIP.VOIPManager.STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "JOINED_CHANNEL", 
    "JOINING_CHANNEL", 
    "LEAVING_CHANNEL", 
    "LOGGED_IN", 
    "LOGGING_IN", 
    "LOGGING_OUT", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.USER_ACTION_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### VOIP.VOIPManager.UsersStorage._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage._getServerRevKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage._setCachedData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage._syncEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.addEmptyGroup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.addUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.changeEmptyGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "exclude", 
      "include"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.clearBreakers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getClanMembersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exCurrent"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getEmptyGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getGroupsDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "includeEmpty"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "criteria", 
      "iterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getOpenedGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getUser

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "userID", 
      "protoType", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.getUserGuiType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.isClanMember

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.isGroupEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.isGroupExists

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.markAsBreaker

- Kind: method
- Signature: (self, userID, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "userID", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.reduce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.removeTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tags", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.removeUser

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.setClanMembersList

- Kind: method
- Signature: (self, members)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "members"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.setOpenedGroups

- Kind: method
- Signature: (self, category, name, isOpened)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "category", 
      "name", 
      "isOpened"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.setUser

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.UsersStorage.switch

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.UsersStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/storage/UsersStorage.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPFsm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VOIPFsm__setState", 
    "getState", 
    "inNoneState", 
    "reset", 
    "start", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.VOIPFsm._VOIPFsm__setState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPFsm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPFsm.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPFsm.inNoneState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPFsm.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPFsm.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPFsm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPFsm.update

- Kind: method
- Signature: (self, voip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPFsm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "voip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPFsm.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "onCaptureDevicesArrived", 
    "onLog", 
    "onLoginStateChange", 
    "onMuteLocalMic", 
    "onNetworkTest", 
    "onParticipantAdded", 
    "onParticipantRemoved", 
    "onParticipantUpdated", 
    "onSessionAdded", 
    "onSessionRemoved", 
    "onSetCaptureDevice", 
    "onSetLocalMicVolume", 
    "onSetLocalSpeakerVolume", 
    "onVoipDestroyed", 
    "onVoipInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager.VOIPHandler.onCaptureDevicesArrived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onLog

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onLoginStateChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onMuteLocalMic

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onNetworkTest

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onParticipantAdded

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onParticipantRemoved

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onParticipantUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onSessionAdded

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onSessionRemoved

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onSetCaptureDevice

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onSetLocalMicVolume

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onSetLocalSpeakerVolume

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onVoipDestroyed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPHandler.onVoipInited

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPHandler.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "_VOIPManager__armChannelTokenTimeout", 
    "_VOIPManager__cancelChannelTokenTimeout", 
    "_VOIPManager__cancelReloginCallback", 
    "_VOIPManager__clearDesiredChannel", 
    "_VOIPManager__clearUser", 
    "_VOIPManager__disable", 
    "_VOIPManager__dropPendingRelogin", 
    "_VOIPManager__enable", 
    "_VOIPManager__evaluateAutoJoinChannel", 
    "_VOIPManager__extractDBIDFromURI", 
    "_VOIPManager__getPlayerName", 
    "_VOIPManager__isAnyoneTalking", 
    "_VOIPManager__isAutoJoinChannel", 
    "_VOIPManager__joinChannel", 
    "_VOIPManager__leaveChannel", 
    "_VOIPManager__login", 
    "_VOIPManager__loginUser", 
    "_VOIPManager__loginUserOnCallback", 
    "_VOIPManager__me_onChannelAvailable", 
    "_VOIPManager__me_onChannelLost", 
    "_VOIPManager__me_onCredentialFailed", 
    "_VOIPManager__me_onCredentialReceived", 
    "_VOIPManager__me_onUserActionReceived", 
    "_VOIPManager__me_onUsersListReceived", 
    "_VOIPManager__muffleMasterVolume", 
    "_VOIPManager__muteParticipantForMe", 
    "_VOIPManager__onChannelTokenTimeout", 
    "_VOIPManager__onChatActionMute", 
    "_VOIPManager__onStateChanged", 
    "_VOIPManager__reloginUser", 
    "_VOIPManager__requestChannelToken", 
    "_VOIPManager__requestCredentials", 
    "_VOIPManager__resetToInitializedState", 
    "_VOIPManager__restoreMasterVolume", 
    "_VOIPManager__sendLeaveChannelCommand", 
    "_VOIPManager__setAvailableChannel", 
    "_VOIPManager__setMicMute", 
    "_VOIPManager__setReloginCallback", 
    "_VOIPManager__setVolume", 
    "_VOIPManager__takeWarningSlot", 
    "applyChannelSetting", 
    "bwProto", 
    "destroy", 
    "enable", 
    "enableCurrentChannel", 
    "enterTestChannel", 
    "finalise", 
    "getAPI", 
    "getCaptureDevices", 
    "getCaptureDevicesNames", 
    "getCurrentCaptureDevice", 
    "getCurrentChannel", 
    "getState", 
    "getUser", 
    "getVOIPDomain", 
    "hasDesiredChannel", 
    "initialize", 
    "isChannelAvailable", 
    "isCurrentChannelEnabled", 
    "isEnabled", 
    "isInDesiredChannel", 
    "isInTesting", 
    "isInitialized", 
    "isInitializing", 
    "isLiveKit", 
    "isLoggedIn", 
    "isNotInitialized", 
    "isParticipantTalking", 
    "isVoiceSupported", 
    "leaveTestChannel", 
    "logout", 
    "onCaptureDevicesArrived", 
    "onConnected", 
    "onDisconnected", 
    "onLog", 
    "onLoginStateChange", 
    "onMuteLocalMic", 
    "onNetworkTest", 
    "onParticipantAdded", 
    "onParticipantRemoved", 
    "onParticipantUpdated", 
    "onSessionAdded", 
    "onSessionRemoved", 
    "onSetCaptureDevice", 
    "onSetLocalMicVolume", 
    "onSetLocalSpeakerVolume", 
    "onVoipDestroyed", 
    "onVoipInited", 
    "proto", 
    "requestCaptureDevices", 
    "setCaptureDevice", 
    "setMasterVolume", 
    "setMicMute", 
    "setMicrophoneVolume", 
    "setVoiceActivation", 
    "settingsCore", 
    "usersStorage"
  ], 
  "bases": [
    "VOIP.VOIPHandler.VOIPHandler"
  ]
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__armChannelTokenTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__cancelChannelTokenTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__cancelReloginCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__clearDesiredChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__clearUser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__dropPendingRelogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__enable

- Kind: method
- Signature: (self, isInitFromPrefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInitFromPrefs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__evaluateAutoJoinChannel

- Kind: method
- Signature: (self, newChannel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newChannel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__extractDBIDFromURI

- Kind: method
- Signature: (self, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uri"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__getPlayerName

- Kind: method
- Signature: (defaultName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "defaultName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__isAnyoneTalking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__isAutoJoinChannel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__joinChannel

- Kind: method
- Signature: (self, channel, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__leaveChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__login

- Kind: method
- Signature: (self, name, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__loginUser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__loginUserOnCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelAvailable

- Kind: method
- Signature: (self, uri, pwd, isRejoin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uri", 
      "pwd", 
      "isRejoin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelLost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialReceived

- Kind: method
- Signature: (self, name, pwd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "pwd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUserActionReceived

- Kind: method
- Signature: (self, actionID, user, shadowMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "actionID", 
      "user", 
      "shadowMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUsersListReceived

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__muffleMasterVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__muteParticipantForMe

- Kind: method
- Signature: (self, dbid, mute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbid", 
      "mute"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__onChannelTokenTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__onChatActionMute

- Kind: method
- Signature: (self, dbid, muted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbid", 
      "muted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__onStateChanged

- Kind: method
- Signature: (self, oldState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__reloginUser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__requestChannelToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__requestCredentials

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__resetToInitializedState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__restoreMasterVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__sendLeaveChannelCommand

- Kind: method
- Signature: (self, channel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "channel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setAvailableChannel

- Kind: method
- Signature: (self, channel, password)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "channel", 
      "password"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setMicMute

- Kind: method
- Signature: (self, muted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "muted"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 710, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setReloginCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__setVolume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager._VOIPManager__takeWarningSlot

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.applyChannelSetting

- Kind: method
- Signature: (self, isEnabled, channelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnabled", 
      "channelID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "isInitFromPrefs"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.enableCurrentChannel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isEnabled", 
      "autoEnableVOIP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.enterTestChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.finalise

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getAPI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getCaptureDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getCaptureDevicesNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getCurrentCaptureDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getCurrentChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getUser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.getVOIPDomain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.hasDesiredChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.initialize

- Kind: method
- Signature: (self, domain, server, livekitServer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "domain", 
      "server", 
      "livekitServer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isChannelAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isCurrentChannelEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isInDesiredChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isInTesting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isInitialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isInitializing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isLiveKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isLoggedIn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isNotInitialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isParticipantTalking

- Kind: method
- Signature: (self, dbid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.isVoiceSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.leaveTestChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.logout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onCaptureDevicesArrived

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onLog

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onLoginStateChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onMuteLocalMic

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onNetworkTest

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onParticipantAdded

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onParticipantRemoved

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onParticipantUpdated

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onSessionAdded

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onSessionRemoved

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onSetCaptureDevice

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onSetLocalMicVolume

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onSetLocalSpeakerVolume

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onVoipDestroyed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.onVoipInited

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.requestCaptureDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.setCaptureDevice

- Kind: method
- Signature: (self, deviceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deviceName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.setMasterVolume

- Kind: method
- Signature: (self, attenuation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attenuation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.setMicMute

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "muted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.setMicrophoneVolume

- Kind: method
- Signature: (self, attenuation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attenuation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIPManager.setVoiceActivation

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.VOIPManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/VOIP/VOIPManager.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.VOIP_CREDS_MODE_CHANNEL_REFRESH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager.VOIP_SUPPORTED_API

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LIVEKIT", 
    "VIVOX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPManager._BACK_OFF_EXP_RANDOM_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### VOIP.VOIPManager._BACK_OFF_MAX_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._BACK_OFF_MIN_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._BACK_OFF_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._LOG_REPEAT_BURST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._LOG_REPEAT_KEYS_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VOIP.VOIPManager._LOG_REPEAT_WINDOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### VOIP.VOIPManager._logger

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

### VOIP.VOIPManager.getPlayerDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.proto_getter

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

### VOIP.VOIPManager.proto_getter.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.proto_getter", 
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

### VOIP.VOIPManager.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### VOIP.VOIPManager.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VOIP.VOIPManager.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VOIP.VOIPManager.range"
}

### VOIP.VOIPManager.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### VOIP.VOIPManager.viewitems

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

- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.applySetting (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.applySettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.applyStorages (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.clear (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.clearStorages (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.confirmChanges (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.fini (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.getSetting (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.init (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.packSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.previewSetting (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.revertSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_METHOD → VOIP.VOIPManager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- VOIP.VOIPManager.ISettingsCore — DECLARES_PROPERTY → VOIP.VOIPManager.ISettingsCore.interfaceScale (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore — DECLARES_PROPERTY → VOIP.VOIPManager.ISettingsCore.isReady (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore — DECLARES_PROPERTY → VOIP.VOIPManager.ISettingsCore.options (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore — DECLARES_PROPERTY → VOIP.VOIPManager.ISettingsCore.serverSettings (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore — DECLARES_PROPERTY → VOIP.VOIPManager.ISettingsCore.storages (Runtime property descriptor)
- VOIP.VOIPManager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.MessengerStorageDescriptor — DECLARES_METHOD → VOIP.VOIPManager.MessengerStorageDescriptor.get (Runtime class dictionary)
- VOIP.VOIPManager.MessengerStorageDescriptor — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- VOIP.VOIPManager.MutedFindCriteria — INHERITS → messenger.proto.shared_find_criteria.UserTagsFindCriteria (Runtime class __bases__)
- VOIP.VOIPManager.PROTO_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- VOIP.VOIPManager.STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.USER_ACTION_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.USER_TAG — DECLARES_METHOD → VOIP.VOIPManager.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG — DECLARES_METHOD → VOIP.VOIPManager.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG — DECLARES_METHOD → VOIP.VOIPManager.USER_TAG.filterSharedTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG — DECLARES_METHOD → VOIP.VOIPManager.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- VOIP.VOIPManager.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage._getCachedData (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage._getServerRevKey (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage._setCachedData (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.addEmptyGroup (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.addUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.all (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.clear (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.clearBreakers (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getCount (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getEmptyGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getGroupsDict (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getList (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getOpenedGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.getUserGuiType (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.isClanMember (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.isGroupEmpty (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.isGroupExists (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.markAsBreaker (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.reduce (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.removeTags (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.removeUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.setClanMembersList (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.setOpenedGroups (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.setUser (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — DECLARES_METHOD → VOIP.VOIPManager.UsersStorage.switch (Runtime class dictionary)
- VOIP.VOIPManager.UsersStorage — INHERITS → messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- VOIP.VOIPManager.VOIPFsm — DECLARES_METHOD → VOIP.VOIPManager.VOIPFsm._VOIPFsm__setState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm — DECLARES_METHOD → VOIP.VOIPManager.VOIPFsm.getState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm — DECLARES_METHOD → VOIP.VOIPManager.VOIPFsm.inNoneState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm — DECLARES_METHOD → VOIP.VOIPManager.VOIPFsm.reset (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm — DECLARES_METHOD → VOIP.VOIPManager.VOIPFsm.start (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm — DECLARES_METHOD → VOIP.VOIPManager.VOIPFsm.update (Runtime class dictionary)
- VOIP.VOIPManager.VOIPFsm — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onCaptureDevicesArrived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onLog (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onLoginStateChange (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onMuteLocalMic (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onNetworkTest (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onParticipantAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onParticipantRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onParticipantUpdated (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onSessionAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onSessionRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onSetCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onSetLocalMicVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onSetLocalSpeakerVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onVoipDestroyed (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — DECLARES_METHOD → VOIP.VOIPManager.VOIPHandler.onVoipInited (Runtime class dictionary)
- VOIP.VOIPManager.VOIPHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__armChannelTokenTimeout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__cancelChannelTokenTimeout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__cancelReloginCallback (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__clearDesiredChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__clearUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__disable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__dropPendingRelogin (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__enable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__evaluateAutoJoinChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__extractDBIDFromURI (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__getPlayerName (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__isAnyoneTalking (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__isAutoJoinChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__joinChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__leaveChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__login (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__loginUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__loginUserOnCallback (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelAvailable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__me_onChannelLost (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialFailed (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__me_onCredentialReceived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUserActionReceived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__me_onUsersListReceived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__muffleMasterVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__muteParticipantForMe (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__onChannelTokenTimeout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__onChatActionMute (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__onStateChanged (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__reloginUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__requestChannelToken (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__requestCredentials (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__resetToInitializedState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__restoreMasterVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__sendLeaveChannelCommand (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__setAvailableChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__setMicMute (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__setReloginCallback (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__setVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager._VOIPManager__takeWarningSlot (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.applyChannelSetting (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.destroy (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.enable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.enableCurrentChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.enterTestChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.finalise (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getAPI (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getCaptureDevices (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getCaptureDevicesNames (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getCurrentCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getCurrentChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getState (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getUser (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.getVOIPDomain (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.hasDesiredChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.initialize (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isChannelAvailable (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isCurrentChannelEnabled (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isEnabled (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isInDesiredChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isInTesting (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isInitialized (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isInitializing (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isLiveKit (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isLoggedIn (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isNotInitialized (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isParticipantTalking (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.isVoiceSupported (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.leaveTestChannel (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.logout (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onCaptureDevicesArrived (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onConnected (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onDisconnected (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onLog (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onLoginStateChange (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onMuteLocalMic (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onNetworkTest (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onParticipantAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onParticipantRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onParticipantUpdated (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onSessionAdded (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onSessionRemoved (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onSetCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onSetLocalMicVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onSetLocalSpeakerVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onVoipDestroyed (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.onVoipInited (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.requestCaptureDevices (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.setCaptureDevice (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.setMasterVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.setMicMute (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.setMicrophoneVolume (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — DECLARES_METHOD → VOIP.VOIPManager.VOIPManager.setVoiceActivation (Runtime class dictionary)
- VOIP.VOIPManager.VOIPManager — INHERITS → VOIP.VOIPHandler.VOIPHandler (Runtime class __bases__)
- VOIP.VOIPManager.VOIP_SUPPORTED_API — INHERITS → __builtin__.object (Runtime class __bases__)
- VOIP.VOIPManager.proto_getter — DECLARES_METHOD → VOIP.VOIPManager.proto_getter.get (Runtime class dictionary)
- VOIP.VOIPManager.proto_getter — INHERITS → messenger.proto._proto_type_getter (Runtime class __bases__)
- VOIP.VOIPManager.range — DECLARES_METHOD → VOIP.VOIPManager.range._newrange__getitem_slice (Runtime class dictionary)
- VOIP.VOIPManager.range — DECLARES_METHOD → VOIP.VOIPManager.range.count (Runtime class dictionary)
- VOIP.VOIPManager.range — DECLARES_METHOD → VOIP.VOIPManager.range.index (Runtime class dictionary)
- VOIP.VOIPManager.range — DECLARES_PROPERTY → VOIP.VOIPManager.range.start (Runtime property descriptor)
- VOIP.VOIPManager.range — DECLARES_PROPERTY → VOIP.VOIPManager.range.step (Runtime property descriptor)
- VOIP.VOIPManager.range — DECLARES_PROPERTY → VOIP.VOIPManager.range.stop (Runtime property descriptor)
- VOIP.VOIPManager.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- VOIP.VOIPManager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- VOIP.VOIPManager — IMPORTS → BigWorld (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → Event (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → Settings (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → SoundGroups (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → VOIP.VOIPCommon (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → gui.shared.utils.backoff (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → logging (Runtime module namespace reference)
- VOIP.VOIPManager — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:20Z | runtime_introspection | Read-only REPL inventory: 207 symbols and 202 relationships.
