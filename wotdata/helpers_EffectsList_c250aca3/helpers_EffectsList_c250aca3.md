# helpers.EffectsList runtime API

- Module: helpers.EffectsList
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:17Z
- Symbols: 260
- Resources: 0

## Runtime symbols

### helpers.EffectsList

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 92, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "COLOR_WHITE", 
    "DecalMap", 
    "EFFECT_DELETE_REASON", 
    "EPIC_CONSTS", 
    "EffectsList", 
    "EffectsListPlayer", 
    "EffectsTimeLine", 
    "EffectsTimeLinePrereqs", 
    "Enum", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "IS_EDITOR", 
    "ImpactNames", 
    "KeyPoint", 
    "Math", 
    "PixieBG", 
    "RespawnDestroyEffect", 
    "SoftException", 
    "SoundGroups", 
    "SoundStartParam", 
    "SpecialKeyPointNames", 
    "WWISE", 
    "_ALLOW_DYNAMIC_LIGHTS", 
    "_AnimationEffectDesc", 
    "_AutoShootTracerSoundEffectDesc", 
    "_BaseSoundEvent", 
    "_CollisionDamageSoundEffectDesc", 
    "_CollisionSoundEffectDesc", 
    "_DecalEffectDesc", 
    "_DestructionSoundEffectDesc", 
    "_EffectDesc", 
    "_FlashBangEffectDesc", 
    "_FriendlyFlashBangEffectDesc", 
    "_LifetimeSoundEffectDesc", 
    "_LightEffectDesc", 
    "_ModelEffectDesc", 
    "_NodeSoundEffectDesc", 
    "_NodeWithLocal", 
    "_PixieEffectDesc", 
    "_PostProcessEffectDesc", 
    "_ShockWaveEffectDesc", 
    "_ShotSoundEffectDesc", 
    "_SoundEffectDesc", 
    "_StopEmissionEffectDesc", 
    "_TracerDelaySound", 
    "_TracerDelaySoundState", 
    "_TracerSoundEffectDesc", 
    "_VisibilityEffectDesc", 
    "_createEffectDesc", 
    "_effectDescFactory", 
    "_effectDescTypeToKey", 
    "_findTargetModel", 
    "_findTargetNode", 
    "_findTargetNodeSafe", 
    "_getDamageSize", 
    "_getDynCollisionTransformProvider", 
    "_getHitPoint", 
    "_getSurfaceAlignedTransform", 
    "_isPyModel", 
    "_isVehiclePresent", 
    "_logger", 
    "_raiseWrongConfig", 
    "absolute_import", 
    "dependency", 
    "division", 
    "effectsFromSection", 
    "getGunSoundObject", 
    "getGunSoundObjectDistance", 
    "helpers", 
    "intern", 
    "logging", 
    "material_kinds", 
    "namedtuple", 
    "partial", 
    "random", 
    "reflectedNamedTuple", 
    "reload", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### helpers.EffectsList.EFFECT_DELETE_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FORCE_DELETE", 
    "KEEP_POSTEFFECTS", 
    "LIST_DESTRUCTION", 
    "REACHED_END_KEY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### helpers.EffectsList.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.EffectsList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EffectsList__effectDescList", 
    "attachTo", 
    "descriptors", 
    "detachAllFrom", 
    "detachFrom", 
    "prerequisites", 
    "reattachTo", 
    "relatedEffects"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.EffectsList.attachTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsList"
}

### helpers.EffectsList.EffectsList.descriptors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsList"
}

### helpers.EffectsList.EffectsList.detachAllFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsList"
}

### helpers.EffectsList.EffectsList.detachFrom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsList"
}

### helpers.EffectsList.EffectsList.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsList"
}

### helpers.EffectsList.EffectsList.reattachTo

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsList"
}

### helpers.EffectsList.EffectsListPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsListPlayer"
}

### helpers.EffectsList.EffectsTimeLine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EffectsTimeLine(keyPoints, effectsList)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectsList", 
    "keyPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.EffectsList.EffectsTimeLine._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

### helpers.EffectsList.EffectsTimeLine._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EffectsTimeLine object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

### helpers.EffectsList.EffectsTimeLine._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EffectsTimeLine object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

### helpers.EffectsList.EffectsTimeLine.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

### helpers.EffectsList.EffectsTimeLine.keyPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLine"
}

