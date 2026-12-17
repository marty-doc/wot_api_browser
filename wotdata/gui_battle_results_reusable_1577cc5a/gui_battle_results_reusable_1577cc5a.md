# gui.battle_results.reusable runtime API

- Module: gui.battle_results.reusable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:25Z
- Symbols: 379
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AvatarInfo", 
    "AvatarsInfo", 
    "BattlePassProgress", 
    "CommonInfo", 
    "FairplayViolationsInfo", 
    "IItemsCache", 
    "ILobbyContext", 
    "LOG_WARNING", 
    "PREMIUM_STATE", 
    "PersonalInfo", 
    "PlayerInfo", 
    "PlayersInfo", 
    "ReusableInfoFactory", 
    "SquadBonusInfo", 
    "TeamBasesInfo", 
    "VehicleDetailedInfo", 
    "VehicleSummarizeInfo", 
    "VehiclesInfo", 
    "_CAPS", 
    "_RECORD", 
    "_ReusableInfo", 
    "_TEAM_RESULT", 
    "_createPostbattleSquadFinder", 
    "_fetchRecord", 
    "avatars", 
    "collectPostbattleSquadFinder", 
    "common", 
    "createReusableInfo", 
    "dependency", 
    "economics_records", 
    "extension_utils", 
    "getAccountDatabaseID", 
    "personal", 
    "players", 
    "records", 
    "shared", 
    "sort_keys", 
    "squad_finder", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

### gui.battle_results.reusable.ARENA_BONUS_TYPE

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

### gui.battle_results.reusable.AvatarInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_AvatarInfo__accRank", 
    "_AvatarInfo__avatarDamageDealt", 
    "_AvatarInfo__avatarDamaged", 
    "_AvatarInfo__avatarKills", 
    "_AvatarInfo__badge", 
    "_AvatarInfo__badgesInfo", 
    "_AvatarInfo__extInfo", 
    "_AvatarInfo__fairplayViolations", 
    "_AvatarInfo__prevAccRank", 
    "_AvatarInfo__suffixBadge", 
    "_AvatarInfo__totalDamaged", 
    "accRank", 
    "avatarDamageDealt", 
    "avatarDamaged", 
    "avatarKills", 
    "badge", 
    "extensionInfo", 
    "getFullBadgeInfo", 
    "hasPenalties", 
    "prevAccRank", 
    "suffixBadge", 
    "totalDamaged"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

### gui.battle_results.reusable.AvatarInfo.accRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.avatarDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.avatarDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.avatarKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.extensionInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.getFullBadgeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.AvatarInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/avatars.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.AvatarInfo.hasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.AvatarInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/avatars.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.AvatarInfo.prevAccRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.suffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarInfo.totalDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.AvatarInfo"
}

### gui.battle_results.reusable.AvatarsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AvatarsInfo__avatars", 
    "_AvatarsInfo__bonusType", 
    "getAvatarInfo"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.AvatarsInfo.getAvatarInfo

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.AvatarsInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/avatars.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_BattlePassProgress__BATTLE_PASS_POINTS", 
    "_BattlePassProgress__battlePassController", 
    "_BattlePassProgress__eventsCache", 
    "_BattlePassProgress__getRewardType", 
    "_BattlePassProgress__initExtendedData", 
    "_BattlePassProgress__isQuestCompleted", 
    "availablePoints", 
    "battlePassComplete", 
    "bonusCapPoints", 
    "bpTopExternalPoints", 
    "bpTopExternalPointsTotalAmount", 
    "bpTopPoints", 
    "currentChapterID", 
    "getCurrentLevel", 
    "getCurrentLevelPoints", 
    "getLevelAwards", 
    "getLevelAwardsByType", 
    "getMaxLevelPoints", 
    "getPointsDiff", 
    "getPreviousLevel", 
    "hasBattlePass", 
    "hasProgress", 
    "isApplied", 
    "isDone", 
    "isLevelMax", 
    "isLevelReached", 
    "pointsAux", 
    "previousChapterID", 
    "questPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__getRewardType

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__initExtendedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__isQuestCompleted

- Kind: method
- Signature: (_, previousProgress, currentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "previousProgress", 
      "currentProgress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.availablePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.battlePassComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.bonusCapPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.bpTopExternalPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.bpTopExternalPointsTotalAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.bpTopPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.currentChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.getCurrentLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.getCurrentLevelPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.getLevelAwards

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.getLevelAwardsByType

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.getMaxLevelPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.getPointsDiff

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.getPreviousLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.hasBattlePass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.hasProgress

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.isApplied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.isDone

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.isLevelMax

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.isLevelReached

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.BattlePassProgress.pointsAux

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.previousChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.BattlePassProgress.questPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.BattlePassProgress"
}

