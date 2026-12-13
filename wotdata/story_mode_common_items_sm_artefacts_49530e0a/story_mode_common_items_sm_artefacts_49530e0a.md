# story_mode_common.items.sm_artefacts runtime API

- Module: story_mode_common.items.sm_artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:47Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### story_mode_common.items.sm_artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AOENavmeshEquipment", 
    "ArcadeEquipmentConfigReader", 
    "AreaMarkerConfigReader", 
    "AreaOfEffectEquipment", 
    "BaseAbilityEquipment", 
    "DistractionAbilityEquipment", 
    "Equipment", 
    "NavmeshSettingsReader", 
    "ReconAbilityEquipment", 
    "SPGZoneEquipment", 
    "SoftException", 
    "TooltipConfigReader", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "typing"
  ]
}

### story_mode_common.items.sm_artefacts.AOENavmeshEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "navmeshGirth", 
    "navmeshHeightTolerance"
  ], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment", 
    "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
  ]
}

### story_mode_common.items.sm_artefacts.AOENavmeshEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.AOENavmeshEquipment"
}

### story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SHARED_ARCADE_SLOTS", 
    "initArcadeInformation", 
    "readArcadeInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader"
}

### story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader"
}

### story_mode_common.items.sm_artefacts.AreaMarkerConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_MARKER_SLOTS_", 
    "initMarkerInformation", 
    "readMarkerConfig"
  ], 
  "bases": [
    "items.artefacts.BaseMarkerConfigReader"
  ]
}

### story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.initMarkerInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaMarkerConfigReader"
}

### story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.readMarkerConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaMarkerConfigReader"
}

### story_mode_common.items.sm_artefacts.AreaOfEffectEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_readActionConfig", 
    "_readConfig", 
    "actionsConfig", 
    "applyRadiusVisible", 
    "areaAccurateCollision", 
    "areaColor", 
    "areaColorBlind", 
    "areaLength", 
    "areaRadius", 
    "areaShow", 
    "areaUsedPrefab", 
    "areaVisibleToEnemies", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "attackerType", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "duration", 
    "effects", 
    "explodeDestructible", 
    "lifetime", 
    "longDescription", 
    "longFilterAlert", 
    "markers", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "prepareTime", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "shotEffect", 
    "shotSoundPreDelay", 
    "shotsNumber", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.EffectsConfigReader", 
    "items.artefacts.MarkersConfigReader"
  ]
}

### story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readActionConfig

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaOfEffectEquipment"
}

### story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.AreaOfEffectEquipment"
}

### story_mode_common.items.sm_artefacts.BaseAbilityEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_readConfig", 
    "_readPointList", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaUsedPrefab", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "cooldownTime", 
    "detectFromVehicle", 
    "directVisionRadius", 
    "heightAboveBase", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "navmeshGirth", 
    "navmeshHeightTolerance", 
    "observationPoints", 
    "prepareTime", 
    "respawnTime", 
    "shortDescription", 
    "tooltipIdentifiers", 
    "unspotDelay", 
    "visionMinRadius"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.AreaMarkerConfigReader", 
    "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
  ]
}

### story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
}

### story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readPointList

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
}

### story_mode_common.items.sm_artefacts.DistractionAbilityEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
  ]
}

### story_mode_common.items.sm_artefacts.DistractionAbilityEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.DistractionAbilityEquipment"
}

### story_mode_common.items.sm_artefacts.Equipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_readBasicConfig", 
    "checkCompatibilityWithActiveEquipment", 
    "checkCompatibilityWithEquipment", 
    "clientSelector", 
    "cooldownSeconds", 
    "doesDependOnOptionalDevice", 
    "equipmentType", 
    "extraName", 
    "messagePostfix", 
    "offload", 
    "ownerPrefab", 
    "playerMessagesKey", 
    "repeatedStunDurationFactor", 
    "reuseCount", 
    "soundNotification", 
    "stunResistanceDuration", 
    "stunResistanceEffect", 
    "updateVehicleAttrFactorsForAspect", 
    "usagePrefab", 
    "usagePrefabEnemy"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### story_mode_common.items.sm_artefacts.Equipment._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithActiveEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.doesDependOnOptionalDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.offload

