# gui.battle_control.controllers.personal_efficiency_ctrl runtime API

- Module: gui.battle_control.controllers.personal_efficiency_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:19Z
- Symbols: 126
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.personal_efficiency_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BitmaskHelper", 
    "Event", 
    "IBattleController", 
    "PersonalEfficiencyController", 
    "_AGGREGATED_DAMAGE_EFFICIENCY_TYPES", 
    "_CriticalHitsEfficiencyInfo", 
    "_DamageEfficiencyInfo", 
    "_DestructibleDamagedEfficiencyInfo", 
    "_ETYPE", 
    "_EfficiencyInfo", 
    "_FEEDBACK_EVENT_TYPE_TO_PERSONAL_EFFICIENCY_TYPE", 
    "_FET", 
    "_FeedbackEventEfficiencyInfo", 
    "_LOG_MAX_LEN", 
    "_createEfficiencyInfoFromFeedbackEvent", 
    "absolute_import", 
    "createEfficiencyCtrl", 
    "defaultdict", 
    "deque", 
    "range", 
    "weakref"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_onPlayerFeedbackReceived", 
    "_onPlayerSummaryFeedbackReceived", 
    "_onVehicleChanged", 
    "getControllerID", 
    "getLoogedEfficiency", 
    "getTotalEfficiency", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerSummaryFeedbackReceived

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onVehicleChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getLoogedEfficiency

- Kind: method
- Signature: (self, types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getTotalEfficiency

- Kind: method
- Signature: (self, eType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_CriticalHitsEfficiencyInfo__critsExtra", 
    "getAttackerMechanicShotMode", 
    "getCritsCount", 
    "getShellType", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEqDamage", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isRam", 
    "isShellGold", 
    "isShot", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getCritsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBattleshipStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBerserker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBomberEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBombersDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBrander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBranderRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isCorrodingShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDamagingSmoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDestroyerStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireDamageZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFortArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefield

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefieldZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isProtectionZoneDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShellGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isStaticDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isWorldCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_DamageEfficiencyInfo__damage", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "getSecondaryAttackReasonID", 
    "getShellType", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBerserker", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isClingBranderRam", 
    "isCorrodingShot", 
    "isDamagingSmoke", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isFire", 
    "isFireCircle", 
    "isFireDamageZone", 
    "isFortArtilleryEqDamage", 
    "isHERocket", 
    "isHidden", 
    "isMineFieldDamage", 
    "isMinefield", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isRam", 
    "isShellGold", 
    "isShot", 
    "isSpawnedBotExplosion", 
    "isSpawnedBotRam", 
    "isStaticDeathZone", 
    "isThunderStrike", 
    "isWorldCollision"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getSecondaryAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBattleshipStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBerserker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBomberEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBombersDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBrander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBranderRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isCorrodingShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDamagingSmoke

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDestroyerStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireDamageZone

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFortArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHERocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMineFieldDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefield

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefieldZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isProtectionZoneDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isRam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShellGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotExplosion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotRam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isStaticDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isWorldCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DestructibleDamagedEfficiencyInfo__damage", 
    "getAttackReasonID", 
    "getAttackerMechanicShotMode", 
    "getDamage", 
    "isArtilleryEqDamage", 
    "isBattleshipStrike", 
    "isBomberEqDamage", 
    "isBombersDamage", 
    "isClingBrander", 
    "isDeathZone", 
    "isDestroyerStrike", 
    "isHERocket", 
    "isMinefieldZone", 
    "isProtectionZoneDamage", 
    "isShot", 
    "isStaticDeathZone"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackReasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isArtilleryEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBattleshipStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBomberEqDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBombersDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isClingBrander

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDestroyerStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isHERocket

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isMinefieldZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isProtectionZoneDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isShot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isStaticDeathZone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._ETYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EfficiencyInfo__type", 
    "getAttackerMechanicShotMode", 
    "getType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getAttackerMechanicShotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._FET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FeedbackEventEfficiencyInfo__arenaVehID", 
    "_FeedbackEventEfficiencyInfo__battleEventType", 
    "getArenaVehicleID", 
    "getBattleEventType"
  ], 
  "bases": [
    "gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getArenaVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getBattleEventType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._LOG_MAX_LEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.personal_efficiency_ctrl._createEfficiencyInfoFromFeedbackEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.personal_efficiency_ctrl.createEfficiencyCtrl

- Kind: function
- Signature: (setup, feedback, vehStateCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.personal_efficiency_ctrl.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### gui.battle_control.controllers.personal_efficiency_ctrl.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

### gui.battle_control.controllers.personal_efficiency_ctrl.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.personal_efficiency_ctrl.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.personal_efficiency_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.add (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.remove (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerFeedbackReceived (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onPlayerSummaryFeedbackReceived (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController._onVehicleChanged (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getLoogedEfficiency (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.getTotalEfficiency (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.PersonalEfficiencyController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFire (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isFortArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._CriticalHitsEfficiencyInfo — INHERITS → gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getSecondaryAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.getShellType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBerserker (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isClingBranderRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isCorrodingShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDamagingSmoke (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFire (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireCircle (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFireDamageZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isFortArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHERocket (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isHidden (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMineFieldDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefield (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShellGold (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotExplosion (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isSpawnedBotRam (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isThunderStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo.isWorldCollision (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DamageEfficiencyInfo — INHERITS → gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackReasonID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isArtilleryEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBattleshipStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBomberEqDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isBombersDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isClingBrander (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isDestroyerStrike (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isHERocket (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isMinefieldZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isProtectionZoneDamage (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isShot (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo.isStaticDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._DestructibleDamagedEfficiencyInfo — INHERITS → gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._ETYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getAttackerMechanicShotMode (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo.getType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._FET — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getArenaVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo.getBattleEventType (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl._FeedbackEventEfficiencyInfo — INHERITS → gui.battle_control.controllers.personal_efficiency_ctrl._EfficiencyInfo (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.range._newrange__getitem_slice (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.range.count (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — DECLARES_METHOD → gui.battle_control.controllers.personal_efficiency_ctrl.range.index (Runtime class dictionary)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.personal_efficiency_ctrl.range.start (Runtime property descriptor)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.personal_efficiency_ctrl.range.step (Runtime property descriptor)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — DECLARES_PROPERTY → gui.battle_control.controllers.personal_efficiency_ctrl.range.stop (Runtime property descriptor)
- gui.battle_control.controllers.personal_efficiency_ctrl.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.battle_control.controllers.personal_efficiency_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.personal_efficiency_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:09Z | runtime_introspection | Read-only REPL inventory: 126 symbols and 124 relationships.
