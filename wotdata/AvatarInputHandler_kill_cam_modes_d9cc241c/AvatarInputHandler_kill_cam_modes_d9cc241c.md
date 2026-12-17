# AvatarInputHandler.kill_cam_modes runtime API

- Module: AvatarInputHandler.kill_cam_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:13Z
- Symbols: 432
- Resources: 0

## Runtime symbols

### AvatarInputHandler.kill_cam_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ANIMATION_DURATION_BEFORE_SHOT", 
    "ARENA_PERIOD", 
    "ATTACK_REASON", 
    "ATTACK_REASONS", 
    "AccountSettings", 
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "CM", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "DeathCamEvent", 
    "GUI", 
    "IBattleFieldController", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "Keys", 
    "KillCamMode", 
    "KillCamera", 
    "KillModeBase", 
    "LOOK_AT_KILLER_DURATION", 
    "LookAtKillerMode", 
    "Math", 
    "POSTMORTEM_MODIFIERS", 
    "PostmortemDelay", 
    "SimulatedScene", 
    "SimulationAvailability", 
    "StartCamDirection", 
    "VIEW_ALIAS", 
    "WHEELED_DEATH_DELAY_COUNT", 
    "_BLACK_BG_IMG", 
    "_BLOCKED_ACTIONS", 
    "_BLOCKED_KEYS", 
    "_KILL_CAM_WAIT_TIME", 
    "_LEAVE_KILLER_VISION_FADE_TIME", 
    "_LOOK_AT_KILLER_DURATION_LEGACY", 
    "_LOOK_AT_KILLER_SUBSTITUTE_WAIT_TIME", 
    "_NO_SKIP_DEATH_CAM_DURATION", 
    "_PARTICLES_DURATION_AFTER_SHOT", 
    "_PAUSE_BUTTON_COOLDOWN", 
    "_PREPARE_KILLER_VISION_FADE_TIME", 
    "_RADIUS", 
    "_RADIUS_ALPHA", 
    "_SHOW_DEAD_TANK_FADE_TIME", 
    "_SHOW_KILLER_VISION_FADE_TIME", 
    "_SKIP_KILL_CAM_BEFORE_AUTORESPAWN_TIME", 
    "_START_VISION_DELAY", 
    "_TIME_BEFORE_FOLLOW_TANK", 
    "_WHEELED_VEHICLE_POSTMORTEM_DELAY", 
    "_logger", 
    "_readCameraTransitionSettings", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "math_utils", 
    "noexcept", 
    "typing", 
    "uniprof", 
    "weakref"
  ]
}