- Kind: method
- Signature: (self, inventoryCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.Equipment.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.Equipment"
}

### story_mode_common.items.sm_artefacts.NavmeshSettingsReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SLOTS", 
    "initNavmeshConfig", 
    "readNavmeshConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.items.sm_artefacts.NavmeshSettingsReader.initNavmeshConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
}

### story_mode_common.items.sm_artefacts.NavmeshSettingsReader.readNavmeshConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.NavmeshSettingsReader"
}

### story_mode_common.items.sm_artefacts.ReconAbilityEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_readConfig"
  ], 
  "bases": [
    "story_mode_common.items.sm_artefacts.BaseAbilityEquipment"
  ]
}

### story_mode_common.items.sm_artefacts.ReconAbilityEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.ReconAbilityEquipment"
}

### story_mode_common.items.sm_artefacts.SPGZoneEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "hitPredictionDuration", 
    "yawHitPrediction"
  ], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment"
  ]
}

### story_mode_common.items.sm_artefacts.SPGZoneEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.SPGZoneEquipment"
}

### story_mode_common.items.sm_artefacts.SoftException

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

### story_mode_common.items.sm_artefacts.TooltipConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SHARED_TOOLTIPS_CONSUMABLE_SLOTS", 
    "initTooltipInformation", 
    "readTooltipInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.items.sm_artefacts.TooltipConfigReader.initTooltipInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.TooltipConfigReader"
}

### story_mode_common.items.sm_artefacts.TooltipConfigReader.readTooltipInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.items.sm_artefacts.TooltipConfigReader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode_common.items.sm_artefacts.AOENavmeshEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.AOENavmeshEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AOENavmeshEquipment — INHERITS → items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AOENavmeshEquipment — INHERITS → story_mode_common.items.sm_artefacts.NavmeshSettingsReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.ArcadeEquipmentConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaMarkerConfigReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AreaMarkerConfigReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.AreaMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AreaMarkerConfigReader — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readActionConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.AreaOfEffectEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.EffectsConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.MarkersConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.BaseAbilityEquipment._readPointList (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — INHERITS → items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.BaseAbilityEquipment — INHERITS → story_mode_common.items.sm_artefacts.NavmeshSettingsReader (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.DistractionAbilityEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.DistractionAbilityEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.DistractionAbilityEquipment — INHERITS → story_mode_common.items.sm_artefacts.BaseAbilityEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment._readBasicConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment.extraName (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment.offload (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.Equipment — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.NavmeshSettingsReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.NavmeshSettingsReader.initNavmeshConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.NavmeshSettingsReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.NavmeshSettingsReader.readNavmeshConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.NavmeshSettingsReader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.ReconAbilityEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.ReconAbilityEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.ReconAbilityEquipment — INHERITS → story_mode_common.items.sm_artefacts.BaseAbilityEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.SPGZoneEquipment — DECLARES_METHOD → story_mode_common.items.sm_artefacts.SPGZoneEquipment._readConfig (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.SPGZoneEquipment — INHERITS → items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- story_mode_common.items.sm_artefacts.TooltipConfigReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.TooltipConfigReader.initTooltipInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.TooltipConfigReader — DECLARES_METHOD → story_mode_common.items.sm_artefacts.TooltipConfigReader.readTooltipInformation (Runtime class dictionary)
- story_mode_common.items.sm_artefacts.TooltipConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.items.sm_artefacts — IMPORTS → items._xml (Runtime module namespace reference)
- story_mode_common.items.sm_artefacts — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- story_mode_common.items.sm_artefacts — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:47Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 48 relationships.
