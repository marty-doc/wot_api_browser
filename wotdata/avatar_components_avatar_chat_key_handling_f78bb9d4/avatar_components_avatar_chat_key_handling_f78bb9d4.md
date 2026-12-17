# avatar_components.avatar_chat_key_handling runtime API

- Module: avatar_components.avatar_chat_key_handling
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:42Z
- Symbols: 147
- Resources: 0

## Runtime symbols

### avatar_components.avatar_chat_key_handling

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AvatarChatKeyHandling", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "CommandMapping", 
    "CommandNotificationData", 
    "EPIC_SOUND", 
    "Flock", 
    "GUI_CTRL_MODE_FLAG", 
    "IBattleCommunicationsSettings", 
    "MESSENGER_COMMAND_TYPE", 
    "MarkerType", 
    "Matrix", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "Vector3", 
    "_ACTIONS", 
    "_CHAT_COMMAND_DEFINING_SOS_REPLY", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_DELAY_FOR_OPENING_RADIAL_MENU", 
    "_IS_NON_PLAYER_NOTIFICATION", 
    "_PERSONAL_MESSAGE_MUTE_DURATION", 
    "_SKIP_ON_COMMAND_RECEIVED", 
    "_TARGET_ID_IS_ENEMY_VEHICLE", 
    "_logger", 
    "absolute_import", 
    "createTranslationMatrix", 
    "dependency", 
    "g_locationPointManager", 
    "g_messengerEvents", 
    "getBaseTeamAndIDFromUniqueID", 
    "logging", 
    "namedtuple"
  ]
}

### avatar_components.avatar_chat_key_handling.ARENA_BONUS_TYPE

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

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_AvatarChatKeyHandling__activateHandling", 
    "_AvatarChatKeyHandling__createMatrix", 
    "_AvatarChatKeyHandling__deactivateHandling", 
    "_AvatarChatKeyHandling__drawDebugOutput", 
    "_AvatarChatKeyHandling__enableVoices", 
    "_AvatarChatKeyHandling__getAdvancedChatCommandData", 
    "_AvatarChatKeyHandling__getBaseMatrixProvider", 
    "_AvatarChatKeyHandling__getBasePosition", 
    "_AvatarChatKeyHandling__getControlPointPosition", 
    "_AvatarChatKeyHandling__getHQMatrixProvider", 
    "_AvatarChatKeyHandling__getLocationMarkerMatrixProvider", 
    "_AvatarChatKeyHandling__getMatrixProvider", 
    "_AvatarChatKeyHandling__getObjectivePosition", 
    "_AvatarChatKeyHandling__getOriginalCommandID", 
    "_AvatarChatKeyHandling__getSectorBasePosition", 
    "_AvatarChatKeyHandling__getTargetMatrixProvider", 
    "_AvatarChatKeyHandling__getVehicleIDByCmd", 
    "_AvatarChatKeyHandling__getVehicleIDForCmdSender", 
    "_AvatarChatKeyHandling__getVehicleMatrixProvider", 
    "_AvatarChatKeyHandling__isBattleRoyaleSolo", 
    "_AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible", 
    "_AvatarChatKeyHandling__onBattleCommunicationChanged", 
    "_AvatarChatKeyHandling__onCommandReceived", 
    "_AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply", 
    "_AvatarChatKeyHandling__onCommandReceivedCancelReply", 
    "_AvatarChatKeyHandling__onCommandReceivedCommendation", 
    "_AvatarChatKeyHandling__onCommandReceivedReply", 
    "_AvatarChatKeyHandling__onCommandReceivedSupportingAlly", 
    "_AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset", 
    "_AvatarChatKeyHandling__onReplyFeedbackReceived", 
    "_AvatarChatKeyHandling__onStaticMarkerAdded", 
    "_AvatarChatKeyHandling__playSoundNotification", 
    "_AvatarChatKeyHandling__playSoundNotificationOnCommandReceived", 
    "_AvatarChatKeyHandling__resetDebugOutput", 
    "_AvatarChatKeyHandling__switchSoundFXTo", 
    "battleCommunications", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "setKeyHandling"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__activateHandling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__createMatrix

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__deactivateHandling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__drawDebugOutput

