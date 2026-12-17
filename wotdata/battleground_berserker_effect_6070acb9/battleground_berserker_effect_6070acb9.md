# battleground.berserker_effect runtime API

- Module: battleground.berserker_effect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:36Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### battleground.berserker_effect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AnimationSequence", 
    "AvatarRelatedComponent", 
    "BattleRoyaleEquipments", 
    "BerserkerEffectComponent", 
    "BerserkerEffectObjectsSystem", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentController", 
    "ComponentDescriptorTyped", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "Loader", 
    "Math", 
    "ResMgr", 
    "SequenceComponent", 
    "TankPartIndexes", 
    "_BerserkerEffectObject", 
    "_TransformationParser", 
    "_VehicleHullEffect", 
    "_VehicleNodeEffect", 
    "_VehicleTurretEffect", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "loadComponentSystem", 
    "logging", 
    "math_utils", 
    "newFakeModel", 
    "viewvalues"
  ]
}

### battleground.berserker_effect.AvatarRelatedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

### battleground.berserker_effect.AvatarRelatedComponent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.AvatarRelatedComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.AvatarRelatedComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.AvatarRelatedComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.AvatarRelatedComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.AvatarRelatedComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.berserker_effect.BerserkerEffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BerserkerEffectComponent__APPEARANCE_COMPONENT_NAME", 
    "_BerserkerEffectComponent__addEffect", 
    "_BerserkerEffectComponent__destroyEffect", 
    "_BerserkerEffectComponent__dynObjectsCache", 
    "_BerserkerEffectComponent__getLoaders", 
    "_BerserkerEffectComponent__onEffectLoaded", 
    "_BerserkerEffectComponent__onEquipmentComponentUpdated", 
    "_BerserkerEffectComponent__onVehicleUpgradeFinished", 
    "_BerserkerEffectComponent__onVehicleUpgradeStarted", 
    "_BerserkerEffectComponent__sessionProvider", 
    "_initialize", 
    "deactivate"
  ], 
  "bases": [
    "battleground.components.AvatarRelatedComponent"
  ]
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__addEffect

- Kind: method
- Signature: (self, vehicleId, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "endTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded

- Kind: method
- Signature: (self, effObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted

- Kind: method
- Signature: (self, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.BerserkerEffectObjectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "Activate", 
    "Deactivate", 
    "Iterate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battleground.berserker_effect.BerserkerEffectObjectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.BerserkerEffectObjectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "activate", 
    "addComponent", 
    "deactivate", 
    "destroy", 
    "registerComponent", 
    "removeComponent", 
    "reset", 
    "touchDescriptor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.berserker_effect.ComponentController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.addComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.removeComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentController.touchDescriptor

- Kind: method
- Signature: (self, descriptorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.ComponentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptorName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/components_base/component_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.ComponentDescriptorTyped

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "components_base.component_descriptor.ComponentDescriptor"
  ]
}

### battleground.berserker_effect.IBattleDynamicObjectsCache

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

### battleground.berserker_effect.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache", 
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

### battleground.berserker_effect.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache", 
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

### battleground.berserker_effect.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache", 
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

### battleground.berserker_effect.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleDynamicObjectsCache", 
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

### battleground.berserker_effect.IBattleSessionProvider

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

### battleground.berserker_effect.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

### battleground.berserker_effect.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

### battleground.berserker_effect.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

### battleground.berserker_effect.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

### battleground.berserker_effect.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

### battleground.berserker_effect.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider"
}

### battleground.berserker_effect.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.IBattleSessionProvider", 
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

### battleground.berserker_effect.Loader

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

### battleground.berserker_effect.SequenceComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_SequenceComponent__startUnchecked", 
    "_SequenceComponent__stopUnchecked", 
    "bindAsTerrainEffect", 
    "bindToCompound", 
    "bindToModel", 
    "createTerrainEffect", 
    "deactivate", 
    "destroy", 
    "disable", 
    "enable", 
    "sequenceAnimator", 
    "setTrigger", 
    "start", 
    "stop", 
    "unbind"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.berserker_effect.SequenceComponent._SequenceComponent__startUnchecked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent._SequenceComponent__stopUnchecked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.bindAsTerrainEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "spaceId", 
      "scale", 
      "loopCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.bindToCompound

- Kind: method
- Signature: (self, compound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compound"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.bindToModel

- Kind: method
- Signature: (self, model, spaceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "spaceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.createTerrainEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "scale", 
      "loopCount", 
      "rotation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "1", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.sequenceAnimator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect.SequenceComponent"
}

### battleground.berserker_effect.SequenceComponent.setTrigger

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.SequenceComponent.unbind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.SequenceComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/components.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.berserker_effect.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect.TankPartIndexes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._BerserkerEffectObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BerserkerEffectObject__finish", 
    "activate", 
    "deactivate", 
    "destroy", 
    "endTime", 
    "hullEffectPlayer", 
    "tick", 
    "turretEffectPlayer", 
    "vehicleId"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

### battleground.berserker_effect._BerserkerEffectObject._BerserkerEffectObject__finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._BerserkerEffectObject.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._BerserkerEffectObject.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._BerserkerEffectObject.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._BerserkerEffectObject.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

### battleground.berserker_effect._BerserkerEffectObject.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._BerserkerEffectObject.vehicleId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect._BerserkerEffectObject"
}

### battleground.berserker_effect._TransformationParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TransformationParser__DEFAULT_SECTION", 
    "_TransformationParser__dynObjectsCache", 
    "_TransformationParser__sessionProvider", 
    "_TransformationParser__vehicleTransformations", 
    "getTransform", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.berserker_effect._TransformationParser.getTransform

- Kind: method
- Signature: (cls, vehName, vehPartName, moduleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._TransformationParser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "vehName", 
      "vehPartName", 
      "moduleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._TransformationParser.parse

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._TransformationParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleHullEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TANK_PART_INDEX", 
    "_getModuleName"
  ], 
  "bases": [
    "battleground.berserker_effect._VehicleNodeEffect"
  ]
}