### helpers.EffectsList.EffectsTimeLinePrereqs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EffectsTimeLinePrereqs(keyPoints, effectsList, prereqs)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "effectsList", 
    "keyPoints", 
    "prereqs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.EffectsList.EffectsTimeLinePrereqs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

### helpers.EffectsList.EffectsTimeLinePrereqs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EffectsTimeLinePrereqs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

### helpers.EffectsList.EffectsTimeLinePrereqs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EffectsTimeLinePrereqs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

### helpers.EffectsList.EffectsTimeLinePrereqs.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

### helpers.EffectsList.EffectsTimeLinePrereqs.keyPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

### helpers.EffectsList.EffectsTimeLinePrereqs.prereqs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.EffectsTimeLinePrereqs"
}

### helpers.EffectsList.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.Enum"
}

### helpers.EffectsList.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### helpers.EffectsList.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.IBattleSessionProvider"
}

### helpers.EffectsList.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### helpers.EffectsList.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ILobbyContext"
}

### helpers.EffectsList.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.EffectsList.ImpactNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImpactNames(impactNPC_PC, impactPC_NPC, impactNPC_NPC, impactFNPC_PC)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactFNPC_PC", 
    "impactNPC_NPC", 
    "impactNPC_PC", 
    "impactPC_NPC"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.EffectsList.ImpactNames._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.ImpactNames._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImpactNames object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.ImpactNames._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImpactNames object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.ImpactNames.impactFNPC_PC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.ImpactNames.impactNPC_NPC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.ImpactNames.impactNPC_PC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.ImpactNames.impactPC_NPC

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.ImpactNames"
}

### helpers.EffectsList.KeyPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

KeyPoint(name, time)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "time"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.EffectsList.KeyPoint._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.KeyPoint"
}

### helpers.EffectsList.KeyPoint._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new KeyPoint object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.KeyPoint"
}

### helpers.EffectsList.KeyPoint._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new KeyPoint object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.KeyPoint"
}

### helpers.EffectsList.KeyPoint.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.KeyPoint"
}

### helpers.EffectsList.KeyPoint.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.KeyPoint"
}

### helpers.EffectsList.PixieBG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.PixieBG.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.enablePixie

- Kind: method
- Signature: (pixie, turnOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.force

- Kind: method
- Signature: (self, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.onLoad

- Kind: method
- Signature: (pixieBGRef, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.onPixieLoaded

- Kind: method
- Signature: (self, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.scale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.stopEmission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.PixieBG.stopLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.PixieBG"
}

### helpers.EffectsList.RespawnDestroyEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RespawnDestroyEffect__playDestroyEffect", 
    "play"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect

- Kind: method
- Signature: (cls, entity, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.RespawnDestroyEffect"
}

### helpers.EffectsList.RespawnDestroyEffect.play

- Kind: method
- Signature: (cls, vehicle_id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.RespawnDestroyEffect"
}

### helpers.EffectsList.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### helpers.EffectsList.SoundStartParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SoundStartParam(name, value)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.EffectsList.SoundStartParam._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

### helpers.EffectsList.SoundStartParam._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SoundStartParam object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

### helpers.EffectsList.SoundStartParam._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SoundStartParam object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

### helpers.EffectsList.SoundStartParam.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

### helpers.EffectsList.SoundStartParam.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList.SoundStartParam"
}

### helpers.EffectsList.SpecialKeyPointNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "END", 
    "START", 
    "STATIC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList._ALLOW_DYNAMIC_LIGHTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.EffectsList._AnimationEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "TYPE", 
    "_name", 
    "create", 
    "delete"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._AnimationEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._AnimationEffectDesc"
}

### helpers.EffectsList._AnimationEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._AnimationEffectDesc"
}

### helpers.EffectsList._AutoShootTracerSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TYPE", 
    "_AutoShootTracerSoundEffectDesc__sessionProvider", 
    "_canCreateSoundObject"
  ], 
  "bases": [
    "helpers.EffectsList._TracerSoundEffectDesc"
  ]
}

### helpers.EffectsList._AutoShootTracerSoundEffectDesc._canCreateSoundObject

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._AutoShootTracerSoundEffectDesc"
}

### helpers.EffectsList._BaseSoundEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getName", 
    "_isPlayer", 
    "_makeElem", 
    "_parameters", 
    "_register", 
    "_soundName", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._BaseSoundEvent._getName

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._BaseSoundEvent._isPlayer

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._BaseSoundEvent._makeElem

