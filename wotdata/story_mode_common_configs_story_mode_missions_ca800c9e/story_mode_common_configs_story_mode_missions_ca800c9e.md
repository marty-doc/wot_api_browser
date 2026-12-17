# story_mode_common.configs.story_mode_missions runtime API

- Module: story_mode_common.configs.story_mode_missions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:28Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### story_mode_common.configs.story_mode_missions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "AutoCompleteTaskModel", 
    "BattlesCountLockModel", 
    "ConditionModel", 
    "EVENT_MISSION_MIN_ID", 
    "GameParamsSchema", 
    "GameParamsScopeFlags", 
    "LockByMissionModel", 
    "MissionDisabledTimerModel", 
    "MissionId", 
    "MissionLockCondition", 
    "MissionLockerModel", 
    "MissionModel", 
    "MissionTaskModel", 
    "MissionType", 
    "MissionsDifficulty", 
    "MissionsModel", 
    "OnboardingModel", 
    "STORY_MODE_BONUS_TYPES", 
    "SoundSchema", 
    "SoundsModel", 
    "TaskConditionSchema", 
    "TaskConditionType", 
    "TaskId", 
    "ValidateAutoCompleteTasks", 
    "ValidateLockingMission", 
    "ValidateMissionIds", 
    "VehicleModel", 
    "_RewardField", 
    "_autoCompleteTaskSchema", 
    "_getRewardReaders", 
    "_logger", 
    "_missionDisabledTimerSchema", 
    "_missionTaskSchema", 
    "_soundsSchema", 
    "_validateMissionDisabledTimer", 
    "_validateMissionLockers", 
    "_validateShowRewardHasReward", 
    "absolute_import", 
    "battlesCountLockSchema", 
    "datetime", 
    "exceptions", 
    "fields", 
    "isMissionCompleted", 
    "lockByMissionSchema", 
    "logging", 
    "missionLockerSchema", 
    "missionSchema", 
    "missionSoundSchema", 
    "missionsSchema", 
    "models", 
    "onboardingSchema", 
    "schemas", 
    "typing", 
    "validate", 
    "validateBonusType", 
    "vehicleSchema", 
    "vehicles"
  ]
}

### story_mode_common.configs.story_mode_missions.AutoCompleteTaskModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "giveReward", 
    "missionId", 
    "taskId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.BattlesCountLockModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "battlesCount", 
    "getLockReason"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.BattlesCountLockModel.getLockReason

- Kind: method
- Signature: (self, battlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.BattlesCountLockModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.ConditionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "name", 
    "type", 
    "value"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.EVENT_MISSION_MIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode_common.configs.story_mode_missions.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### story_mode_common.configs.story_mode_missions.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.GameParamsSchema", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/schema.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode_common.configs.story_mode_missions.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.GameParamsSchema"
}

### story_mode_common.configs.story_mode_missions.GameParamsScopeFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASE", 
    "CELL_ARENA", 
    "CLIENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.configs.story_mode_missions.LockByMissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getLockReason", 
    "missionId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.LockByMissionModel.getLockReason

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.LockByMissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionDisabledTimerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "endAt", 
    "showAt"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionLockCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "BY_MISSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionLockerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "active", 
    "battlesCount", 
    "byMission", 
    "getLockReason"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionLockerModel.getLockReason

- Kind: method
- Signature: (self, progress, battlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionLockerModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progress", 
      "battlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "bonusType", 
    "difficulty", 
    "disabledTimer", 
    "displayName", 
    "enabled", 
    "geometry", 
    "getBattlesToUnlock", 
    "getLockReason", 
    "getMissionReward", 
    "getSwitchVehicles", 
    "getTask", 
    "getTaskConditionValues", 
    "getTasksReward", 
    "getUnlockedTasks", 
    "hasOutroVideo", 
    "isEvent", 
    "missionId", 
    "missionLocker", 
    "missionType", 
    "newbieBattlesMax", 
    "newbieBattlesMin", 
    "reward", 
    "showRewardInBattleResults", 
    "sounds", 
    "spawnGroup", 
    "switchVehicles", 
    "tasks", 
    "unlockMission", 
    "vehicle"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionModel.getBattlesToUnlock

- Kind: method
- Signature: (self, battlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getLockReason

- Kind: method
- Signature: (self, progress, battlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progress", 
      "battlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getMissionReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forBattleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getSwitchVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withDefaultVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getTask

- Kind: method
- Signature: (self, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "taskId"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getTaskConditionValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getTasksReward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tasksIds", 
      "isBattlePassActive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.getUnlockedTasks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionModel.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionModel"
}

### story_mode_common.configs.story_mode_missions.MissionTaskModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "autoCompleteTasks", 
    "conditions", 
    "getCondition", 
    "id", 
    "isLocked", 
    "reward", 
    "unlockDate"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionTaskModel.getCondition

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionTaskModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionTaskModel.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionTaskModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionsDifficulty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_eventMissions", 
    "_lastMissionId", 
    "_missionsById", 
    "_regularMissions", 
    "filter", 
    "getMission", 
    "isEvent", 
    "isEventEnabled", 
    "isOnboarding", 
    "missions", 
    "onboarding", 
    "onboardingLastMissionId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.MissionsModel.filter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enabled", 
      "missionType"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionsModel.getMission

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionsModel.isEvent

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionsModel.isEventEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

### story_mode_common.configs.story_mode_missions.MissionsModel.isOnboarding

- Kind: method
- Signature: (self, missionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "missionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.MissionsModel.onboardingLastMissionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode_common.configs.story_mode_missions.MissionsModel"
}

### story_mode_common.configs.story_mode_missions.OnboardingModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "reward"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.SoundSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### story_mode_common.configs.story_mode_missions.SoundsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ambience", 
    "battleMusic", 
    "music"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.TaskConditionSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_deserialize", 
    "serialize"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### story_mode_common.configs.story_mode_missions.TaskConditionSchema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionSchema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode_common.configs.story_mode_missions.TaskConditionSchema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionSchema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode_common.configs.story_mode_missions.TaskConditionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FLOAT", 
    "INT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getSchemaFieldType", 
    "getVseSlotType"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_common.configs.story_mode_missions.TaskConditionType.getSchemaFieldType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/task_conditions.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.TaskConditionType.getVseSlotType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.TaskConditionType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/task_conditions.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.TaskId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ONE", 
    "THREE", 
    "TWO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate.IterableValidator"
  ]
}

### story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks.createStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.ValidateLockingMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "createStorage"
  ], 
  "bases": [
    "dict2model.validate.IterableValidator"
  ]
}