### gui.battle_results.reusable.CommonInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_CommonInfo__arenaTypeID", 
    "_CommonInfo__arenaVisitor", 
    "_CommonInfo__battleModifiers", 
    "_CommonInfo__bonusCapsOverrides", 
    "_CommonInfo__bots", 
    "_CommonInfo__finishAllPlayersLeft", 
    "_CommonInfo__finishReason", 
    "_CommonInfo__numDefended", 
    "_CommonInfo__winnerTeam", 
    "arenaBonusType", 
    "arenaGuiType", 
    "arenaSubTypeName", 
    "arenaType", 
    "arenaTypeID", 
    "arenaVisitor", 
    "battleModifiers", 
    "canTakeSquadXP", 
    "checkBonusCaps", 
    "finishAllPlayersLeft", 
    "finishReason", 
    "getArenaIcon", 
    "getBotInfo", 
    "getBots", 
    "isSquadSupported", 
    "numDefended", 
    "winnerTeam"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.CommonInfo.arenaBonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.arenaGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.arenaSubTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.arenaType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.arenaTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.canTakeSquadXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.CommonInfo.checkBonusCaps

- Kind: method
- Signature: (self, *bonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.CommonInfo.finishAllPlayersLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.finishReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.getArenaIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.CommonInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subdir"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.CommonInfo.getBotInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.CommonInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.CommonInfo.getBots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.CommonInfo.isSquadSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.CommonInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.CommonInfo.winnerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.CommonInfo"
}

### gui.battle_results.reusable.FairplayViolationsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_penaltiesInPercent", 
    "_penaltiesMask", 
    "_violationsMask", 
    "_warningsMask", 
    "getPenaltyDetails", 
    "getPenaltyName", 
    "getViolationName", 
    "getWarningName", 
    "hasPenalties", 
    "hasViolations", 
    "hasWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.FairplayViolationsInfo.getViolationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.FairplayViolationsInfo.getWarningName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.FairplayViolationsInfo.hasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.FairplayViolationsInfo.hasViolations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.FairplayViolationsInfo.hasWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.IItemsCache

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

### gui.battle_results.reusable.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

### gui.battle_results.reusable.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.IItemsCache", 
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

### gui.battle_results.reusable.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.IItemsCache", 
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

### gui.battle_results.reusable.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

### gui.battle_results.reusable.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.IItemsCache", 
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

### gui.battle_results.reusable.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.IItemsCache", 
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

### gui.battle_results.reusable.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.IItemsCache"
}

### gui.battle_results.reusable.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.ILobbyContext"
}

### gui.battle_results.reusable.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.ILobbyContext"
}

### gui.battle_results.reusable.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.LOG_WARNING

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

