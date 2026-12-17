# AffectComponent runtime API

- Module: AffectComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:18Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### AffectComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AffectComponent", 
    "AffectComponentsSystem", 
    "BREvents", 
    "BigWorld", 
    "CGF", 
    "FireCircleAffectComponent", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "RepairAffectComponent", 
    "TrapAffectComponent", 
    "_DAMAGE_OVER_TIME_ZONE_", 
    "_FIRE_CIRCLE_ZONE_", 
    "_HEAL_OVER_TIME_ZONE_", 
    "_ZONE_ACTIVATE_EVENT_", 
    "_ZONE_DEACTIVATE_EVENT_", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getEffectConfig", 
    "getInfluenceZoneType", 
    "logging", 
    "nextTick"
  ]
}

### AffectComponent.AffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AffectComponent__guiSessionProvider", 
    "_activateSoundEvent", 
    "_createParticles", 
    "_deactivateSoundEvent", 
    "_onUpdateObservedVehicleData", 
    "_onVehicleKilled", 
    "_removeParticles", 
    "activate", 
    "deactivate", 
    "getVehicleConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AffectComponent.AffectComponent._activateSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent._createParticles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent._deactivateSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent._onVehicleKilled

- Kind: method
- Signature: (self, targetID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent._removeParticles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponent.getVehicleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.AffectComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FireCircleActivated", 
    "FireCircleDeactivated", 
    "Reactions", 
    "RepairActivated", 
    "RepairDeactivated", 
    "TrapActivated", 
    "TrapDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### AffectComponent.AffectComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponentsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.BREvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AffectComponent.BREvents.getSoundObject

- Kind: method
- Signature: (name, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.BREvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.BREvents.playSound

- Kind: method
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.BREvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.BREvents.playSoundPos

- Kind: method
- Signature: (eventName, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.BREvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.FireCircleAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### AffectComponent.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AffectComponent.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.IBattleSessionProvider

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

### AffectComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider", 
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

### AffectComponent.RepairAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_RepairAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### AffectComponent.TrapAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TrapAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### AffectComponent._DAMAGE_OVER_TIME_ZONE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AffectComponent._FIRE_CIRCLE_ZONE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AffectComponent._HEAL_OVER_TIME_ZONE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AffectComponent._logger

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

### AffectComponent.getEffectConfig

- Kind: function
- Signature: (influenceZoneType, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "influenceZoneType", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.getInfluenceZoneType

- Kind: function
- Signature: (pointDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pointDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AffectComponent.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AffectComponent.nextTick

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
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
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

- AffectComponent.AffectComponentsSystem — DECLARES_METHOD → AffectComponent.AffectComponentsSystem.update (Runtime class dictionary)
- AffectComponent.AffectComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._activateSoundEvent (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._createParticles (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._deactivateSoundEvent (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._onVehicleKilled (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._removeParticles (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent.activate (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent.deactivate (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent.getVehicleConfig (Runtime class dictionary)
- AffectComponent.AffectComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.BREvents — DECLARES_METHOD → AffectComponent.BREvents.getSoundObject (Runtime class dictionary)
- AffectComponent.BREvents — DECLARES_METHOD → AffectComponent.BREvents.playSound (Runtime class dictionary)
- AffectComponent.BREvents — DECLARES_METHOD → AffectComponent.BREvents.playSoundPos (Runtime class dictionary)
- AffectComponent.BREvents — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.FireCircleAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.start (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.RepairAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent.TrapAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AffectComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- AffectComponent — IMPORTS → CGF (Runtime module namespace reference)
- AffectComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- AffectComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AffectComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:18Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 66 relationships.