### story_mode_common.configs.story_mode_missions.ValidateLockingMission.createStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.ValidateLockingMission", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.ValidateMissionIds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "dict2model.validate.IterableOfSequential"
  ]
}

### story_mode_common.configs.story_mode_missions.VehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "equipments", 
    "getEquipmentsSetup", 
    "name", 
    "styleId"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### story_mode_common.configs.story_mode_missions.VehicleModel.getEquipmentsSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions._RewardField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_deserialize"
  ], 
  "bases": [
    "dict2model.fields.Field"
  ]
}

### story_mode_common.configs.story_mode_missions._RewardField._deserialize

- Kind: method
- Signature: (self, incoming, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.configs.story_mode_missions._RewardField", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "incoming"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### story_mode_common.configs.story_mode_missions._getRewardReaders

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### story_mode_common.configs.story_mode_missions._logger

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

### story_mode_common.configs.story_mode_missions._validateMissionDisabledTimer

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions._validateMissionLockers

- Kind: function
- Signature: (lockerModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lockerModel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions._validateShowRewardHasReward

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.isMissionCompleted

- Kind: function
- Signature: (progress, missionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "progress", 
      "missionModel"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.configs.story_mode_missions.missionSoundSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "story_mode_common.configs.sounds_schema.SoundSchema"
}

### story_mode_common.configs.story_mode_missions.validateBonusType

- Kind: function
- Signature: (bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/common/story_mode_common/configs/story_mode_missions.py", 
    "first_line": 426, 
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

- story_mode_common.configs.story_mode_missions.AutoCompleteTaskModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.BattlesCountLockModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.BattlesCountLockModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.BattlesCountLockModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ConditionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.GameParamsSchema — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.GameParamsSchema.getModel (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.GameParamsSchema — DECLARES_PROPERTY → story_mode_common.configs.story_mode_missions.GameParamsSchema.gpKey (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.GameParamsScopeFlags — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.LockByMissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.LockByMissionModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.LockByMissionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionDisabledTimerModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockCondition — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockCondition — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionLockerModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionLockerModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionLockerModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getBattlesToUnlock (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getLockReason (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getMissionReward (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getSwitchVehicles (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getTask (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getTaskConditionValues (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getTasksReward (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionModel.getUnlockedTasks (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionModel — DECLARES_PROPERTY → story_mode_common.configs.story_mode_missions.MissionModel.isEvent (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.MissionModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionTaskModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionTaskModel.getCondition (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionTaskModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionTaskModel.isLocked (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionTaskModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsDifficulty — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsDifficulty — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.MissionsModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionsModel.filter (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionsModel.getMission (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionsModel.isEvent (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.MissionsModel.isOnboarding (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.MissionsModel — DECLARES_PROPERTY → story_mode_common.configs.story_mode_missions.MissionsModel.isEventEnabled (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.MissionsModel — DECLARES_PROPERTY → story_mode_common.configs.story_mode_missions.MissionsModel.onboardingLastMissionId (Runtime property descriptor)
- story_mode_common.configs.story_mode_missions.MissionsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.OnboardingModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.SoundSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.SoundsModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskConditionSchema — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.TaskConditionSchema._deserialize (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionSchema — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.TaskConditionSchema.serialize (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskConditionType — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.TaskConditionType.getSchemaFieldType (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionType — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.TaskConditionType.getVseSlotType (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.TaskConditionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskConditionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.TaskId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks.createStorage (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.ValidateAutoCompleteTasks — INHERITS → dict2model.validate.IterableValidator (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ValidateLockingMission — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.ValidateLockingMission.createStorage (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.ValidateLockingMission — INHERITS → dict2model.validate.IterableValidator (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.ValidateMissionIds — INHERITS → dict2model.validate.IterableOfSequential (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions.VehicleModel — DECLARES_METHOD → story_mode_common.configs.story_mode_missions.VehicleModel.getEquipmentsSetup (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions.VehicleModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions._RewardField — DECLARES_METHOD → story_mode_common.configs.story_mode_missions._RewardField._deserialize (Runtime class dictionary)
- story_mode_common.configs.story_mode_missions._RewardField — INHERITS → dict2model.fields.Field (Runtime class __bases__)
- story_mode_common.configs.story_mode_missions — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- story_mode_common.configs.story_mode_missions — EXPOSES_RUNTIME_INSTANCE → story_mode_common.configs.sounds_schema.SoundSchema (Instance found in module global namespace)
- story_mode_common.configs.story_mode_missions — IMPORTS → datetime (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → dict2model.fields (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → dict2model.models (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → dict2model.validate (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → items.vehicles (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → logging (Runtime module namespace reference)
- story_mode_common.configs.story_mode_missions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:28Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 71 relationships.