### AvatarInputHandler.kill_cam_modes.ANIMATION_DURATION_BEFORE_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### AvatarInputHandler.kill_cam_modes.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attackReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "key", 
      "command", 
      "commandSectionItems"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 4023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ds", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "name", 
      "value", 
      "setting", 
      "force", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "expectedCommand", 
      "expectedKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "newCommand", 
      "commandKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3864, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oldCommand", 
      "newCommand"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "content"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "value", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehIntCD", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.AccountSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "defaultDict", 
      "savedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/AccountSettings.py", 
    "first_line": 3876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "REASONS_AFFECT_CAMERA_DIRECTLY", 
    "_ArcadeCamera__adjustMinDistForShotPointCalc", 
    "_ArcadeCamera__applyNoiseImpulse", 
    "_ArcadeCamera__calcAimMatrix", 
    "_ArcadeCamera__calcAimOffset", 
    "_ArcadeCamera__calcCurOscillatorAcceleration", 
    "_ArcadeCamera__calcFocalPoint", 
    "_ArcadeCamera__calcRelativeDist", 
    "_ArcadeCamera__calculateInputInertiaMinMax", 
    "_ArcadeCamera__changeZoomState", 
    "_ArcadeCamera__checkNewDistance", 
    "_ArcadeCamera__compareCurrStateSettingsKey", 
    "_ArcadeCamera__getAbsoluteDistRange", 
    "_ArcadeCamera__getVehicleMProv", 
    "_ArcadeCamera__hideCommanderCamHint", 
    "_ArcadeCamera__isSettingsEnabled", 
    "_ArcadeCamera__keepCameraOrientation", 
    "_ArcadeCamera__onRecreateDevice", 
    "_ArcadeCamera__setCamera", 
    "_ArcadeCamera__setCameraAimPoint", 
    "_ArcadeCamera__setCameraPosition", 
    "_ArcadeCamera__setVehicleMProv", 
    "_ArcadeCamera__settingsCache", 
    "_ArcadeCamera__setupCameraProviders", 
    "_ArcadeCamera__setupCameraTransition", 
    "_ArcadeCamera__startInputInertiaTransition", 
    "_ArcadeCamera__update", 
    "_ArcadeCamera__updateAdvancedCollision", 
    "_ArcadeCamera__updateAngles", 
    "_ArcadeCamera__updateCollideAnimator", 
    "_ArcadeCamera__updateLodBiasForTanks", 
    "_ArcadeCamera__updateOscillators", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_FOCAL_POINT_CHANGE_SPEED", 
    "_FOCAL_POINT_MIN_DIFF", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_aimOffset", 
    "_cameraUpdate", 
    "_createCamera", 
    "_getConfigsKey", 
    "_getFovRatio", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_setDynamicCollisions", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "angles", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "cloneState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "focusOnPos", 
    "getCameraDistance", 
    "getPivotSettings", 
    "getReasonsAffectCameraDirectly", 
    "getTargetMProv", 
    "handleKeyEvent", 
    "inputInertiaTeleport", 
    "isCamInTransition", 
    "isCameraDynamic", 
    "isInArcadeZoomState", 
    "reinitMatrix", 
    "reload", 
    "restartCameraTransition", 
    "setCameraDistance", 
    "setPivotSettings", 
    "setToVehicleDirection", 
    "setUserConfigValue", 
    "setYawPitch", 
    "shiftCamPos", 
    "update", 
    "vehicleMProv", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "noiseMagnitude"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oscillationsZoomMultiplier"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotPoint", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eScrollDirection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDistance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingsKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distanceFromFocus"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "relativeToVehiclePosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "relativeToVehiclePosition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMProv"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleMProv"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prevPos", 
      "duration", 
      "easing"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.5", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "rotateMode", 
      "zoomMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 989, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dx", 
      "dy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDist"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulseValue", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "onChangeControlMode", 
      "postmortemMode", 
      "smartPointCalculator"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "preferredPos", 
      "closesDist", 
      "postmortemParams", 
      "turretYaw", 
      "gunPitch", 
      "camTransitionParams", 
      "initialVehicleMatrix", 
      "arcadeState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferredPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "heightAboveBase", 
      "focusRadius"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yaw", 
      "pitch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "rotateMode", 
      "zoomMode", 
      "updatedByKeyboard"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera"
}

### AvatarInputHandler.kill_cam_modes.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.ArcadeCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/ArcadeCamera.py", 
    "first_line": 1510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.CTRL_MODE_NAME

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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer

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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer", 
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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer", 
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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer", 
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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer", 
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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer", 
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

### AvatarInputHandler.kill_cam_modes.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.CallbackDelayer", 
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

### AvatarInputHandler.kill_cam_modes.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.kill_cam_modes.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### AvatarInputHandler.kill_cam_modes.IBattleFieldController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAliveVehicles", 
    "setVehicleData", 
    "setVehicleHealth", 
    "setVehicleVisible", 
    "stopVehicleVisual"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.getAliveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleVisible

