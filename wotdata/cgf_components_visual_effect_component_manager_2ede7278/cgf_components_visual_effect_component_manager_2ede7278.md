# cgf_components.visual_effect_component_manager runtime API

- Module: cgf_components.visual_effect_component_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:29Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### cgf_components.visual_effect_component_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CONTOUR", 
    "DamageFromShotDecoder", 
    "GenericComponents", 
    "HighlightComponent", 
    "INVALID_EFFECT_INDEX", 
    "ISettingsCore", 
    "ImpactZoneComponent", 
    "KillCamVisualEffectComponentSystem", 
    "TankPartIndexes", 
    "Triggers", 
    "absolute_import", 
    "dependency", 
    "vehicles"
  ]
}

### cgf_components.visual_effect_component_manager.CONTOUR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONTOUR_IMPENETRABLE_ZONE", 
    "CONTOUR_PENETRABLE_ZONE", 
    "ENHANCED_CONTOUR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.DamageFromShotDecoder"
}

### cgf_components.visual_effect_component_manager.HighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "color", 
    "colorIndex", 
    "domain", 
    "drawerMode", 
    "editorTitle", 
    "group", 
    "groupName", 
    "overridenHighlightModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.visual_effect_component_manager.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgf_components.visual_effect_component_manager.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.visual_effect_component_manager.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.ISettingsCore"
}

### cgf_components.visual_effect_component_manager.ImpactZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HighlightActivated", 
    "HighlightDeactivated", 
    "ImpactZoneActivated", 
    "ModelAccess", 
    "Reactions", 
    "_KillCamVisualEffectComponentSystem__settingsCore", 
    "_KillCamVisualEffectComponentSystem__triggerReaction", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem"
}

### cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem"
}

### cgf_components.visual_effect_component_manager.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### cgf_components.visual_effect_component_manager.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.visual_effect_component_manager.TankPartIndexes"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.visual_effect_component_manager.CONTOUR — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — DECLARES_METHOD → cgf_components.visual_effect_component_manager.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.HighlightComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.applySetting (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.applySettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.applyStorages (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.clear (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.clearStorages (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.confirmChanges (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.fini (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.getApplyMethod (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.getSetting (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.init (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.isSettingChanged (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.packSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.previewSetting (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.revertSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_METHOD → cgf_components.visual_effect_component_manager.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.visual_effect_component_manager.ISettingsCore.interfaceScale (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.visual_effect_component_manager.ISettingsCore.isReady (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.visual_effect_component_manager.ISettingsCore.options (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.visual_effect_component_manager.ISettingsCore.serverSettings (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore — DECLARES_PROPERTY → cgf_components.visual_effect_component_manager.ISettingsCore.storages (Runtime property descriptor)
- cgf_components.visual_effect_component_manager.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.ImpactZoneComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem — DECLARES_METHOD → cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem._KillCamVisualEffectComponentSystem__triggerReaction (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem — DECLARES_METHOD → cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem.update (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.KillCamVisualEffectComponentSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.visual_effect_component_manager.TankPartIndexes — DECLARES_METHOD → cgf_components.visual_effect_component_manager.TankPartIndexes.getName (Runtime class dictionary)
- cgf_components.visual_effect_component_manager.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.visual_effect_component_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager — IMPORTS → GenericComponents (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager — IMPORTS → Triggers (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- cgf_components.visual_effect_component_manager — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:29Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 48 relationships.