### battleground.berserker_effect._VehicleHullEffect._getModuleName

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleHullEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleNodeEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TANK_PART_INDEX", 
    "_VehicleNodeEffect__getTransform", 
    "_getModuleName", 
    "activate", 
    "deactivate", 
    "finished", 
    "setVehicleId"
  ], 
  "bases": [
    "battleground.components.SequenceComponent"
  ]
}

### battleground.berserker_effect._VehicleNodeEffect._VehicleNodeEffect__getTransform

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleNodeEffect._getModuleName

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleNodeEffect.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleNodeEffect.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleNodeEffect.finished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect"
}

### battleground.berserker_effect._VehicleNodeEffect.setVehicleId

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleNodeEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._VehicleTurretEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TANK_PART_INDEX", 
    "_getModuleName"
  ], 
  "bases": [
    "battleground.berserker_effect._VehicleNodeEffect"
  ]
}

### battleground.berserker_effect._VehicleTurretEffect._getModuleName

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.berserker_effect._VehicleTurretEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/battleground/berserker_effect.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect._logger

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

### battleground.berserker_effect.loadComponentSystem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "componentSystem", 
      "callback", 
      "resourceMapping", 
      "forceForegroundLoad"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/battleground/component_loading.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.newFakeModel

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.berserker_effect.viewvalues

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
    "first_line": 296, 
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

