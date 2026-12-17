# last_stand.gui.sounds.sound_constants runtime API

- Module: last_stand.gui.sounds.sound_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:57Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### last_stand.gui.sounds.sound_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ABOUT_GAME_MODE_ENTER", 
    "ABOUT_GAME_MODE_EXIT", 
    "ARENA_BONUS_TYPE", 
    "BATTLE_FINISH", 
    "BATTLE_START", 
    "BOTS_ENGINE", 
    "BOTS_EXPLOSION", 
    "BOTS_SPAWN", 
    "BUNDLE_VIEW_ENTER", 
    "BUNDLE_VIEW_EXIT", 
    "BattleEquipmentPanelSounds", 
    "BattleMusic", 
    "CONST_CONTAINER", 
    "CONSUMABLES_VIEW_ENTER", 
    "CONSUMABLES_VIEW_EXIT", 
    "CONVOY_PROGRESS_RTPC", 
    "CommonSoundSpaceSettings", 
    "DIFFICULTY_SCREEN", 
    "DeathZoneSounds", 
    "Difficulty", 
    "DifficultyFormatter", 
    "DifficultyLevel", 
    "DifficultyState", 
    "DifficultyWindowState", 
    "HANGAR_SOUND_SETTINGS", 
    "HangarSoundStates", 
    "LS_ENTER_EVENT", 
    "LS_EXIT_EVENT", 
    "LS_PREVIEW_ENTER", 
    "LS_PREVIEW_EXIT", 
    "LS_SOUND_REMAPPING", 
    "LastStandVO", 
    "LootSounds", 
    "META_INTRO_ENTER", 
    "META_INTRO_EXIT", 
    "META_STORY_POINT_CLOSE_SOUND", 
    "META_STORY_POINT_OPEN_SOUND", 
    "META_VOICEOVER_BUTTON_CLICK_MUTE", 
    "META_VOICEOVER_BUTTON_CLICK_UNMUTE", 
    "META_VOICEOVER_MUTE", 
    "META_VOICEOVER_UNMUTE", 
    "ObeliskBattleSound", 
    "PBS_ENTER", 
    "PBS_EXIT", 
    "PRE_QUEUE_ENTER", 
    "PRE_QUEUE_EXIT", 
    "PersonalDeathZoneAbilityBossState", 
    "PersonalDeathZoneSounds", 
    "PostMortemSounds", 
    "REWARD_PATH_ENTER", 
    "REWARD_PATH_EXIT", 
    "REWARD_WINDOW_ENTER", 
    "REWARD_WINDOW_EXIT", 
    "RewardState", 
    "SoundLanguage", 
    "States", 
    "StatesGroup", 
    "VEHICLE_OBJ_NAME_PATTERN", 
    "Voiceover", 
    "absolute_import"
  ]
}

### last_stand.gui.sounds.sound_constants.ABOUT_GAME_MODE_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.ABOUT_GAME_MODE_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.sounds.sound_constants.BATTLE_FINISH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.BATTLE_START

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.BUNDLE_VIEW_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.BUNDLE_VIEW_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.BattleEquipmentPanelSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVATE", 
    "NOT_READY", 
    "READY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.BattleMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BOTS_DESTROYED", 
    "WAVE_STARTED", 
    "WIN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.CONSUMABLES_VIEW_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.CONSUMABLES_VIEW_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.CONVOY_PROGRESS_RTPC

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommonSoundSpaceSettings(name, entranceStates, exitStates, persistentSounds, stoppableSounds, priorities, autoStart, enterEvent, exitEvent, parentSpace)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "autoStart", 
    "enterEvent", 
    "entranceStates", 
    "exitEvent", 
    "exitStates", 
    "name", 
    "parentSpace", 
    "persistentSounds", 
    "priorities", 
    "stoppableSounds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings", 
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

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommonSoundSpaceSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings", 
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

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommonSoundSpaceSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings", 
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

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.autoStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.enterEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.entranceStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitStates

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.parentSpace

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.persistentSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.priorities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.stoppableSounds

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.DeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DAMAGE", 
    "ENTER", 
    "LEAVE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.Difficulty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEFAULT", 
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_DIFFICULTY_BY_ARENA_BONUS_TYPE", 
    "getDifficultyByArenaBonusType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.Difficulty.getDifficultyByArenaBonusType

