# grinch.cgf.ui_veh_status_effects runtime API

- Module: grinch.cgf.ui_veh_status_effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:30Z
- Symbols: 242
- Resources: 0

## Runtime symbols

### grinch.cgf.ui_veh_status_effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DART_EXPIRABLE", 
    "ExpirableBase", 
    "ExpirableChasedByMissile", 
    "ExpirableGrinchFrost", 
    "ExpirableGrinchGlue", 
    "ExpirableGrinchSonarMarked", 
    "ExpirableGrinchSonarRevealed", 
    "ExpirableHealingInterrupted", 
    "FREEZER_EXPIRABLE", 
    "GRINCH_STATE_TO_VIEW_STATE_ID", 
    "GameObject", 
    "GrinchDynComponentTrackerSystem", 
    "GrinchHudChasedByMissileVehicleStatusEffectSystem", 
    "GrinchHudGrinchHealingInterruptedStatusEffectSystem", 
    "GrinchVehicleStatusEffectSystem", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "SONAR_EXPIRABLE", 
    "TYPE_CHECKING", 
    "Vehicle", 
    "_logger", 
    "_setupExpirableCmp", 
    "absolute_import", 
    "battle_constants", 
    "dependency", 
    "getVehicleFromGO", 
    "grinch_battle_constants", 
    "logging", 
    "sound_helpers"
  ]
}

### grinch.cgf.ui_veh_status_effects.DART_EXPIRABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.ui_veh_status_effects.ExpirableBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "dynComponentName", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.ui_veh_status_effects.ExpirableChasedByMissile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchFrost

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchGlue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarMarked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarRevealed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.ui_veh_status_effects.ExpirableHealingInterrupted

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "currentEndTime", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.ui_veh_status_effects.FREEZER_EXPIRABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.ui_veh_status_effects.GameObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "INVALID_GAME_OBJECT", 
    "activate", 
    "assignComponent", 
    "componentNames", 
    "deactivate", 
    "destroy", 
    "findRead", 
    "findWrite", 
    "hasComponent", 
    "id", 
    "index", 
    "isActive", 
    "isStatic", 
    "name", 
    "removeComponent", 
    "spaceID", 
    "uuid", 
    "valid", 
    "version"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### grinch.cgf.ui_veh_status_effects.GameObject.INVALID_GAME_OBJECT

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.activate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

activate(self: CGF.GameObject) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.assignComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

assignComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.componentNames

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

