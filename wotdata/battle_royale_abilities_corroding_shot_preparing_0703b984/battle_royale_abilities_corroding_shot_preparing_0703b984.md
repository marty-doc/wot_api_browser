# battle_royale.abilities.corroding_shot_preparing runtime API

- Module: battle_royale.abilities.corroding_shot_preparing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:49Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### battle_royale.abilities.corroding_shot_preparing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "CorrodingShotPreparingComponent", 
    "CorrodingShotPreparingNodeComponent", 
    "CorrodingShotPreparingSystem", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "UpgradeInProgressComponent", 
    "VehicleCorrodingShotPreparingComponent", 
    "_GUN_EFFECT_OFFSET", 
    "_GUN_LENGTH_RANGES", 
    "absolute_import", 
    "dependency", 
    "getEffectSuffixForGunLength", 
    "loadAppearancePrefab", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingNodeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPathTemplate", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleUpgradeDeactivated", 
    "Reactions", 
    "VehicleShotActivated", 
    "VehicleShotDeactivated", 
    "_CorrodingShotPreparingSystem__guiSessionProvider", 
    "_CorrodingShotPreparingSystem__launch", 
    "_CorrodingShotPreparingSystem__setupVFX", 
    "inBattleUpgradeCompleted", 
    "stopVisualizeAbility", 
    "update", 
    "visualizeAbility"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX

- Kind: method
- Signature: (self, nodeGO, vehicle, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.stopVisualizeAbility

- Kind: method
- Signature: (self, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.visualizeAbility

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider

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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.corroding_shot_preparing.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.UpgradeInProgressComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.VehicleCorrodingShotPreparingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EQUIPMENT_NAME"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.getEffectSuffixForGunLength

- Kind: function
- Signature: (rangeMap, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.abilities.corroding_shot_preparing.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.abilities.corroding_shot_preparing.registerComponent

- Kind: function
- Signature: (cls)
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

- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingNodeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.stopVisualizeAbility (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.update (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.visualizeAbility (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.UpgradeInProgressComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.VehicleCorrodingShotPreparingComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 60 relationships.