- Kind: method
- Signature: (self, node, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._BaseSoundEvent._register

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._BaseSoundEvent.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._BaseSoundEvent.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._BaseSoundEvent.reattach

- Kind: method
- Signature: (self, elem, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._BaseSoundEvent"
}

### helpers.EffectsList._CollisionDamageSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

### helpers.EffectsList._CollisionDamageSoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._CollisionDamageSoundEffectDesc"
}

### helpers.EffectsList._CollisionSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "TYPE", 
    "_CollisionSoundEffectDesc__parceNames", 
    "_getName", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

### helpers.EffectsList._CollisionSoundEffectDesc._CollisionSoundEffectDesc__parceNames

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._CollisionSoundEffectDesc"
}

### helpers.EffectsList._CollisionSoundEffectDesc._getName

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._CollisionSoundEffectDesc"
}

### helpers.EffectsList._CollisionSoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._CollisionSoundEffectDesc"
}

### helpers.EffectsList._DecalEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "TYPE", 
    "_bumpTexName", 
    "_groupName", 
    "_ignoreAlbedo", 
    "_randomYaw", 
    "_size", 
    "_smTexName", 
    "_texName", 
    "_variation", 
    "create", 
    "delete"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._DecalEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._DecalEffectDesc"
}

### helpers.EffectsList._DecalEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._DecalEffectDesc"
}

### helpers.EffectsList._DestructionSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "_DestructionSoundEffectDesc__readParameters", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

### helpers.EffectsList._DestructionSoundEffectDesc._DestructionSoundEffectDesc__readParameters

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._DestructionSoundEffectDesc"
}

### helpers.EffectsList._DestructionSoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._DestructionSoundEffectDesc"
}

### helpers.EffectsList._EffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_nodeName", 
    "create", 
    "delete", 
    "duration", 
    "endKey", 
    "prerequisites", 
    "reattach", 
    "startKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList._EffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

### helpers.EffectsList._EffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

### helpers.EffectsList._EffectDesc.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

### helpers.EffectsList._EffectDesc.reattach

- Kind: method
- Signature: (self, elem, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._EffectDesc"
}

### helpers.EffectsList._FlashBangEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "TYPE", 
    "_FlashBangEffectDesc__clbackId", 
    "_FlashBangEffectDesc__fba", 
    "_FlashBangEffectDesc__removeMe", 
    "_FlashBangEffectDesc__sessionProvider", 
    "_duration", 
    "_isMarkedForPlay", 
    "_keyframes", 
    "create", 
    "delete", 
    "prerequisites", 
    "renderSettings"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._FlashBangEffectDesc._FlashBangEffectDesc__removeMe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

### helpers.EffectsList._FlashBangEffectDesc._isMarkedForPlay

- Kind: method
- Signature: (cls, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

### helpers.EffectsList._FlashBangEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

### helpers.EffectsList._FlashBangEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

### helpers.EffectsList._FlashBangEffectDesc.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._FlashBangEffectDesc"
}

### helpers.EffectsList._FriendlyFlashBangEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TYPE", 
    "_isMarkedForPlay"
  ], 
  "bases": [
    "helpers.EffectsList._FlashBangEffectDesc"
  ]
}

### helpers.EffectsList._FriendlyFlashBangEffectDesc._isMarkedForPlay

- Kind: method
- Signature: (cls, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._FriendlyFlashBangEffectDesc"
}

### helpers.EffectsList._LifetimeSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TYPE"
  ], 
  "bases": [
    "helpers.EffectsList._DestructionSoundEffectDesc"
  ]
}

### helpers.EffectsList._LightEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "TYPE", 
    "_alwaysUpdate", 
    "_callbackCreate", 
    "_castShadows", 
    "_color", 
    "_colorAnimation", 
    "_innerRadius", 
    "_multiplierAnimation", 
    "_offset", 
    "_outerRadius", 
    "create", 
    "delete", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._LightEffectDesc._callbackCreate

- Kind: method
- Signature: (self, elem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

### helpers.EffectsList._LightEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

### helpers.EffectsList._LightEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

### helpers.EffectsList._LightEffectDesc.reattach

- Kind: method
- Signature: (self, elem, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._LightEffectDesc"
}

### helpers.EffectsList._ModelEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "TYPE", 
    "_animation", 
    "_modelName", 
    "create", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._ModelEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

### helpers.EffectsList._ModelEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

### helpers.EffectsList._ModelEffectDesc.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

### helpers.EffectsList._ModelEffectDesc.reattach

- Kind: method
- Signature: (self, elem, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._ModelEffectDesc"
}

### helpers.EffectsList._NodeSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "TYPE", 
    "_dopplerEffect", 
    "create", 
    "effectUniqId", 
    "nextUniqueID"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

### helpers.EffectsList._NodeSoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._NodeSoundEffectDesc"
}