componentNames(self: CGF.GameObject) -> BW::ScriptList


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.deactivate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deactivate(self: CGF.GameObject) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: CGF.GameObject) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.findRead

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findRead(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.findWrite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

findWrite(self: CGF.GameObject, arg0: BW::ScriptObject) -> BW::ScriptObject


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.hasComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

hasComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.isStatic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.removeComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeComponent(self: CGF.GameObject, arg0: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.uuid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.valid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GameObject.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.GameObject"
}

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "FrostCreated", 
    "FrostIterate", 
    "GlueCreated", 
    "GlueIterate", 
    "HealingInterruptedCreated", 
    "HealingInterruptedIterate", 
    "Reactions", 
    "RevealCreated", 
    "RevealIterate", 
    "SonarCreated", 
    "SonarIterate", 
    "_onUpdate", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem._onUpdate

- Kind: method
- Signature: (self, go, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "Reset", 
    "_GRINCH_INCOMING_GUIDED_MISSILE_SOUND", 
    "_VIEW_STATE_ID", 
    "_guiSessionProvider", 
    "_hideStatusEffect", 
    "_isPlayerVehicle", 
    "_onMissileActivated", 
    "_onMissileRemoved", 
    "_onVehicleKilled", 
    "_resetIncomingMissiles", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._hideStatusEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._isPlayerVehicle

- Kind: method
- Signature: (vehicle, playerAvatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileActivated

- Kind: method
- Signature: (self, expirableGO, playerAvatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileRemoved

- Kind: method
- Signature: (self, expirableGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onVehicleKilled

- Kind: method
- Signature: (self, victimID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._resetIncomingMissiles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Activated", 
    "Iterate", 
    "Reactions", 
    "Removed", 
    "_VIEW_STATE_ID", 
    "_guiSessionProvider", 
    "_updateHealingInterrupt", 
    "commonUpdate", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem._updateHealingInterrupt

- Kind: method
- Signature: (self, expirable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CreatedFrost", 
    "CreatedGlue", 
    "CreatedSonar", 
    "IterateFrost", 
    "IterateGlue", 
    "IterateSonar", 
    "Reactions", 
    "RemovedFrost", 
    "RemovedGlue", 
    "RemovedSonar", 
    "_checkAndShowStatusEffect", 
    "_onRemoveComponent", 
    "_setupAndShowStatusEffect", 
    "_showStatusEffect", 
    "commonUpdate", 
    "guiSessionProvider", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._checkAndShowStatusEffect

- Kind: method
- Signature: (self, expirable, playerAvatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._onRemoveComponent

- Kind: method
- Signature: (self, expirable, playerAvatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._setupAndShowStatusEffect

- Kind: method
- Signature: (self, vehicleGO, expirable, playerAvatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._showStatusEffect

- Kind: method
- Signature: (self, expirable, status, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider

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

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.IBattleSessionProvider"
}

### grinch.cgf.ui_veh_status_effects.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.ui_veh_status_effects.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.ui_veh_status_effects.SONAR_EXPIRABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.ui_veh_status_effects.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.ui_veh_status_effects.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 154, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.ui_veh_status_effects.Vehicle"
}

### grinch.cgf.ui_veh_status_effects._logger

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

### grinch.cgf.ui_veh_status_effects._setupExpirableCmp

- Kind: function
- Signature: (expirableCmp, expirableGO, spaceID, playerAvatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.ui_veh_status_effects.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.cgf.ui_veh_status_effects.ExpirableBase — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableChasedByMissile — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchFrost — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchGlue — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarMarked — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableGrinchSonarRevealed — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.ExpirableHealingInterrupted — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.activate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.assignComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.componentNames (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.deactivate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.destroy (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.findRead (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.findWrite (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.hasComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GameObject.removeComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.INVALID_GAME_OBJECT (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.id (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.index (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.isActive (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.isStatic (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.name (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.spaceID (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.uuid (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.valid (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.GameObject.version (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.GameObject — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem._onUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchDynComponentTrackerSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._hideStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._isPlayerVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileActivated (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onMissileRemoved (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._onVehicleKilled (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem._resetIncomingMissiles (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingLoaded (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.onMappingUnloaded (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem.update (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudChasedByMissileVehicleStatusEffectSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem._updateHealingInterrupt (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchHudGrinchHealingInterruptedStatusEffectSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._checkAndShowStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._onRemoveComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._setupAndShowStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem._showStatusEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.commonUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem.periodUpdate (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.GrinchVehicleStatusEffectSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.addCameraCollider (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.addModel (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.collideSegmentExt (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.delModel (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.drawEdge (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getAimParams (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getBounds (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getDescr (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getExtraHitPoint (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getGunBurstParams (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getMasterVehID (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getMatinfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getOptionalDevices (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getServerGunAngles (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getSpeed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getStunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.getVseContextInstance (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.isAlive (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.isOnFire (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onArenaDestroyed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onDestroy (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onEnterWorld (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onExtraHitted (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onHealthChanged (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onLeaveWorld (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onPushed (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onStaticCollision (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.onVehiclePickup (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.refreshNationalVoice (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.reload (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.removeCameraCollider (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.removeEdge (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.resetProperties (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.respawnVehicle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_burnoutLevel (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_damageStickers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_disabledSwitches (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_dotEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_engineMode (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_enhancements (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_health (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_isCrewActive (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_isHidden (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_isStrafing (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_perks (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_publicInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_remoteCamera (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_setups (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_setupsIndexes (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_siegeState (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_steeringAngles (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_stunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_vehPostProgression (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsScroll (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.set_wheelsState (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.show (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showDamageFromShot (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showRammingEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showShooting (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showSplashHitEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.startGUIVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.startVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.stopGUIVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.stopVisual (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.turnoffThrottle (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.updateLaserSight (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.updateStunInfo (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_METHOD → grinch.cgf.ui_veh_status_effects.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.activeGunIndexes (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.battleModifiers (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.dualGunIndex (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.events (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.hasMovingFlags (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.hasSpeedometer (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isEnteringWorld (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isMainMultiGun (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isPlayerTeam (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isScout (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetached (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.isWheeledTech (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.label (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.maxHealth (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.speedInfo (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.twinGunIndexes (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.typeCompDescr (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — DECLARES_PROPERTY → grinch.cgf.ui_veh_status_effects.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- grinch.cgf.ui_veh_status_effects.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- grinch.cgf.ui_veh_status_effects — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.cgf.ui_veh_status_effects — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects — IMPORTS → grinch.cgf.sound_helpers (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects — IMPORTS → grinch.gui.battle_control.grinch_battle_constants (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects — IMPORTS → gui.battle_control.battle_constants (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.cgf.ui_veh_status_effects — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:54Z | runtime_introspection | Read-only REPL inventory: 242 symbols and 242 relationships.
