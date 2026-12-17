# avatar_components.avatar_epic_data runtime API

- Module: avatar_components.avatar_epic_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:43Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### avatar_components.avatar_epic_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AvatarEpicData", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CommandMapping", 
    "DEATH_ZONES", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_SOUND", 
    "Event", 
    "ID_TO_BASENAME", 
    "LOG_DEBUG_DEV", 
    "SECTOR_STATE", 
    "VEHICLE_VIEW_STATE", 
    "VHF", 
    "_ATTACKER_POSTFIX", 
    "_COMMAND_TO_LANE_MAPPING", 
    "_DEFENDER_POSTFIX", 
    "_KB_MAPPING", 
    "_MISSION_SECTOR_ID_MAPPING", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "constants", 
    "logging", 
    "randomReservesEvents", 
    "viewitems"
  ]
}

### avatar_components.avatar_epic_data.AvatarEpicData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_AvatarEpicData__playSound", 
    "_AvatarEpicData__sendGlobalChatCmdIfPossible", 
    "enableFrontLineDevInfo", 
    "enteringProtectionZone", 
    "frontLineInformationUpdate", 
    "handleKey", 
    "leavingProtectionZone", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCrewRoleFactorAndRankUpdate", 
    "onDestructibleDestroyed", 
    "onRandomReserveOffer", 
    "onRankUpdate", 
    "onSectorBaseAction", 
    "onSectorShooting", 
    "onStepRepairPointAction", 
    "onXPUpdated", 
    "protectionZoneShooting", 
    "showDestructibleShotResults", 
    "syncPurchasedAbilities", 
    "toggleFrontLineDevInfo", 
    "welcomeToSector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_epic_data.AvatarEpicData._AvatarEpicData__playSound

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData._AvatarEpicData__sendGlobalChatCmdIfPossible

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.enableFrontLineDevInfo

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.enteringProtectionZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.frontLineInformationUpdate

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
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
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.leavingProtectionZone

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onCrewRoleFactorAndRankUpdate

- Kind: method
- Signature: (self, newFactor, allyVehID, allyNewRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newFactor", 
      "allyVehID", 
      "allyNewRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onDestructibleDestroyed

- Kind: method
- Signature: (self, destructibleEntityID, shooterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "destructibleEntityID", 
      "shooterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onRandomReserveOffer

- Kind: method
- Signature: (self, offer, level, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "offer", 
      "level", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onRankUpdate

- Kind: method
- Signature: (self, newRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newRank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onSectorBaseAction

- Kind: method
- Signature: (self, sectorBaseID, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sectorBaseID", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onSectorShooting

- Kind: method
- Signature: (self, sectorID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onStepRepairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime, pointsHealed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime", 
      "pointsHealed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.onXPUpdated

- Kind: method
- Signature: (self, xpValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xpValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.protectionZoneShooting

- Kind: method
- Signature: (self, zoneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoneID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.showDestructibleShotResults

- Kind: method
- Signature: (self, destructibleEntityID, hitFlagsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "destructibleEntityID", 
      "hitFlagsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.syncPurchasedAbilities

- Kind: method
- Signature: (self, purchasedAbilities)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchasedAbilities"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.toggleFrontLineDevInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.AvatarEpicData.welcomeToSector

- Kind: method
- Signature: (self, sectorID, groupID, groupState, goodGroup, actionTime, actionDuration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.avatar_epic_data.AvatarEpicData", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "sectorID", 
      "groupID", 
      "groupState", 
      "goodGroup", 
      "actionTime", 
      "actionDuration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/avatar_epic_data.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.avatar_epic_data.BATTLE_CHAT_COMMAND_NAMES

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

### avatar_components.avatar_epic_data.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_epic_data.DEATH_ZONES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "SECTOR_AIRSTRIKE", 
    "SECTOR_AIRSUPPORT", 
    "SECTOR_BOMBING", 
    "STATIC"
  ], 
  "bases": []
}

### avatar_components.avatar_epic_data.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_epic_data.EPIC_SOUND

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

### avatar_components.avatar_epic_data.LOG_DEBUG_DEV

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

### avatar_components.avatar_epic_data.SECTOR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BOMBING", 
    "CAPTURED", 
    "CLOSED", 
    "OPEN", 
    "TRANSITION"
  ], 
  "bases": []
}

### avatar_components.avatar_epic_data.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.avatar_epic_data.VHF

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

### avatar_components.avatar_epic_data._ATTACKER_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### avatar_components.avatar_epic_data._DEFENDER_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### avatar_components.avatar_epic_data._logger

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

### avatar_components.avatar_epic_data.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

### avatar_components.avatar_epic_data.viewitems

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

- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData._AvatarEpicData__playSound (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData._AvatarEpicData__sendGlobalChatCmdIfPossible (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.enableFrontLineDevInfo (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.enteringProtectionZone (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.frontLineInformationUpdate (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.handleKey (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.leavingProtectionZone (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onCrewRoleFactorAndRankUpdate (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onDestructibleDestroyed (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onRandomReserveOffer (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onRankUpdate (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onSectorBaseAction (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onSectorShooting (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onStepRepairPointAction (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.onXPUpdated (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.protectionZoneShooting (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.showDestructibleShotResults (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.syncPurchasedAbilities (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.toggleFrontLineDevInfo (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — DECLARES_METHOD → avatar_components.avatar_epic_data.AvatarEpicData.welcomeToSector (Runtime class dictionary)
- avatar_components.avatar_epic_data.AvatarEpicData — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_epic_data.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_epic_data.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_epic_data.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_epic_data.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_epic_data.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_epic_data.VHF — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)
- avatar_components.avatar_epic_data — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.avatar_epic_data — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- avatar_components.avatar_epic_data — IMPORTS → BigWorld (Runtime module namespace reference)
- avatar_components.avatar_epic_data — IMPORTS → CommandMapping (Runtime module namespace reference)
- avatar_components.avatar_epic_data — IMPORTS → Event (Runtime module namespace reference)
- avatar_components.avatar_epic_data — IMPORTS → constants (Runtime module namespace reference)
- avatar_components.avatar_epic_data — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- avatar_components.avatar_epic_data — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:43Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 37 relationships.