### helpers.EffectsList._NodeSoundEffectDesc.nextUniqueID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._NodeSoundEffectDesc"
}

### helpers.EffectsList._NodeWithLocal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "actualNode", 
    "attach"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList._NodeWithLocal.actualNode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.EffectsList._NodeWithLocal"
}

### helpers.EffectsList._NodeWithLocal.attach

- Kind: method
- Signature: (self, attachment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._NodeWithLocal"
}

### helpers.EffectsList._PixieEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "TYPE", 
    "_PixieEffectDesc__prototypePixies", 
    "_alwaysUpdate", 
    "_callbackAfterLoading", 
    "_callbackCreate", 
    "_files", 
    "_force", 
    "_havokFiles", 
    "_orientByClosestSurfaceNormal", 
    "_surfaceMatKinds", 
    "create", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._PixieEffectDesc._callbackAfterLoading

- Kind: method
- Signature: (self, pixieBG, elem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

### helpers.EffectsList._PixieEffectDesc._callbackCreate

- Kind: method
- Signature: (self, elem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

### helpers.EffectsList._PixieEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

### helpers.EffectsList._PixieEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

### helpers.EffectsList._PixieEffectDesc.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

### helpers.EffectsList._PixieEffectDesc.reattach

- Kind: method
- Signature: (self, elem, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PixieEffectDesc"
}

### helpers.EffectsList._PostProcessEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "TYPE", 
    "create", 
    "delete", 
    "prerequisites"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._PostProcessEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PostProcessEffectDesc"
}

### helpers.EffectsList._PostProcessEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PostProcessEffectDesc"
}

### helpers.EffectsList._PostProcessEffectDesc.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._PostProcessEffectDesc"
}

### helpers.EffectsList._ShockWaveEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TYPE"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._ShotSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TYPE", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._BaseSoundEvent"
  ]
}

### helpers.EffectsList._ShotSoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._ShotSoundEffectDesc"
}

### helpers.EffectsList._SoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "TYPE", 
    "_SoundEffectDesc__lobbyContext", 
    "_SoundEffectDesc__sessionProvider", 
    "_SoundEffectDesc__setFriendlyFireRTPC", 
    "_dynamic", 
    "_impactNames", 
    "_soundName", 
    "_soundNames", 
    "_stopSyncVisual", 
    "_switch_impact_surface", 
    "_switch_shell_type", 
    "create", 
    "delete", 
    "prerequisites", 
    "reattach"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._SoundEffectDesc._SoundEffectDesc__setFriendlyFireRTPC

- Kind: method
- Signature: (self, attackerID, sound, soundNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

### helpers.EffectsList._SoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

### helpers.EffectsList._SoundEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

### helpers.EffectsList._SoundEffectDesc.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

### helpers.EffectsList._SoundEffectDesc.reattach

- Kind: method
- Signature: (self, elem, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._SoundEffectDesc"
}

### helpers.EffectsList._StopEmissionEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "TYPE", 
    "create"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._StopEmissionEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._StopEmissionEffectDesc"
}

### helpers.EffectsList._TracerDelaySound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TracerDelaySound__getSoundName", 
    "_TracerDelaySound__needPlay", 
    "_TracerDelaySound__playSound", 
    "_TracerDelaySound__sessionProvider", 
    "_TracerDelaySound__soundDelayBeforeEnd", 
    "_soundName", 
    "create", 
    "delete"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList._TracerDelaySound._TracerDelaySound__getSoundName

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

### helpers.EffectsList._TracerDelaySound._TracerDelaySound__needPlay

- Kind: method
- Signature: (self, collisionTime, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

### helpers.EffectsList._TracerDelaySound._TracerDelaySound__playSound

- Kind: method
- Signature: (self, state, soundName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

### helpers.EffectsList._TracerDelaySound.create

- Kind: method
- Signature: (self, soundObject, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

### helpers.EffectsList._TracerDelaySound.delete

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerDelaySound"
}

### helpers.EffectsList._TracerDelaySoundState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "soundCallback", 
    "soundObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList._TracerSoundEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "TYPE", 
    "_TracerSoundEffectDesc__tracerDelaySound", 
    "_canCreateSoundObject", 
    "_getName", 
    "_isPlayer", 
    "_register", 
    "create", 
    "delete", 
    "shellTypesMap"
  ], 
  "bases": [
    "helpers.EffectsList._NodeSoundEffectDesc"
  ]
}