### gui.battle_results.reusable.PREMIUM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOUGHT", 
    "BUY_ENABLED", 
    "HAS_ALREADY", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.PersonalInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 61, 
  "attribute_names": [
    "_PersonalInfo__PM2Progress", 
    "_PersonalInfo__avatar", 
    "_PersonalInfo__c11nProgress", 
    "_PersonalInfo__collectRequiredData", 
    "_PersonalInfo__dogTags", 
    "_PersonalInfo__goldBankGain", 
    "_PersonalInfo__isAddXPBonusApplied", 
    "_PersonalInfo__isObserver", 
    "_PersonalInfo__isTeamKiller", 
    "_PersonalInfo__isWotPlus", 
    "_PersonalInfo__lifeTimeInfo", 
    "_PersonalInfo__premiumMask", 
    "_PersonalInfo__prestigeResults", 
    "_PersonalInfo__progressiveReward", 
    "_PersonalInfo__questTokensConvertion", 
    "_PersonalInfo__questTokensCount", 
    "_PersonalInfo__questsProgress", 
    "_PersonalInfo__rankInfo", 
    "_PersonalInfo__vehicles", 
    "_PersonalInfo__wotPlusTier", 
    "_PersonalInfo__xpProgress", 
    "_economicsRecords", 
    "avatar", 
    "getAchievements", 
    "getBaseCreditsRecords", 
    "getBaseXPRecords", 
    "getC11nProgress", 
    "getCreditsDiff", 
    "getCrystalDetailsRecords", 
    "getCrystalRecords", 
    "getDogTagsProgress", 
    "getGoldBankGain", 
    "getLifeTimeInfo", 
    "getMoneyRecords", 
    "getPM2Progress", 
    "getPremiumCreditsRecords", 
    "getPremiumXPAddRecords", 
    "getPremiumXPRecords", 
    "getPrestigeResults", 
    "getProgressiveReward", 
    "getQuestTokensConvertion", 
    "getQuestTokensCount", 
    "getQuestsProgress", 
    "getRankInfo", 
    "getTmenXPRecords", 
    "getVehicleCDsIterator", 
    "getVehicleItemsIterator", 
    "getXPDiff", 
    "getXPRecords", 
    "hasAnyPremium", 
    "isAddXPBonusApplied", 
    "isObserver", 
    "isPremium", 
    "isPremiumPlus", 
    "isPremiumVIP", 
    "isTeamKiller", 
    "isWotPlus", 
    "itemsCache", 
    "updateXPEarnings", 
    "wotPlusTier", 
    "xpProgress"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.PersonalInfo._PersonalInfo__collectRequiredData

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.getAchievements

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getBaseCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getBaseXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getC11nProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getCreditsDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getCrystalDetailsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getCrystalRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getDogTagsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getGoldBankGain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getLifeTimeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getMoneyRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getPM2Progress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getPremiumCreditsRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getPremiumXPAddRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getPremiumXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getPrestigeResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getQuestTokensConvertion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getQuestTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getQuestsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getRankInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getTmenXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getVehicleCDsIterator

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getVehicleItemsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getXPDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.getXPRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.hasAnyPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isAddXPBonusApplied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isPremiumPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isPremiumVIP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.updateXPEarnings

- Kind: method
- Signature: (self, extraXPData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PersonalInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXPData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PersonalInfo.wotPlusTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PersonalInfo.xpProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PersonalInfo"
}

### gui.battle_results.reusable.PlayerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_PlayerInfo__clanInfo", 
    "_PlayerInfo__dbID", 
    "_PlayerInfo__fakeName", 
    "_PlayerInfo__igrType", 
    "_PlayerInfo__isTeamKiller", 
    "_PlayerInfo__prebattleID", 
    "_PlayerInfo__realName", 
    "_PlayerInfo__tags", 
    "_PlayerInfo__team", 
    "addTag", 
    "clanAbbrev", 
    "clanDBID", 
    "clanInfo", 
    "dbID", 
    "fakeName", 
    "getFullName", 
    "getRegionCode", 
    "igrType", 
    "isAnonymized", 
    "lobbyContext", 
    "prebattleID", 
    "realName", 
    "squadIndex", 
    "tags", 
    "team"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

### gui.battle_results.reusable.PlayerInfo.addTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayerInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayerInfo.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.dbID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.fakeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayerInfo.getRegionCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayerInfo.igrType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.isAnonymized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayerInfo.prebattleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.realName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayerInfo.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.PlayerInfo"
}

### gui.battle_results.reusable.PlayersInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PlayersInfo__players", 
    "getFirstAllyClan", 
    "getFirstEnemyClan", 
    "getPlayerInfo", 
    "getPlayerInfoIterator", 
    "makePlayerInfo", 
    "setSquadIndex"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.PlayersInfo.getFirstAllyClan

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayersInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayersInfo.getFirstEnemyClan

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayersInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayersInfo.getPlayerInfo

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayersInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayersInfo.getPlayerInfoIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayersInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayersInfo.makePlayerInfo