- Kind: method
- Signature: (cls, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.Difficulty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/sound_constants.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.DifficultyFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.sound_constants.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.sounds.sound_constants.DifficultyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GROUP", 
    "VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.DifficultyWindowState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CLOSE", 
    "GROUP", 
    "OPEN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.HANGAR_SOUND_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### last_stand.gui.sounds.sound_constants.HangarSoundStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_VEHICLES_OFF", 
    "ALL_VEHICLES_ON", 
    "PLACE", 
    "PLACE_GARAGE", 
    "SPACE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.sounds.sound_constants.LS_ENTER_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.LS_EXIT_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.LS_PREVIEW_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.LS_PREVIEW_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.LS_SOUND_REMAPPING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.LastStandVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ALLY_1_TANKS_LEFT", 
    "ALLY_2_TANKS_LEFT", 
    "ALLY_3_TANKS_LEFT", 
    "ALLY_4_TANKS_LEFT", 
    "BATTLE_STARTED", 
    "LOSE", 
    "ONE_MINUTE_LEFT", 
    "PLAYER_DEAD", 
    "WAVE_2_STARTED", 
    "WAVE_3_STARTED", 
    "WAVE_4_STARTED", 
    "WAVE_5_STARTED", 
    "WAVE_FINISHED", 
    "WIN", 
    "getAllyTanksLeftVO", 
    "getWaveStartedVO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.LastStandVO.getAllyTanksLeftVO

- Kind: method
- Signature: (cls, alliesAliveCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.LastStandVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliesAliveCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/sound_constants.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.LastStandVO.getWaveStartedVO

- Kind: method
- Signature: (cls, phase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.LastStandVO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "phase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/sound_constants.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.sounds.sound_constants.LootSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Ally", 
    "Player"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.META_INTRO_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_INTRO_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_STORY_POINT_CLOSE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_STORY_POINT_OPEN_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_BUTTON_CLICK_MUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_BUTTON_CLICK_UNMUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_MUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.META_VOICEOVER_UNMUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.ObeliskBattleSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "HIT_2D", 
    "HIT_3D"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.PBS_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.PBS_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.PRE_QUEUE_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.PRE_QUEUE_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.PersonalDeathZoneAbilityBossState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ENTER", 
    "EXIT", 
    "GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.PersonalDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACTIVATION", 
    "DEACTIVATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.PostMortemSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "OFF", 
    "ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.REWARD_PATH_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.REWARD_PATH_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.REWARD_WINDOW_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.REWARD_WINDOW_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GENERAL_OFF", 
    "GENERAL_ON", 
    "GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.SoundLanguage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LANGUAGE_RU", 
    "LANGUAGE_UA", 
    "RU_VOICEOVER_REALM_CODES", 
    "VOICEOVER_CN", 
    "VOICEOVER_EN", 
    "VOICEOVER_LOCALIZATION_SWITCH", 
    "VOICEOVER_RU", 
    "VOICEOVER_UA"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.States

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HANGAR_FILTERED_OFF", 
    "HANGAR_FILTERED_ON", 
    "HANGAR_PLACE_GARAGE", 
    "HANGAR_PLACE_TASKS_BATTLE_MATTERS", 
    "HANGAR_PLACE_TASKS_DAILY", 
    "HANGAR_PLACE_TASKS_EVENTS", 
    "HANGAR_PLACE_TASKS_MISSIONS", 
    "OVERLAY_HANGAR_GENERAL_OFF", 
    "OVERLAY_HANGAR_GENERAL_ON", 
    "VIDEO_OVERLAY_OFF", 
    "VIDEO_OVERLAY_ON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.StatesGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HANGAR_FILTERED", 
    "HANGAR_PLACE", 
    "HANGAR_PLACE_BATTLE_PASS", 
    "HANGAR_PLACE_TASKS", 
    "OVERLAY_HANGAR_GENERAL", 
    "VIDEO_OVERLAY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.sounds.sound_constants.VEHICLE_OBJ_NAME_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.sounds.sound_constants.Voiceover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_difficultyCtrl", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.sounds.sound_constants.Voiceover.play

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.sounds.sound_constants.Voiceover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/voiceovers.py", 
    "first_line": 20, 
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

- last_stand.gui.sounds.sound_constants.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.BattleEquipmentPanelSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.BattleMusic — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._asdict (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._make (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings._replace (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.autoStart (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.enterEvent (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.entranceStates (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitEvent (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.exitStates (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.name (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.parentSpace (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.persistentSounds (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.priorities (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — DECLARES_PROPERTY → last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings.stoppableSounds (Runtime property descriptor)
- last_stand.gui.sounds.sound_constants.CommonSoundSpaceSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DeathZoneSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.DifficultyWindowState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.Difficulty — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.Difficulty.getDifficultyByArenaBonusType (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.Difficulty — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.HangarSoundStates — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.LastStandVO — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.LastStandVO.getAllyTanksLeftVO (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.LastStandVO — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.LastStandVO.getWaveStartedVO (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.LastStandVO — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.LootSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.ObeliskBattleSound — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.PersonalDeathZoneAbilityBossState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.PersonalDeathZoneSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.PostMortemSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.RewardState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.SoundLanguage — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.StatesGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.States — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants.Voiceover — DECLARES_METHOD → last_stand.gui.sounds.sound_constants.Voiceover.play (Runtime class dictionary)
- last_stand.gui.sounds.sound_constants.Voiceover — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.sounds.sound_constants — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:57Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 48 relationships.