- Kind: method
- Signature: (self, vehicleID, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleFieldController.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleFieldController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider"
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "cameraPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "positive", 
      "bit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canShoot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_KillCamMode__displayKillCamAnimationEffects", 
    "_KillCamMode__enableEdgeDrawing", 
    "_KillCamMode__fadeAndLeaveKillCam", 
    "_KillCamMode__fadeAndPrepareKillCamData", 
    "_KillCamMode__fadeScreen", 
    "_KillCamMode__forceExitKillCamScene", 
    "_KillCamMode__initializeSimulationData", 
    "_KillCamMode__isDistanceFarEnough", 
    "_KillCamMode__isRicochet", 
    "_KillCamMode__notifyKillCamCtrl", 
    "_KillCamMode__onAllVehiclesLoaded", 
    "_KillCamMode__onArenaPeriodChanged", 
    "_KillCamMode__onRespawnInfoUpdate", 
    "_KillCamMode__onSwitchToPostmortem", 
    "_KillCamMode__onVehicleAnimationFinished", 
    "_KillCamMode__onVehicleRespawn", 
    "_KillCamMode__pauseResumeChanged", 
    "_KillCamMode__prepareAnimationsAndCam", 
    "_KillCamMode__setBlackScreen", 
    "_KillCamMode__simulatedSceneEnded", 
    "_KillCamMode__skipKillCam", 
    "_KillCamMode__startBlackScreen", 
    "_KillCamMode__startKillCamSimulation", 
    "_KillCamMode__startScreenFade", 
    "_KillCamMode__stopParticlesAfterShot", 
    "_canSkipKillCamera", 
    "_checkSimulationAvailability", 
    "_handleModeExecution", 
    "_leaveMode", 
    "_switchToCtrlMode", 
    "_validateRawSimulationData", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "handleReplayKeyEvent", 
    "isSelfVehicle", 
    "togglePauseKillCam"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__displayKillCamAnimationEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__enableEdgeDrawing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndLeaveKillCam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isInterrupted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndPrepareKillCamData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeScreen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bFade", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "1.0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__forceExitKillCamScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__initializeSimulationData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isDistanceFarEnough

- Kind: method
- Signature: (self, simulationData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simulationData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isRicochet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode"
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__notifyKillCamCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onAllVehiclesLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onArenaPeriodChanged

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onRespawnInfoUpdate

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onSwitchToPostmortem

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleAnimationFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1050, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__pauseResumeChanged

- Kind: method
- Signature: (self, pause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pause"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__prepareAnimationsAndCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__setBlackScreen

- Kind: method
- Signature: (self, isFadeToBlack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFadeToBlack"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__simulatedSceneEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__skipKillCam

- Kind: method
- Signature: (self, simulationAvailability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simulationAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startBlackScreen

- Kind: method
- Signature: (self, isFadeToBlack, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFadeToBlack", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startKillCamSimulation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startScreenFade

- Kind: method
- Signature: (self, isFadeToBlack, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFadeToBlack", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__stopParticlesAfterShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._canSkipKillCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._checkSimulationAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._handleModeExecution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._leaveMode

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetMode"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode._validateRawSimulationData

- Kind: method
- Signature: (self, rawSimulationData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawSimulationData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smoothFade"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.enable

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.handleReplayKeyEvent

- Kind: method
- Signature: (self, isDown, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isDown", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamMode.togglePauseKillCam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "_KillCamera__adjustCameraDistance", 
    "_KillCamera__collisionLoop", 
    "_KillCamera__enableTreeHiding", 
    "_KillCamera__getCameraLength", 
    "_KillCamera__getPointAboveWater", 
    "_KillCamera__getPointBeforeCollision", 
    "_KillCamera__guiSessionProvider", 
    "_KillCamera__moveCameraTo", 
    "_KillCamera__onKillerVisionFinished", 
    "_KillCamera__pauseMove", 
    "_KillCamera__prepareMatrixWithTrajectoryPoints", 
    "_KillCamera__resumeMove", 
    "_KillCamera__setCameraSettings", 
    "_KillCamera__setCurrentState", 
    "_KillCamera__setCursorCollision", 
    "_KillCamera__setKillCamDistance", 
    "_KillCamera__setupCameraYawPitchBeforeSpin", 
    "_KillCamera__shouldHideBushes", 
    "_KillCamera__startPhaseOneSpotted", 
    "_KillCamera__startPhaseOneUnspotted", 
    "_KillCamera__startPhaseThreeSpotted", 
    "_KillCamera__startPhaseThreeUnspotted", 
    "_KillCamera__startPhaseTwoSpotted", 
    "_KillCamera__startPhaseTwoUnspotted", 
    "_KillCamera__startTransitionPhase", 
    "_KillCamera__transitionToSpottedFinish", 
    "_KillCamera__transitionToSpottedPhaseThree", 
    "_KillCamera__transitionToSpottedPhaseTwo", 
    "_KillCamera__transitionToUnspottedFinish", 
    "_KillCamera__transitionToUnspottedPhaseThree", 
    "_KillCamera__transitionToUnspottedPhaseTwo", 
    "_KillCamera__updateCameraSettingsOnPause", 
    "_createCamera", 
    "_getConfigsKey", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "calculatePhaseDurations", 
    "calculateProperTravelTime", 
    "currentState", 
    "delayMgr", 
    "disable", 
    "enable", 
    "hasNonPiercedDamage", 
    "hasProjectilePierced", 
    "isCameraRotationInverted", 
    "isNonPenetratingExplosion", 
    "isSPG", 
    "playerHuskID", 
    "projectileTriNorm", 
    "resetCamera", 
    "setCameraToLookTowards", 
    "setCollisionsOnlyAtPos", 
    "setTestData", 
    "startKillerVision", 
    "startPlayerVision", 
    "stopActiveVision", 
    "trajectoryPoints", 
    "update", 
    "userInterruption"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
  ]
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__adjustCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__collisionLoop

- Kind: method
- Signature: (self, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaceID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__enableTreeHiding

- Kind: method
- Signature: (self, isHidden)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isHidden"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getCameraLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getPointAboveWater

- Kind: method
- Signature: (self, position, cameraLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "cameraLength"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getPointBeforeCollision

- Kind: method
- Signature: (self, position, cameraLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "cameraLength"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__moveCameraTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "sourceVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__onKillerVisionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__pauseMove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__resumeMove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCameraSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetMP", 
      "pivotSettings", 
      "cameraDistance", 
      "yawPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCurrentState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCursorCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setKillCamDistance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "distance", 
      "spgOffset", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 995, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin

- Kind: method
- Signature: (self, spinVector, isInverted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "spinVector", 
      "isInverted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__shouldHideBushes

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseOneSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseOneUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseThreeSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseThreeUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseTwoSpotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseTwoUnspotted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startTransitionPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedPhaseThree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedPhaseTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedPhaseThree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedPhaseTwo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__updateCameraSettingsOnPause

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newDist"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.calculatePhaseDurations

- Kind: method
- Signature: (self, isSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.calculateProperTravelTime

- Kind: method
- Signature: (points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "points"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.currentState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.delayMgr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "vehicleMProv", 
      "preferredPos", 
      "closesDist", 
      "turretYaw", 
      "gunPitch", 
      "camTransitionParams", 
      "initialPivotSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.hasNonPiercedDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.hasProjectilePierced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.isCameraRotationInverted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forInitialSpin"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.isNonPenetratingExplosion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.isSPG

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.playerHuskID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.projectileTriNorm

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.resetCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.setCameraToLookTowards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "sourceVehicleID", 
      "targetVehicleID", 
      "mode", 
      "firstPoint", 
      "lastPoint", 
      "isInstant", 
      "isInverted", 
      "originatesFromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "True", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.setCollisionsOnlyAtPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "cameraCollisionScaleMult"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "4.0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.setTestData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "projectileData", 
      "isRicochet", 
      "isSPG", 
      "movementDuration"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.startKillerVision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "killerVehicleID", 
      "playerVehicleID", 
      "isRicochet", 
      "projData", 
      "onEndingCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 478, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.startPlayerVision

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "projData", 
      "onEndingCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.stopActiveVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.trajectoryPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera"
}

### AvatarInputHandler.kill_cam_modes.KillCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "rotateMode", 
      "zoomMode", 
      "updatedByKeyboard"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillCamera.userInterruption

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/kill_cam_camera.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_KillModeBase__getRawSimulationData", 
    "_KillModeBase__onReceiveKillerID", 
    "_areBothTeamsAlive", 
    "_canShowKillerVisionInPeriod", 
    "_canSkipKillCamera", 
    "_canSwitchToAllyVehicle", 
    "_canSwitchToFreecam", 
    "_changeKillCamModeState", 
    "_checkSimulationAvailability", 
    "_handleModeExecution", 
    "_isFirstTenDeathsWheeledTank", 
    "_isKillByShot", 
    "_killerIsSpotted", 
    "_leaveMode", 
    "_switchToCtrlMode", 
    "_tryDecrementWheeledDeathCounter", 
    "_validateRawSimulationData", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "killCamCtrl", 
    "killCamState"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__getRawSimulationData

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__onReceiveKillerID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._areBothTeamsAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._canShowKillerVisionInPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._canSkipKillCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToAllyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToFreecam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._changeKillCamModeState

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._checkSimulationAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._handleModeExecution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._isFirstTenDeathsWheeledTank

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._isKillByShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._killerIsSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._leaveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetMode"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._tryDecrementWheeledDeathCounter

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase._validateRawSimulationData

- Kind: method
- Signature: (self, rawSimulationData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawSimulationData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "smoothFade"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.enable

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.killCamCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

### AvatarInputHandler.kill_cam_modes.KillModeBase.killCamState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.KillModeBase"
}

### AvatarInputHandler.kill_cam_modes.LOOK_AT_KILLER_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes.LookAtKillerMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LookAtKillerMode__handleCameraRotation", 
    "_LookAtKillerMode__handleLookAtKillerFlow", 
    "_LookAtKillerMode__startCameraRotation", 
    "_handleModeExecution", 
    "_leaveMode"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

### AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__handleCameraRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enemySpottedInsideAOI", 
      "killerIsSpotted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__startCameraRotation

- Kind: method
- Signature: (self, simAvailability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.LookAtKillerMode._handleModeExecution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.LookAtKillerMode._leaveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.POSTMORTEM_MODIFIERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEATHFREECAM", 
    "DISABLE_TANK_CYCLE", 
    "DISABLE_TANK_TARGET_FOLLOW", 
    "ENABLED_IF_NO_ALLY", 
    "FORCED_IF_NO_LIVES", 
    "KILLCAM", 
    "POSTMORTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FADE_DELAY_TIME", 
    "KILLER_VEHICLE_CAMERA_DISTANCE", 
    "KILLER_VEHICLE_CAMERA_PIVOT_SETTINGS", 
    "KILLER_VEHICLE_PITCH_OFFSET", 
    "KILLER_VISION_TIME", 
    "_PostmortemDelay__cancelWait", 
    "_PostmortemDelay__fadeScreen", 
    "_PostmortemDelay__moveCameraTo", 
    "_PostmortemDelay__onContinueBattle", 
    "_PostmortemDelay__onKillerVisionFinished", 
    "_PostmortemDelay__onRoundFinished", 
    "_PostmortemDelay__onVehicleLeaveWorld", 
    "_PostmortemDelay__setCameraSettings", 
    "_PostmortemDelay__showChoiceWindow", 
    "_PostmortemDelay__startKillerVision", 
    "_PostmortemDelay__tryStartKillerVision", 
    "destroy", 
    "handleMouseEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__cancelWait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__fadeScreen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bFade"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__moveCameraTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "sourceVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onContinueBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onRoundFinished

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__setCameraSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetMP", 
      "pivotSettings", 
      "cameraDistance", 
      "yawPitch"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bShow"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__startKillerVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.PostmortemDelay.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PostEffectsManager", 
    "_SimulatedScene__createSimulatedVehicle", 
    "_SimulatedScene__createSimulatedVehicles", 
    "_SimulatedScene__getMechanicsInfo", 
    "_SimulatedScene__getTurretAndGunLimits", 
    "_SimulatedScene__hideGameplayEntities", 
    "_SimulatedScene__isAttackerSPG", 
    "_SimulatedScene__isVehicleAnimationInProgress", 
    "_SimulatedScene__onAnimatorFinished", 
    "_SimulatedScene__onSimulatedSceneEnded", 
    "_SimulatedScene__pauseParticlesAndEffects", 
    "_SimulatedScene__pauseSequences", 
    "_SimulatedScene__prepareAnimations", 
    "_SimulatedScene__showGameplayEntities", 
    "_SimulatedScene__simulatedVehiclesAppearanceReady", 
    "_SimulatedScene__truncateMovementData", 
    "create", 
    "destroy", 
    "disableScene", 
    "displayEffects", 
    "enableScene", 
    "getMovementData", 
    "hideEdgeEffects", 
    "pauseOrResumeAnimations", 
    "saveKillSnapshot", 
    "setPendingShotID", 
    "simulatedKillerID", 
    "simulatedVictimID", 
    "startAnimations", 
    "updateParticlesTimeScale", 
    "updateVehicleEntities", 
    "vehicleLoaded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "simulatedData", 
      "isPlayerVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getMechanicsInfo

- Kind: method
- Signature: (self, simVehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simVehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getTurretAndGunLimits

- Kind: method
- Signature: (self, simVeh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simVeh"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__hideGameplayEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isAttackerSPG

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onAnimatorFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onSimulatedSceneEnded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseParticlesAndEffects

- Kind: method
- Signature: (isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseSequences

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPaused"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__prepareAnimations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__showGameplayEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__truncateMovementData

- Kind: method
- Signature: (self, movementDataT0, movementDataT1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "movementDataT0", 
      "movementDataT1"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.disableScene

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.displayEffects

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.enableScene

- Kind: method
- Signature: (self, rawSimulationData, trajectoryPoints, killerIsSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rawSimulationData", 
      "trajectoryPoints", 
      "killerIsSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.getMovementData

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.hideEdgeEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.pauseOrResumeAnimations

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.saveKillSnapshot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.setPendingShotID

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedKillerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedVictimID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene"
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.startAnimations

- Kind: method
- Signature: (self, shotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.updateParticlesTimeScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPause"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.updateVehicleEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulatedScene.vehicleLoaded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.kill_cam_modes.SimulatedScene", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/simulated_scene.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.SimulationAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END_OF_BATTLE", 
    "NOT_AVAILABLE_MISSING_DATA", 
    "NOT_ENOUGH_TIME", 
    "NOT_KILLED_BY_SHOT", 
    "NOT_SUPPORTED_MODE", 
    "VEHICLES_TOO_CLOSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.kill_cam_modes.StartCamDirection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AWAY_FROM_TARGET", 
    "TOWARDS_TARGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.kill_cam_modes.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### AvatarInputHandler.kill_cam_modes.WHEELED_DEATH_DELAY_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.kill_cam_modes._BLACK_BG_IMG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.kill_cam_modes._KILL_CAM_WAIT_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._LEAVE_KILLER_VISION_FADE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._LOOK_AT_KILLER_DURATION_LEGACY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._LOOK_AT_KILLER_SUBSTITUTE_WAIT_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.kill_cam_modes._NO_SKIP_DEATH_CAM_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._PARTICLES_DURATION_AFTER_SHOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._PAUSE_BUTTON_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._PREPARE_KILLER_VISION_FADE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.kill_cam_modes._RADIUS_ALPHA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.kill_cam_modes._SHOW_DEAD_TANK_FADE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._SHOW_KILLER_VISION_FADE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._SKIP_KILL_CAM_BEFORE_AUTORESPAWN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.kill_cam_modes._START_VISION_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._TIME_BEFORE_FOLLOW_TANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._WHEELED_VEHICLE_POSTMORTEM_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.kill_cam_modes._logger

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

### AvatarInputHandler.kill_cam_modes._readCameraTransitionSettings

- Kind: function
- Signature: (cameraDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cameraDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.kill_cam_modes.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### AvatarInputHandler.kill_cam_modes.noexcept

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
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

- AvatarInputHandler.kill_cam_modes.ATTACK_REASON — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getIndex (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ATTACK_REASON — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ATTACK_REASON.getValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleFieldController.getAliveVehicles (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleFieldController.setVehicleVisible (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleFieldController.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleFieldController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__displayKillCamAnimationEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__enableEdgeDrawing (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndLeaveKillCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeAndPrepareKillCamData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__forceExitKillCamScene (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__initializeSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isDistanceFarEnough (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__notifyKillCamCtrl (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onAllVehiclesLoaded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onArenaPeriodChanged (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onRespawnInfoUpdate (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onSwitchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleAnimationFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__onVehicleRespawn (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__pauseResumeChanged (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__prepareAnimationsAndCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__setBlackScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__simulatedSceneEnded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__skipKillCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startBlackScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startKillCamSimulation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__startScreenFade (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__stopParticlesAfterShot (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._canSkipKillCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._checkSimulationAvailability (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._handleModeExecution (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._leaveMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode._validateRawSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.handleReplayKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamMode.togglePauseKillCam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamMode — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamMode._KillCamMode__isRicochet (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamMode — INHERITS → AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__adjustCameraDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__collisionLoop (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__enableTreeHiding (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getCameraLength (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getPointAboveWater (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__getPointBeforeCollision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__pauseMove (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__prepareMatrixWithTrajectoryPoints (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__resumeMove (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCurrentState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setCursorCollision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setKillCamDistance (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__setupCameraYawPitchBeforeSpin (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__shouldHideBushes (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseOneSpotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseOneUnspotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseThreeSpotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseThreeUnspotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseTwoSpotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startPhaseTwoUnspotted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__startTransitionPhase (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedFinish (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToSpottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedFinish (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedPhaseThree (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__transitionToUnspottedPhaseTwo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._KillCamera__updateCameraSettingsOnPause (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.calculatePhaseDurations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.calculateProperTravelTime (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.isCameraRotationInverted (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.resetCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.setCameraToLookTowards (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.setCollisionsOnlyAtPos (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.setTestData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.startKillerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.startPlayerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.stopActiveVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.update (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillCamera.userInterruption (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.currentState (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.delayMgr (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.hasNonPiercedDamage (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.hasProjectilePierced (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.isNonPenetratingExplosion (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.isSPG (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.playerHuskID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.projectileTriNorm (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillCamera.trajectoryPoints (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillCamera — INHERITS → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__getRawSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._KillModeBase__onReceiveKillerID (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._areBothTeamsAlive (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._canShowKillerVisionInPeriod (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._canSkipKillCamera (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToAllyVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._canSwitchToFreecam (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._changeKillCamModeState (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._checkSimulationAvailability (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._handleModeExecution (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._isFirstTenDeathsWheeledTank (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._isKillByShot (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._leaveMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._tryDecrementWheeledDeathCounter (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase._validateRawSimulationData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase.disable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase.enable (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.KillModeBase.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillModeBase._killerIsSpotted (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillModeBase.camera (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillModeBase.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillModeBase.killCamCtrl (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.KillModeBase.killCamState (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.KillModeBase — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.KillModeBase — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__handleCameraRotation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.LookAtKillerMode._LookAtKillerMode__startCameraRotation (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.LookAtKillerMode._handleModeExecution (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.LookAtKillerMode._leaveMode (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.LookAtKillerMode — INHERITS → AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.POSTMORTEM_MODIFIERS — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__cancelWait (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onContinueBattle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onRoundFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__startKillerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay.start (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.PostmortemDelay.stop (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.PostmortemDelay — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicle (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__createSimulatedVehicles (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getMechanicsInfo (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__getTurretAndGunLimits (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__hideGameplayEntities (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isAttackerSPG (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__isVehicleAnimationInProgress (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onAnimatorFinished (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__onSimulatedSceneEnded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseParticlesAndEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__pauseSequences (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__prepareAnimations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__showGameplayEntities (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__simulatedVehiclesAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene._SimulatedScene__truncateMovementData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.create (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.destroy (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.disableScene (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.displayEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.enableScene (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.getMovementData (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.hideEdgeEffects (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.pauseOrResumeAnimations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.saveKillSnapshot (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.setPendingShotID (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.startAnimations (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.updateParticlesTimeScale (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.updateVehicleEntities (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_METHOD → AvatarInputHandler.kill_cam_modes.SimulatedScene.vehicleLoaded (Runtime class dictionary)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedKillerID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — DECLARES_PROPERTY → AvatarInputHandler.kill_cam_modes.SimulatedScene.simulatedVictimID (Runtime property descriptor)
- AvatarInputHandler.kill_cam_modes.SimulatedScene — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.SimulationAvailability — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.StartCamDirection — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- AvatarInputHandler.kill_cam_modes — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.kill_cam_modes — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- AvatarInputHandler.kill_cam_modes — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → typing (Runtime module namespace reference)
- AvatarInputHandler.kill_cam_modes — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:13Z | runtime_introspection | Read-only REPL inventory: 432 symbols and 423 relationships.