### helpers.EffectsList._TracerSoundEffectDesc._canCreateSoundObject

- Kind: method
- Signature: (self, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

### helpers.EffectsList._TracerSoundEffectDesc._getName

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

### helpers.EffectsList._TracerSoundEffectDesc._isPlayer

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

### helpers.EffectsList._TracerSoundEffectDesc._register

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

### helpers.EffectsList._TracerSoundEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

### helpers.EffectsList._TracerSoundEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._TracerSoundEffectDesc"
}

### helpers.EffectsList._VisibilityEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "TYPE", 
    "_hasInitial", 
    "_initial", 
    "create", 
    "delete"
  ], 
  "bases": [
    "helpers.EffectsList._EffectDesc"
  ]
}

### helpers.EffectsList._VisibilityEffectDesc.create

- Kind: method
- Signature: (self, model, effects, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._VisibilityEffectDesc"
}

### helpers.EffectsList._VisibilityEffectDesc.delete

- Kind: method
- Signature: (self, elem, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EffectsList._VisibilityEffectDesc"
}

### helpers.EffectsList._createEffectDesc

- Kind: function
- Signature: (eType, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._findTargetModel

- Kind: function
- Signature: (model, nodes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._findTargetNode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._findTargetNodeSafe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._getDamageSize

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._getDynCollisionTransformProvider

- Kind: function
- Signature: (entityID, componentIDx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._getHitPoint

- Kind: function
- Signature: (model, nodeName, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._getSurfaceAlignedTransform

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._isPyModel

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._isVehiclePresent

- Kind: function
- Signature: (args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList._logger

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

### helpers.EffectsList._raiseWrongConfig

- Kind: function
- Signature: (paramName, effectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.effectsFromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.getGunSoundObject

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.getGunSoundObjectDistance

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.EffectsList.reflectedNamedTuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.reload

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EffectsList.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.EffectsList.EFFECT_DELETE_REASON — INHERITS → enum.Enum (Runtime class __bases__)
- helpers.EffectsList.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer.clear (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer.keyOff (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer.play (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer.reattachTo (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_METHOD → helpers.EffectsList.EffectsListPlayer.stop (Runtime class dictionary)
- helpers.EffectsList.EffectsListPlayer — DECLARES_PROPERTY → helpers.EffectsList.EffectsListPlayer.effectsList (Runtime property descriptor)
- helpers.EffectsList.EffectsListPlayer — DECLARES_PROPERTY → helpers.EffectsList.EffectsListPlayer.isPlaying (Runtime property descriptor)
- helpers.EffectsList.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.EffectsList — DECLARES_METHOD → helpers.EffectsList.EffectsList.attachTo (Runtime class dictionary)
- helpers.EffectsList.EffectsList — DECLARES_METHOD → helpers.EffectsList.EffectsList.descriptors (Runtime class dictionary)
- helpers.EffectsList.EffectsList — DECLARES_METHOD → helpers.EffectsList.EffectsList.detachAllFrom (Runtime class dictionary)
- helpers.EffectsList.EffectsList — DECLARES_METHOD → helpers.EffectsList.EffectsList.detachFrom (Runtime class dictionary)
- helpers.EffectsList.EffectsList — DECLARES_METHOD → helpers.EffectsList.EffectsList.prerequisites (Runtime class dictionary)
- helpers.EffectsList.EffectsList — DECLARES_METHOD → helpers.EffectsList.EffectsList.reattachTo (Runtime class dictionary)
- helpers.EffectsList.EffectsList — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.EffectsTimeLinePrereqs — DECLARES_METHOD → helpers.EffectsList.EffectsTimeLinePrereqs._asdict (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLinePrereqs — DECLARES_METHOD → helpers.EffectsList.EffectsTimeLinePrereqs._make (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLinePrereqs — DECLARES_METHOD → helpers.EffectsList.EffectsTimeLinePrereqs._replace (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLinePrereqs — DECLARES_PROPERTY → helpers.EffectsList.EffectsTimeLinePrereqs.effectsList (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs — DECLARES_PROPERTY → helpers.EffectsList.EffectsTimeLinePrereqs.keyPoints (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs — DECLARES_PROPERTY → helpers.EffectsList.EffectsTimeLinePrereqs.prereqs (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLinePrereqs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.EffectsTimeLine — DECLARES_METHOD → helpers.EffectsList.EffectsTimeLine._asdict (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLine — DECLARES_METHOD → helpers.EffectsList.EffectsTimeLine._make (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLine — DECLARES_METHOD → helpers.EffectsList.EffectsTimeLine._replace (Runtime class dictionary)
- helpers.EffectsList.EffectsTimeLine — DECLARES_PROPERTY → helpers.EffectsList.EffectsTimeLine.effectsList (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLine — DECLARES_PROPERTY → helpers.EffectsList.EffectsTimeLine.keyPoints (Runtime property descriptor)
- helpers.EffectsList.EffectsTimeLine — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.Enum — DECLARES_METHOD → helpers.EffectsList.Enum._convert (Runtime class dictionary)
- helpers.EffectsList.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.exit (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.getCtx (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.start (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.stop (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_METHOD → helpers.EffectsList.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_PROPERTY → helpers.EffectsList.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_PROPERTY → helpers.EffectsList.IBattleSessionProvider.battleCache (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_PROPERTY → helpers.EffectsList.IBattleSessionProvider.dynamic (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_PROPERTY → helpers.EffectsList.IBattleSessionProvider.invitations (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_PROPERTY → helpers.EffectsList.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider — DECLARES_PROPERTY → helpers.EffectsList.IBattleSessionProvider.shared (Runtime property descriptor)
- helpers.EffectsList.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.clear (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getBattlesCount (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getCredentials (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getGuiCtx (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getPeripheryName (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getRegionCode (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.getServerSettings (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.isAccountComplete (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.setAccountComplete (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.setCredentials (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.setServerSettings (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.update (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_METHOD → helpers.EffectsList.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- helpers.EffectsList.ILobbyContext — DECLARES_PROPERTY → helpers.EffectsList.ILobbyContext.collectUiStats (Runtime property descriptor)
- helpers.EffectsList.ILobbyContext — DECLARES_PROPERTY → helpers.EffectsList.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- helpers.EffectsList.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.ImpactNames — DECLARES_METHOD → helpers.EffectsList.ImpactNames._asdict (Runtime class dictionary)
- helpers.EffectsList.ImpactNames — DECLARES_METHOD → helpers.EffectsList.ImpactNames._make (Runtime class dictionary)
- helpers.EffectsList.ImpactNames — DECLARES_METHOD → helpers.EffectsList.ImpactNames._replace (Runtime class dictionary)
- helpers.EffectsList.ImpactNames — DECLARES_PROPERTY → helpers.EffectsList.ImpactNames.impactFNPC_PC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames — DECLARES_PROPERTY → helpers.EffectsList.ImpactNames.impactNPC_NPC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames — DECLARES_PROPERTY → helpers.EffectsList.ImpactNames.impactNPC_PC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames — DECLARES_PROPERTY → helpers.EffectsList.ImpactNames.impactPC_NPC (Runtime property descriptor)
- helpers.EffectsList.ImpactNames — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.KeyPoint — DECLARES_METHOD → helpers.EffectsList.KeyPoint._asdict (Runtime class dictionary)
- helpers.EffectsList.KeyPoint — DECLARES_METHOD → helpers.EffectsList.KeyPoint._make (Runtime class dictionary)
- helpers.EffectsList.KeyPoint — DECLARES_METHOD → helpers.EffectsList.KeyPoint._replace (Runtime class dictionary)
- helpers.EffectsList.KeyPoint — DECLARES_PROPERTY → helpers.EffectsList.KeyPoint.name (Runtime property descriptor)
- helpers.EffectsList.KeyPoint — DECLARES_PROPERTY → helpers.EffectsList.KeyPoint.time (Runtime property descriptor)
- helpers.EffectsList.KeyPoint — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.clear (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.destroy (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.enablePixie (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.force (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.onLoad (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.scale (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.stopEmission (Runtime class dictionary)
- helpers.EffectsList.PixieBG — DECLARES_METHOD → helpers.EffectsList.PixieBG.stopLoading (Runtime class dictionary)
- helpers.EffectsList.PixieBG — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.RespawnDestroyEffect — DECLARES_METHOD → helpers.EffectsList.RespawnDestroyEffect._RespawnDestroyEffect__playDestroyEffect (Runtime class dictionary)
- helpers.EffectsList.RespawnDestroyEffect — DECLARES_METHOD → helpers.EffectsList.RespawnDestroyEffect.play (Runtime class dictionary)
- helpers.EffectsList.RespawnDestroyEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.EffectsList.SoundStartParam — DECLARES_METHOD → helpers.EffectsList.SoundStartParam._asdict (Runtime class dictionary)
- helpers.EffectsList.SoundStartParam — DECLARES_METHOD → helpers.EffectsList.SoundStartParam._make (Runtime class dictionary)
- helpers.EffectsList.SoundStartParam — DECLARES_METHOD → helpers.EffectsList.SoundStartParam._replace (Runtime class dictionary)
- helpers.EffectsList.SoundStartParam — DECLARES_PROPERTY → helpers.EffectsList.SoundStartParam.name (Runtime property descriptor)
- helpers.EffectsList.SoundStartParam — DECLARES_PROPERTY → helpers.EffectsList.SoundStartParam.value (Runtime property descriptor)
- helpers.EffectsList.SoundStartParam — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.EffectsList.SpecialKeyPointNames — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._AnimationEffectDesc — DECLARES_METHOD → helpers.EffectsList._AnimationEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._AnimationEffectDesc — DECLARES_METHOD → helpers.EffectsList._AnimationEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._AnimationEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._AutoShootTracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._AutoShootTracerSoundEffectDesc._canCreateSoundObject (Runtime class dictionary)
- helpers.EffectsList._AutoShootTracerSoundEffectDesc — INHERITS → helpers.EffectsList._TracerSoundEffectDesc (Runtime class __bases__)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent._getName (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent._isPlayer (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent._makeElem (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent._register (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent.delete (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent.prerequisites (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — DECLARES_METHOD → helpers.EffectsList._BaseSoundEvent.reattach (Runtime class dictionary)
- helpers.EffectsList._BaseSoundEvent — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._CollisionDamageSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._CollisionDamageSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._CollisionDamageSoundEffectDesc — INHERITS → helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._CollisionSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._CollisionSoundEffectDesc._CollisionSoundEffectDesc__parceNames (Runtime class dictionary)
- helpers.EffectsList._CollisionSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._CollisionSoundEffectDesc._getName (Runtime class dictionary)
- helpers.EffectsList._CollisionSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._CollisionSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._CollisionSoundEffectDesc — INHERITS → helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._DecalEffectDesc — DECLARES_METHOD → helpers.EffectsList._DecalEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._DecalEffectDesc — DECLARES_METHOD → helpers.EffectsList._DecalEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._DecalEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._DestructionSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._DestructionSoundEffectDesc._DestructionSoundEffectDesc__readParameters (Runtime class dictionary)
- helpers.EffectsList._DestructionSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._DestructionSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._DestructionSoundEffectDesc — INHERITS → helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._EffectDesc — DECLARES_METHOD → helpers.EffectsList._EffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._EffectDesc — DECLARES_METHOD → helpers.EffectsList._EffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._EffectDesc — DECLARES_METHOD → helpers.EffectsList._EffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._EffectDesc — DECLARES_METHOD → helpers.EffectsList._EffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._EffectDesc — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._FlashBangEffectDesc — DECLARES_METHOD → helpers.EffectsList._FlashBangEffectDesc._FlashBangEffectDesc__removeMe (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc — DECLARES_METHOD → helpers.EffectsList._FlashBangEffectDesc._isMarkedForPlay (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc — DECLARES_METHOD → helpers.EffectsList._FlashBangEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc — DECLARES_METHOD → helpers.EffectsList._FlashBangEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc — DECLARES_METHOD → helpers.EffectsList._FlashBangEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._FlashBangEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._FriendlyFlashBangEffectDesc — DECLARES_METHOD → helpers.EffectsList._FriendlyFlashBangEffectDesc._isMarkedForPlay (Runtime class dictionary)
- helpers.EffectsList._FriendlyFlashBangEffectDesc — INHERITS → helpers.EffectsList._FlashBangEffectDesc (Runtime class __bases__)
- helpers.EffectsList._LifetimeSoundEffectDesc — INHERITS → helpers.EffectsList._DestructionSoundEffectDesc (Runtime class __bases__)
- helpers.EffectsList._LightEffectDesc — DECLARES_METHOD → helpers.EffectsList._LightEffectDesc._callbackCreate (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc — DECLARES_METHOD → helpers.EffectsList._LightEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc — DECLARES_METHOD → helpers.EffectsList._LightEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc — DECLARES_METHOD → helpers.EffectsList._LightEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._LightEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._ModelEffectDesc — DECLARES_METHOD → helpers.EffectsList._ModelEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc — DECLARES_METHOD → helpers.EffectsList._ModelEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc — DECLARES_METHOD → helpers.EffectsList._ModelEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc — DECLARES_METHOD → helpers.EffectsList._ModelEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._ModelEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._NodeSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._NodeSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._NodeSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._NodeSoundEffectDesc.nextUniqueID (Runtime class dictionary)
- helpers.EffectsList._NodeSoundEffectDesc — INHERITS → helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._NodeWithLocal — DECLARES_METHOD → helpers.EffectsList._NodeWithLocal.attach (Runtime class dictionary)
- helpers.EffectsList._NodeWithLocal — DECLARES_PROPERTY → helpers.EffectsList._NodeWithLocal.actualNode (Runtime property descriptor)
- helpers.EffectsList._NodeWithLocal — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._PixieEffectDesc — DECLARES_METHOD → helpers.EffectsList._PixieEffectDesc._callbackAfterLoading (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc — DECLARES_METHOD → helpers.EffectsList._PixieEffectDesc._callbackCreate (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc — DECLARES_METHOD → helpers.EffectsList._PixieEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc — DECLARES_METHOD → helpers.EffectsList._PixieEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc — DECLARES_METHOD → helpers.EffectsList._PixieEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc — DECLARES_METHOD → helpers.EffectsList._PixieEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._PixieEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._PostProcessEffectDesc — DECLARES_METHOD → helpers.EffectsList._PostProcessEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._PostProcessEffectDesc — DECLARES_METHOD → helpers.EffectsList._PostProcessEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._PostProcessEffectDesc — DECLARES_METHOD → helpers.EffectsList._PostProcessEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._PostProcessEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._ShockWaveEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._ShotSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._ShotSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._ShotSoundEffectDesc — INHERITS → helpers.EffectsList._BaseSoundEvent (Runtime class __bases__)
- helpers.EffectsList._SoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._SoundEffectDesc._SoundEffectDesc__setFriendlyFireRTPC (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._SoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._SoundEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._SoundEffectDesc.prerequisites (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._SoundEffectDesc.reattach (Runtime class dictionary)
- helpers.EffectsList._SoundEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._StopEmissionEffectDesc — DECLARES_METHOD → helpers.EffectsList._StopEmissionEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._StopEmissionEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList._TracerDelaySoundState — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._TracerDelaySound — DECLARES_METHOD → helpers.EffectsList._TracerDelaySound._TracerDelaySound__getSoundName (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound — DECLARES_METHOD → helpers.EffectsList._TracerDelaySound._TracerDelaySound__needPlay (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound — DECLARES_METHOD → helpers.EffectsList._TracerDelaySound._TracerDelaySound__playSound (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound — DECLARES_METHOD → helpers.EffectsList._TracerDelaySound.create (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound — DECLARES_METHOD → helpers.EffectsList._TracerDelaySound.delete (Runtime class dictionary)
- helpers.EffectsList._TracerDelaySound — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList._TracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._TracerSoundEffectDesc._canCreateSoundObject (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._TracerSoundEffectDesc._getName (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._TracerSoundEffectDesc._isPlayer (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._TracerSoundEffectDesc._register (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._TracerSoundEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc — DECLARES_METHOD → helpers.EffectsList._TracerSoundEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._TracerSoundEffectDesc — INHERITS → helpers.EffectsList._NodeSoundEffectDesc (Runtime class __bases__)
- helpers.EffectsList._VisibilityEffectDesc — DECLARES_METHOD → helpers.EffectsList._VisibilityEffectDesc.create (Runtime class dictionary)
- helpers.EffectsList._VisibilityEffectDesc — DECLARES_METHOD → helpers.EffectsList._VisibilityEffectDesc.delete (Runtime class dictionary)
- helpers.EffectsList._VisibilityEffectDesc — INHERITS → helpers.EffectsList._EffectDesc (Runtime class __bases__)
- helpers.EffectsList.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EffectsList — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.EffectsList — IMPORTS → AnimationSequence (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → Math (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → SoundGroups (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → WWISE (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → helpers (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → helpers.DecalMap (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → helpers.dependency (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → logging (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → material_kinds (Runtime module namespace reference)
- helpers.EffectsList — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:17Z | runtime_introspection | Read-only REPL inventory: 260 symbols and 248 relationships.