- Kind: method
- Signature: (dbID=0, realName=, fakeName=, isEnemy=False, wasInBattle=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayersInfo", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "dbID", 
      "realName", 
      "fakeName", 
      "isEnemy", 
      "wasInBattle"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.PlayersInfo.setSquadIndex

- Kind: method
- Signature: (self, dbID, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.PlayersInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbID", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Kind: method
- Signature: (cls, bonusType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.addForBonusType

- Kind: method
- Signature: (cls, bonusType, key, infoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key", 
      "infoCls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.avatarInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.avatarsInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.commonInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.fairplayViolationForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.personalInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.playerInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.playersInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.setDefaults

- Kind: method
- Signature: (cls, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "defaults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.squadBonusInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.teamBasesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.ReusableInfoFactory.vehiclesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.SquadBonusInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SquadBonusInfo__joinedOnArena", 
    "_SquadBonusInfo__size", 
    "_SquadBonusInfo__vehicles", 
    "eventsCache", 
    "getSquadFlags", 
    "getVehiclesLevelsDistance", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.SquadBonusInfo.getSquadFlags

- Kind: method
- Signature: (self, vehicleID, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.SquadBonusInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "intCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.SquadBonusInfo.getVehiclesLevelsDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.SquadBonusInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/personal.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.TeamBasesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TeamBasesInfo__capturePoints", 
    "_TeamBasesInfo__droppedCapturePoints", 
    "capturePoints", 
    "droppedCapturePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.TeamBasesInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.TeamBasesInfo"
}

### gui.battle_results.reusable.TeamBasesInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.TeamBasesInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 109, 
  "attribute_names": [
    "_achievedLevel", 
    "_achievementsIDs", 
    "_artilleryFortEquipDamageDealt", 
    "_capturePoints", 
    "_critsInfo", 
    "_damageAssistedRadio", 
    "_damageAssistedStun", 
    "_damageAssistedTrack", 
    "_damageBlockedByArmor", 
    "_damageDealt", 
    "_damaged", 
    "_deathCount", 
    "_destructiblesDamageDealt", 
    "_destructiblesNumDestroyed", 
    "_directEnemyHits", 
    "_directHits", 
    "_directHitsReceived", 
    "_droppedCapturePoints", 
    "_equipmentDamageAssisted", 
    "_equipmentDamageDealt", 
    "_explosionHits", 
    "_explosionHitsReceived", 
    "_fire", 
    "_isKilledByTeamKiller", 
    "_isTeamKiller", 
    "_killerID", 
    "_kills", 
    "_mileage", 
    "_noDamageDirectHitsReceived", 
    "_numDefended", 
    "_numRecovered", 
    "_piercingEnemyHits", 
    "_piercings", 
    "_piercingsReceived", 
    "_respawns", 
    "_rickochetsReceived", 
    "_rollouts", 
    "_setSharedRecords", 
    "_shots", 
    "_sniperDamageDealt", 
    "_spotted", 
    "_stunDuration", 
    "_stunNum", 
    "_targetKills", 
    "_tdamageDealt", 
    "_tkills", 
    "_vehicle", 
    "_vehicleNumCaptured", 
    "_xp", 
    "_xpForAssist", 
    "_xpForAttack", 
    "_xpOther", 
    "_xpPenalty", 
    "achievedLevel", 
    "achievementsIDs", 
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "haveInteractionDetails", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "makeForEnemy", 
    "makeForVehicle", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

### gui.battle_results.reusable.VehicleDetailedInfo._setSharedRecords

- Kind: method
- Signature: (cls, info, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "info", 
      "records"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleDetailedInfo.achievedLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.achievementsIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.artilleryFortEquipDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.critsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.critsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedRadio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.damaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.deathCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.destructiblesDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.directEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.directHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.haveInteractionDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleDetailedInfo.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.makeForEnemy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.VehicleDetailedInfo.makeForVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.VehicleDetailedInfo.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.numCaptured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.numDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.numRecovered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.piercingEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.piercings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.rickochetsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.rollouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.targetKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.tdamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.xpForAssist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.xpForAttack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.xpOther

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleDetailedInfo.xpPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleDetailedInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_VehicleSummarizeInfo__avatar", 
    "_VehicleSummarizeInfo__vehicles", 
    "_accumulate", 
    "_collectToDict", 
    "_collectToSet", 
    "_findFirstNoZero", 
    "_findMaxInt", 
    "_getAtrributeGenerator", 
    "achievementsIDs", 
    "addAvatarInfo", 
    "addVehicleInfo", 
    "artilleryFortEquipDamageDealt", 
    "avatar", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "deathReason", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getAchievements", 
    "getVehiclesIterator", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "vehicles", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

### gui.battle_results.reusable.VehicleSummarizeInfo._accumulate

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo._collectToDict

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo._collectToSet

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo._findFirstNoZero

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo._findMaxInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "start"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo._getAtrributeGenerator

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo.achievementsIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.addAvatarInfo

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo.addVehicleInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo.artilleryFortEquipDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.critsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.critsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedRadio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.damaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.deathCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.destructiblesDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.directEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.directHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo.getVehiclesIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehicleSummarizeInfo.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.numCaptured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.numDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.numRecovered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.piercingEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.piercings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.rickochetsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.rollouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.targetKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.tdamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.xpForAssist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.xpForAttack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.xpOther

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehicleSummarizeInfo.xpPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.VehiclesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_VehiclesInfo__accountToVehicleID", 
    "_VehiclesInfo__bonusType", 
    "_VehiclesInfo__details", 
    "_VehiclesInfo__getVehicleSummarize", 
    "_VehiclesInfo__vehicleToAccountID", 
    "_VehiclesInfo__vehicles", 
    "getAIBotVehicleSummarizeInfo", 
    "getAccountDBID", 
    "getVehicleID", 
    "getVehicleInfo", 
    "getVehicleSummarizeInfo", 
    "itemsCache"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.VehiclesInfo._VehiclesInfo__getVehicleSummarize

- Kind: method
- Signature: (self, vehicleID, player, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "player", 
      "result"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehiclesInfo.getAIBotVehicleSummarizeInfo

- Kind: method
- Signature: (self, vehicleID, player, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "player", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehiclesInfo.getAccountDBID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehiclesInfo.getVehicleID

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "accountDBID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehiclesInfo.getVehicleInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.VehiclesInfo.getVehicleSummarizeInfo

- Kind: method
- Signature: (self, player, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.VehiclesInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/vehicles.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.battle_results.reusable._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_results.reusable._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable._ReusableInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_ReusableInfo__arenaUniqueID", 
    "_ReusableInfo__avatars", 
    "_ReusableInfo__battlePassProgress", 
    "_ReusableInfo__clientIndex", 
    "_ReusableInfo__common", 
    "_ReusableInfo__findSquads", 
    "_ReusableInfo__isAddXPBonusApplied", 
    "_ReusableInfo__personal", 
    "_ReusableInfo__players", 
    "_ReusableInfo__premiumPlusState", 
    "_ReusableInfo__premiumState", 
    "_ReusableInfo__squadFinder", 
    "_ReusableInfo__vehicles", 
    "arenaUniqueID", 
    "avatars", 
    "battlePassProgress", 
    "bonusType", 
    "canResourceBeFaded", 
    "canUpgradeToPremium", 
    "canUpgradeToPremiumPlus", 
    "clientIndex", 
    "common", 
    "getAllPlayersIterator", 
    "getAvatarInfo", 
    "getBiDirectionTeamsIterator", 
    "getPersonalDetailsIterator", 
    "getPersonalSquadFlags", 
    "getPersonalTeam", 
    "getPersonalTeamResult", 
    "getPersonalVehiclesInfo", 
    "getPlayerInfo", 
    "getPlayerInfoByVehicleID", 
    "hasAnyPremiumInPostBattle", 
    "isAddXPBonusApplied", 
    "isPersonalTeamWin", 
    "isPostBattlePremium", 
    "isPostBattlePremiumPlus", 
    "isPremiumBought", 
    "isPremiumPlusBought", 
    "isSquadSupported", 
    "isStunEnabled", 
    "isWotPlusInPostBattle", 
    "itemsCache", 
    "lobbyContext", 
    "personal", 
    "players", 
    "premiumPlusState", 
    "premiumState", 
    "updateXPEarnings", 
    "vehicles", 
    "wasInBattle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable._ReusableInfo._ReusableInfo__findSquads

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.arenaUniqueID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.avatars

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.battlePassProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.bonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.canResourceBeFaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.canUpgradeToPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.canUpgradeToPremiumPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.clientIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.common

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.getAllPlayersIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "sortKey"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getAvatarInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getBiDirectionTeamsIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "sortKey"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPersonalDetailsIterator

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPersonalSquadFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPersonalTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPersonalTeamResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPersonalVehiclesInfo

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPlayerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.getPlayerInfoByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.hasAnyPremiumInPostBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isAddXPBonusApplied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isPersonalTeamWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.isPostBattlePremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isPostBattlePremiumPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isPremiumBought

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isPremiumPlusBought

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isSquadSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isStunEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.isWotPlusInPostBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.personal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.players

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.premiumPlusState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.premiumState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.updateXPEarnings

- Kind: method
- Signature: (self, additionalXPValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalXPValues"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._ReusableInfo.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable._ReusableInfo"
}

### gui.battle_results.reusable._ReusableInfo.wasInBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable._ReusableInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable._createPostbattleSquadFinder

- Kind: function
- Signature: (arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaVisitor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable._fetchRecord

- Kind: function
- Signature: (results, recordName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "results", 
      "recordName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.collectPostbattleSquadFinder

- Kind: function
- Signature: (guiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.createReusableInfo

- Kind: function
- Signature: (results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "results"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.getAccountDatabaseID

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/__init__.py", 
    "first_line": 77, 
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

- gui.battle_results.reusable.AvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.AvatarInfo.getFullBadgeInfo (Runtime class dictionary)
- gui.battle_results.reusable.AvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.AvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.accRank (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.avatarDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.avatarDamaged (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.avatarKills (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.badge (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.prevAccRank (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.suffixBadge (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.AvatarInfo.totalDamaged (Runtime property descriptor)
- gui.battle_results.reusable.AvatarInfo — INHERITS → gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.AvatarsInfo — DECLARES_METHOD → gui.battle_results.reusable.AvatarsInfo.getAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.AvatarsInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__getRewardType (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__initExtendedData (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress._BattlePassProgress__isQuestCompleted (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getCurrentLevel (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getCurrentLevelPoints (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getLevelAwards (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getLevelAwardsByType (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getMaxLevelPoints (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getPointsDiff (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.getPreviousLevel (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.hasProgress (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.isDone (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.isLevelMax (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_METHOD → gui.battle_results.reusable.BattlePassProgress.isLevelReached (Runtime class dictionary)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.availablePoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.battlePassComplete (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.bonusCapPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.bpTopExternalPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.bpTopExternalPointsTotalAmount (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.bpTopPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.currentChapterID (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.hasBattlePass (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.isApplied (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.pointsAux (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.previousChapterID (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — DECLARES_PROPERTY → gui.battle_results.reusable.BattlePassProgress.questPoints (Runtime property descriptor)
- gui.battle_results.reusable.BattlePassProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.CommonInfo.canTakeSquadXP (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.CommonInfo.checkBonusCaps (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.CommonInfo.getArenaIcon (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.CommonInfo.getBotInfo (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.CommonInfo.getBots (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.CommonInfo.isSquadSupported (Runtime class dictionary)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.arenaBonusType (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.arenaGuiType (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.arenaSubTypeName (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.arenaType (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.arenaTypeID (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.arenaVisitor (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.battleModifiers (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.finishAllPlayersLeft (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.finishReason (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.CommonInfo.winnerTeam (Runtime property descriptor)
- gui.battle_results.reusable.CommonInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyDetails (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.getPenaltyName (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.getViolationName (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.getWarningName (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.hasViolations (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.FairplayViolationsInfo.hasWarnings (Runtime class dictionary)
- gui.battle_results.reusable.FairplayViolationsInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache — DECLARES_METHOD → gui.battle_results.reusable.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.reusable.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache — DECLARES_PROPERTY → gui.battle_results.reusable.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.reusable.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_METHOD → gui.battle_results.reusable.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.reusable.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.reusable.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.reusable.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.reusable.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.reusable.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.PREMIUM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo._PersonalInfo__collectRequiredData (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getBaseCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getBaseXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getC11nProgress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getCreditsDiff (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getCrystalDetailsRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getCrystalRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getDogTagsProgress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getGoldBankGain (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getLifeTimeInfo (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getMoneyRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getPM2Progress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getPremiumCreditsRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getPremiumXPAddRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getPremiumXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getPrestigeResults (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getQuestTokensConvertion (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getQuestTokensCount (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getQuestsProgress (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getRankInfo (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getTmenXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getVehicleCDsIterator (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getVehicleItemsIterator (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getXPDiff (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.getXPRecords (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_METHOD → gui.battle_results.reusable.PersonalInfo.updateXPEarnings (Runtime class dictionary)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.hasAnyPremium (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isAddXPBonusApplied (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isObserver (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isPremium (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isPremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isPremiumVIP (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.isWotPlus (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.wotPlusTier (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PersonalInfo.xpProgress (Runtime property descriptor)
- gui.battle_results.reusable.PersonalInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayerInfo.addTag (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayerInfo.getFullName (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayerInfo.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayerInfo.isAnonymized (Runtime class dictionary)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.clanAbbrev (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.clanDBID (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.clanInfo (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.dbID (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.fakeName (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.igrType (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.prebattleID (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.realName (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.tags (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.PlayerInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.PlayerInfo — INHERITS → gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.PlayersInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayersInfo.getFirstAllyClan (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayersInfo.getFirstEnemyClan (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayersInfo.getPlayerInfo (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayersInfo.getPlayerInfoIterator (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayersInfo.makePlayerInfo (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo — DECLARES_METHOD → gui.battle_results.reusable.PlayersInfo.setSquadIndex (Runtime class dictionary)
- gui.battle_results.reusable.PlayersInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.ReusableInfoFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.SquadBonusInfo — DECLARES_METHOD → gui.battle_results.reusable.SquadBonusInfo.getSquadFlags (Runtime class dictionary)
- gui.battle_results.reusable.SquadBonusInfo — DECLARES_METHOD → gui.battle_results.reusable.SquadBonusInfo.getVehiclesLevelsDistance (Runtime class dictionary)
- gui.battle_results.reusable.SquadBonusInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.TeamBasesInfo — DECLARES_PROPERTY → gui.battle_results.reusable.TeamBasesInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.TeamBasesInfo — DECLARES_PROPERTY → gui.battle_results.reusable.TeamBasesInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.TeamBasesInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleDetailedInfo._setSharedRecords (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleDetailedInfo.haveInteractionDetails (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleDetailedInfo.makeForEnemy (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleDetailedInfo.makeForVehicle (Runtime class dictionary)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.achievedLevel (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleDetailedInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.VehicleDetailedInfo — INHERITS → gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo._accumulate (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo._collectToDict (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo._collectToSet (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo._findFirstNoZero (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo._findMaxInt (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo._getAtrributeGenerator (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo.addAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo.addVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.VehicleSummarizeInfo.getVehiclesIterator (Runtime class dictionary)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.vehicles (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.VehicleSummarizeInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.VehicleSummarizeInfo — INHERITS → gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.VehiclesInfo._VehiclesInfo__getVehicleSummarize (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.VehiclesInfo.getAIBotVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.VehiclesInfo.getAccountDBID (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.VehiclesInfo.getVehicleID (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.VehiclesInfo.getVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo — DECLARES_METHOD → gui.battle_results.reusable.VehiclesInfo.getVehicleSummarizeInfo (Runtime class dictionary)
- gui.battle_results.reusable.VehiclesInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable._CAPS — DECLARES_METHOD → gui.battle_results.reusable._CAPS.check (Runtime class dictionary)
- gui.battle_results.reusable._CAPS — DECLARES_METHOD → gui.battle_results.reusable._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.reusable._CAPS — DECLARES_METHOD → gui.battle_results.reusable._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.reusable._CAPS — DECLARES_METHOD → gui.battle_results.reusable._CAPS.get (Runtime class dictionary)
- gui.battle_results.reusable._CAPS — DECLARES_METHOD → gui.battle_results.reusable._CAPS.init (Runtime class dictionary)
- gui.battle_results.reusable._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo._ReusableInfo__findSquads (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getAllPlayersIterator (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getBiDirectionTeamsIterator (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPersonalDetailsIterator (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPersonalSquadFlags (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPersonalTeam (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPersonalTeamResult (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPersonalVehiclesInfo (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPlayerInfo (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.getPlayerInfoByVehicleID (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.isPersonalTeamWin (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.updateXPEarnings (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_METHOD → gui.battle_results.reusable._ReusableInfo.wasInBattle (Runtime class dictionary)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.arenaUniqueID (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.avatars (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.battlePassProgress (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.bonusType (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.canResourceBeFaded (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.canUpgradeToPremium (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.canUpgradeToPremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.clientIndex (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.common (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.hasAnyPremiumInPostBattle (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isAddXPBonusApplied (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isPostBattlePremium (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isPostBattlePremiumPlus (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isPremiumBought (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isPremiumPlusBought (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isSquadSupported (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isStunEnabled (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.isWotPlusInPostBattle (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.personal (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.players (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.premiumPlusState (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.premiumState (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — DECLARES_PROPERTY → gui.battle_results.reusable._ReusableInfo.vehicles (Runtime property descriptor)
- gui.battle_results.reusable._ReusableInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable._TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable — IMPORTS → gui.battle_control.arena_info.squad_finder (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.avatars (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.common (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.economics_records (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.extension_utils (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.personal (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.players (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.records (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → gui.battle_results.reusable.vehicles (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → typing (Runtime module namespace reference)
- gui.battle_results.reusable — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:25Z | runtime_introspection | Read-only REPL inventory: 379 symbols and 384 relationships.