- Kind: method
- Signature: (self, matrixProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "matrixProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__enableVoices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "clearQueue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getAdvancedChatCommandData

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBaseMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBasePosition

- Kind: method
- Signature: (self, teamId, baseId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "teamId", 
      "baseId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getControlPointPosition

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getHQMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "destructibleEntityID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getLocationMarkerMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getMatrixProvider

- Kind: method
- Signature: (self, cmd, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getObjectivePosition

- Kind: method
- Signature: (self, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getOriginalCommandID

- Kind: method
- Signature: (self, targetID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getSectorBasePosition

- Kind: method
- Signature: (self, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "baseID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getTargetMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "targetID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDByCmd

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDForCmdSender

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleMatrixProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cmd", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isBattleRoyaleSolo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onBattleCommunicationChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceived

- Kind: method
- Signature: (self, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply

- Kind: method
- Signature: (self, replyToActionName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "replyToActionName", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCancelReply

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCommendation

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedReply

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedSupportingAlly

- Kind: method
- Signature: (self, commandName, cmd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commandName", 
      "cmd"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onStaticMarkerAdded

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "areaID", 
      "creatorID", 
      "position", 
      "markerSymbolName", 
      "markerText", 
      "numberOfReplies", 
      "isTargetForPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "False"
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "notification", 
      "sndPos", 
      "enableVoice", 
      "isSentByPlayer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "True"
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotificationOnCommandReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "cmd", 
      "markerType", 
      "useSoundNotification", 
      "notificationName", 
      "enableVoice"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__resetDebugOutput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__switchSoundFXTo

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.setKeyHandling

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_chat_key_handling.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_chat_key_handling.CallbackDelayer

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

### avatar_components.avatar_chat_key_handling.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer", 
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

### avatar_components.avatar_chat_key_handling.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer", 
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

### avatar_components.avatar_chat_key_handling.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer", 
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

### avatar_components.avatar_chat_key_handling.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer", 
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

### avatar_components.avatar_chat_key_handling.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer", 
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

### avatar_components.avatar_chat_key_handling.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer", 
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

### avatar_components.avatar_chat_key_handling.CommandNotificationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommandNotificationData(matrixProvider, targetID)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "matrixProvider", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### avatar_components.avatar_chat_key_handling.CommandNotificationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.CommandNotificationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommandNotificationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.CommandNotificationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommandNotificationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### avatar_components.avatar_chat_key_handling.CommandNotificationData.matrixProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

### avatar_components.avatar_chat_key_handling.CommandNotificationData.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

### avatar_components.avatar_chat_key_handling.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_chat_key_handling.GUI_CTRL_MODE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showBaseMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCalloutMessages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showInPlayerList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showLocationMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showStickyMarkers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

### avatar_components.avatar_chat_key_handling.MESSENGER_COMMAND_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_chat_key_handling.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### avatar_components.avatar_chat_key_handling.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### avatar_components.avatar_chat_key_handling.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### avatar_components.avatar_chat_key_handling.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### avatar_components.avatar_chat_key_handling.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

### avatar_components.avatar_chat_key_handling._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### avatar_components.avatar_chat_key_handling._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling._DELAY_FOR_OPENING_RADIAL_MENU

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### avatar_components.avatar_chat_key_handling._IS_NON_PLAYER_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### avatar_components.avatar_chat_key_handling._PERSONAL_MESSAGE_MUTE_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### avatar_components.avatar_chat_key_handling._logger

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

### avatar_components.avatar_chat_key_handling.createTranslationMatrix

- Kind: function
- Signature: (translation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "translation"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.g_locationPointManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

### avatar_components.avatar_chat_key_handling.getBaseTeamAndIDFromUniqueID

- Kind: function
- Signature: (uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_chat_key_handling.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__activateHandling (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__createMatrix (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__deactivateHandling (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__drawDebugOutput (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__enableVoices (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getAdvancedChatCommandData (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBaseMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBasePosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getControlPointPosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getHQMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getLocationMarkerMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getObjectivePosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getOriginalCommandID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getSectorBasePosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getTargetMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDByCmd (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDForCmdSender (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isBattleRoyaleSolo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onBattleCommunicationChanged (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceived (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCancelReply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCommendation (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedReply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedSupportingAlly (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onReplyFeedbackReceived (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onStaticMarkerAdded (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotification (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotificationOnCommandReceived (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__resetDebugOutput (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__switchSoundFXTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.handleKey (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.setKeyHandling (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CallbackDelayer.delayCallback (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CallbackDelayer.destroy (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CallbackDelayer.stopCallback (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.CommandNotificationData — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CommandNotificationData._asdict (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CommandNotificationData — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CommandNotificationData._make (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CommandNotificationData — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.CommandNotificationData._replace (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CommandNotificationData — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.CommandNotificationData.matrixProvider (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.CommandNotificationData — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.CommandNotificationData.targetID (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.CommandNotificationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.GUI_CTRL_MODE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.init (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.MESSENGER_COMMAND_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.MarkerType — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.MarkerType.getEnumValueByName (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.applyPoint (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.applyToAxis (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.applyToOrigin (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.applyV4Point (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.applyVector (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.get (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.getElement (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.invert (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.invertOrthonormal (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.lookAt (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.orthogonalProjection (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.perspectiveProjection (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.postMultiply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.preMultiply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.set (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setElement (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setIdentity (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setRotateX (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setRotateY (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setRotateYPR (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setRotateZ (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setScale (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setTranslate (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Matrix.setZero (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.determinant (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.isMirrored (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.pitch (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.roll (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.scale (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.translation (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Matrix.yaw (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.angle (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.cross2D (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.distSqrTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.distTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.dot (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.flatDistSqrTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.flatDistTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.getVector (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.isFinite (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.isZero (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.list (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.normalise (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.scale (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.set (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.setPitchYaw (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.setVector (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.signedAngle (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_METHOD → avatar_components.avatar_chat_key_handling.Vector3.tuple (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.isReference (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.length (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.lengthSquared (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.pitch (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.x (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.y (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.yaw (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — DECLARES_PROPERTY → avatar_components.avatar_chat_key_handling.Vector3.z (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.getActionName (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.isBattleChatAction (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.isUnitChatAction (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS — DECLARES_METHOD → avatar_components.avatar_chat_key_handling._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.avatar_chat_key_handling — EXPOSES_RUNTIME_INSTANCE → battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- avatar_components.avatar_chat_key_handling — IMPORTS → BattleReplay (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling — IMPORTS → CommandMapping (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling — IMPORTS → Flock (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling — IMPORTS → helpers.dependency (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:42Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 144 relationships.