- battleground.berserker_effect.AvatarRelatedComponent — DECLARES_METHOD → battleground.berserker_effect.AvatarRelatedComponent._initialize (Runtime class dictionary)
- battleground.berserker_effect.AvatarRelatedComponent — DECLARES_METHOD → battleground.berserker_effect.AvatarRelatedComponent.activate (Runtime class dictionary)
- battleground.berserker_effect.AvatarRelatedComponent — DECLARES_METHOD → battleground.berserker_effect.AvatarRelatedComponent.deactivate (Runtime class dictionary)
- battleground.berserker_effect.AvatarRelatedComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- battleground.berserker_effect.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__addEffect (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__destroyEffect (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__getLoaders (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEffectLoaded (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onEquipmentComponentUpdated (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeFinished (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._BerserkerEffectComponent__onVehicleUpgradeStarted (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent._initialize (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectComponent.deactivate (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectComponent — INHERITS → battleground.components.AvatarRelatedComponent (Runtime class __bases__)
- battleground.berserker_effect.BerserkerEffectObjectsSystem — DECLARES_METHOD → battleground.berserker_effect.BerserkerEffectObjectsSystem.update (Runtime class dictionary)
- battleground.berserker_effect.BerserkerEffectObjectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.activate (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.addComponent (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.deactivate (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.destroy (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.registerComponent (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.removeComponent (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.reset (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — DECLARES_METHOD → battleground.berserker_effect.ComponentController.touchDescriptor (Runtime class dictionary)
- battleground.berserker_effect.ComponentController — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.ComponentDescriptorTyped — INHERITS → components_base.component_descriptor.ComponentDescriptor (Runtime class __bases__)
- battleground.berserker_effect.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.berserker_effect.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.berserker_effect.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.berserker_effect.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.berserker_effect.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.berserker_effect.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_METHOD → battleground.berserker_effect.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_PROPERTY → battleground.berserker_effect.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_PROPERTY → battleground.berserker_effect.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_PROPERTY → battleground.berserker_effect.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_PROPERTY → battleground.berserker_effect.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_PROPERTY → battleground.berserker_effect.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider — DECLARES_PROPERTY → battleground.berserker_effect.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.berserker_effect.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.Loader — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent._SequenceComponent__startUnchecked (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent._SequenceComponent__stopUnchecked (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.bindAsTerrainEffect (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.bindToCompound (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.bindToModel (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.createTerrainEffect (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.deactivate (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.destroy (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.disable (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.enable (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.setTrigger (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.start (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.stop (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_METHOD → battleground.berserker_effect.SequenceComponent.unbind (Runtime class dictionary)
- battleground.berserker_effect.SequenceComponent — DECLARES_PROPERTY → battleground.berserker_effect.SequenceComponent.sequenceAnimator (Runtime property descriptor)
- battleground.berserker_effect.SequenceComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.berserker_effect.TankPartIndexes — DECLARES_METHOD → battleground.berserker_effect.TankPartIndexes.getName (Runtime class dictionary)
- battleground.berserker_effect.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_METHOD → battleground.berserker_effect._BerserkerEffectObject._BerserkerEffectObject__finish (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_METHOD → battleground.berserker_effect._BerserkerEffectObject.activate (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_METHOD → battleground.berserker_effect._BerserkerEffectObject.deactivate (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_METHOD → battleground.berserker_effect._BerserkerEffectObject.destroy (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_METHOD → battleground.berserker_effect._BerserkerEffectObject.tick (Runtime class dictionary)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_PROPERTY → battleground.berserker_effect._BerserkerEffectObject.endTime (Runtime property descriptor)
- battleground.berserker_effect._BerserkerEffectObject — DECLARES_PROPERTY → battleground.berserker_effect._BerserkerEffectObject.vehicleId (Runtime property descriptor)
- battleground.berserker_effect._BerserkerEffectObject — INHERITS → components_base.component_controller.ComponentController (Runtime class __bases__)
- battleground.berserker_effect._TransformationParser — DECLARES_METHOD → battleground.berserker_effect._TransformationParser.getTransform (Runtime class dictionary)
- battleground.berserker_effect._TransformationParser — DECLARES_METHOD → battleground.berserker_effect._TransformationParser.parse (Runtime class dictionary)
- battleground.berserker_effect._TransformationParser — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.berserker_effect._VehicleHullEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleHullEffect._getModuleName (Runtime class dictionary)
- battleground.berserker_effect._VehicleHullEffect — INHERITS → battleground.berserker_effect._VehicleNodeEffect (Runtime class __bases__)
- battleground.berserker_effect._VehicleNodeEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleNodeEffect._VehicleNodeEffect__getTransform (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleNodeEffect._getModuleName (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleNodeEffect.activate (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleNodeEffect.deactivate (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleNodeEffect.setVehicleId (Runtime class dictionary)
- battleground.berserker_effect._VehicleNodeEffect — DECLARES_PROPERTY → battleground.berserker_effect._VehicleNodeEffect.finished (Runtime property descriptor)
- battleground.berserker_effect._VehicleNodeEffect — INHERITS → battleground.components.SequenceComponent (Runtime class __bases__)
- battleground.berserker_effect._VehicleTurretEffect — DECLARES_METHOD → battleground.berserker_effect._VehicleTurretEffect._getModuleName (Runtime class dictionary)
- battleground.berserker_effect._VehicleTurretEffect — INHERITS → battleground.berserker_effect._VehicleNodeEffect (Runtime class __bases__)
- battleground.berserker_effect — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.berserker_effect — IMPORTS → AnimationSequence (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → CGF (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → Math (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → ResMgr (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → helpers.CallbackDelayer (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → logging (Runtime module namespace reference)
- battleground.berserker_effect — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:36Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 119 relationships.
