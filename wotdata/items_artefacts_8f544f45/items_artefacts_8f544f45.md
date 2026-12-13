# items.artefacts runtime API

- Module: items.artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:38Z
- Symbols: 600
- Resources: 0

## Runtime symbols

### items.artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 171, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "AdditiveBattleBooster", 
    "Afterburning", 
    "Any", 
    "AoeEffects", 
    "ArcadeEquipmentConfigReader", 
    "AreaMarkerConfigReader", 
    "AreaOfEffectEquipment", 
    "AreaShow", 
    "ArenaAimLimits", 
    "Artefact", 
    "ArtilleryConfigReader", 
    "AttackArtilleryFortEquipment", 
    "AttackBomberEquipment", 
    "AttrsOperation", 
    "BaseMarkerConfigReader", 
    "BasicItem", 
    "Bomber", 
    "BomberConfigReader", 
    "BuffConfigReader", 
    "CGFEquipmentItem", 
    "CamouflageNet", 
    "Circle", 
    "CommonXmlSectionReader", 
    "ConsumableArtillery", 
    "ConsumableBomber", 
    "ConsumableInspire", 
    "ConsumableRecon", 
    "ConsumableSmoke", 
    "CooldownConsumableConfigReader", 
    "CountableConsumableConfigReader", 
    "DOTParams", 
    "DataSection", 
    "Dict", 
    "DowngradeInfo", 
    "DynComponentsGroupEquipment", 
    "DynamicEquipment", 
    "EffectsConfigReader", 
    "Enum", 
    "EpicArtillery", 
    "EpicBomber", 
    "EpicEmptySlot", 
    "EpicInspire", 
    "EpicRecon", 
    "EpicSmoke", 
    "Equipment", 
    "ExportParamsTag", 
    "Extinguisher", 
    "ExtraHealthReserve", 
    "FLAvatarStealthRadar", 
    "FLPassiveEngineering", 
    "FLRegenerationKit", 
    "FactorBattleBooster", 
    "FactorSkillBattleBooster", 
    "FortConsumableInspire", 
    "FrontLineMinefield", 
    "Fuel", 
    "GroupSkillProcessorArgs", 
    "Grousers", 
    "HOTParams", 
    "HealPointConfigReader", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_WEB", 
    "ITEM_OPERATION", 
    "ImprovedConfiguration", 
    "InspireConfigReader", 
    "InvisibilityBattleBooster", 
    "LOG_DEBUG_DEV", 
    "LastEffortBattleBooster", 
    "LevelBasedVisualScriptEquipment", 
    "LevelsFactor", 
    "List", 
    "LowNoiseTracks", 
    "MAX_SKILL_LEVEL", 
    "Marker", 
    "Markers", 
    "MarkersConfigReader", 
    "MineParams", 
    "Minefield", 
    "NamedTuple", 
    "OPT_DEV_TYPE_TAG", 
    "Optional", 
    "OptionalDevice", 
    "OrderTypes", 
    "PREDEFINED_HEAL_GROUPS", 
    "PassiveConsumable", 
    "PassiveEngineering", 
    "PedantBattleBooster", 
    "PlaneConfigReader", 
    "PoiArtilleryEquipment", 
    "PoiIlluminationFlareEquipment", 
    "PoiRadarEquipment", 
    "PointVisualScriptEquipment", 
    "RageArtillery", 
    "RageBomber", 
    "RageEquipmentConfigReader", 
    "ReconConfigReader", 
    "RemovedRpmLimiter", 
    "Repairkit", 
    "RotationMechanisms", 
    "SERVER_TICK_LENGTH", 
    "Set", 
    "SharedCooldownConsumableConfigReader", 
    "SixthSenseBattleBooster", 
    "SkillEquipment", 
    "SkillProcessorArgs", 
    "SlotCategories", 
    "Smoke", 
    "SmokeConfigReader", 
    "SoftException", 
    "StaticOptionalDevice", 
    "Stereoscope", 
    "StillVehicleOptionalDevice", 
    "Stimulator", 
    "SupplySlotFilter", 
    "TTC_TOOLTIP_SECTIONS", 
    "TooltipConfigReader", 
    "Tuple", 
    "UpgradableExtraHealthReserve", 
    "UpgradableImprovedConfiguration", 
    "UpgradableItem", 
    "UpgradableLowNoiseTracks", 
    "UpgradableRotationMechanisms", 
    "UpgradableStaticDevice", 
    "UpgradeInfo", 
    "UpgradedExtraHealthReserve", 
    "UpgradedImprovedConfiguration", 
    "UpgradedItem", 
    "UpgradedLowNoiseTracks", 
    "UpgradedRotationMechanisms", 
    "UpgradedStaticDevice", 
    "VEHICLE_TTC_ASPECTS", 
    "Vector3", 
    "VehicleDescriptor", 
    "VehicleFactorsXmlReader", 
    "VehicleFilter", 
    "VisualScriptEquipment", 
    "_APPLICATION_POSITION_KEY", 
    "_ArtefactFilter", 
    "_OptionalDeviceFilter", 
    "_readPriceForOperation", 
    "_readReuseParams", 
    "_readStun", 
    "_readTags", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "division", 
    "findall", 
    "getVehicleFilters", 
    "i18n", 
    "importClass", 
    "items", 
    "listvalues", 
    "nations", 
    "os", 
    "readKpi", 
    "readVisualScriptSection", 
    "shared_components", 
    "unique", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### items.artefacts.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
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

### items.artefacts.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ATTACK_REASON"
}

### items.artefacts.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ATTACK_REASON"
}

### items.artefacts.AdditiveBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl"
  ], 
  "bases": [
    "items.artefacts.DynamicEquipment"
  ]
}

### items.artefacts.AdditiveBattleBooster._readLevelConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AdditiveBattleBooster"
}

### items.artefacts.AdditiveBattleBooster._updateVehicleAttrFactorsImpl

- Kind: method
- Signature: (self, factors, levelParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AdditiveBattleBooster"
}

### items.artefacts.Afterburning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_readConfig", 
    "consumeSeconds", 
    "deploySeconds", 
    "enginePowerFactor", 
    "maxSpeedFactor", 
    "rechargeSeconds", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Afterburning._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Afterburning"
}

### items.artefacts.Afterburning.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Afterburning"
}

### items.artefacts.AoeEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTION", 
    "POSTSTART", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.ArcadeEquipmentConfigReader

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

### items.artefacts.ArcadeEquipmentConfigReader.initArcadeInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ArcadeEquipmentConfigReader"
}

### items.artefacts.ArcadeEquipmentConfigReader.readArcadeInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ArcadeEquipmentConfigReader"
}

### items.artefacts.AreaMarkerConfigReader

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

### items.artefacts.AreaMarkerConfigReader.initMarkerInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AreaMarkerConfigReader"
}

### items.artefacts.AreaMarkerConfigReader.readMarkerConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AreaMarkerConfigReader"
}

### items.artefacts.AreaOfEffectEquipment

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

### items.artefacts.AreaOfEffectEquipment._readActionConfig

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AreaOfEffectEquipment"
}

### items.artefacts.AreaOfEffectEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AreaOfEffectEquipment"
}

### items.artefacts.AreaShow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALWAYS", 
    "BEFORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.ArenaAimLimits

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaSwitch", 
    "insetRadius", 
    "readConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.ArenaAimLimits._readConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ArenaAimLimits"
}

### items.artefacts.ArenaAimLimits.readConfig

- Kind: method
- Signature: (xmlCtx, section, subsection_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ArenaAimLimits"
}

### items.artefacts.Artefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_Artefact__archetype", 
    "_Artefact__artefactFilter", 
    "_Artefact__tooltipSection", 
    "_Artefact__vehicleFilter", 
    "_exportParams", 
    "_getExportParamsDict", 
    "_groupName", 
    "_readBasicConfig", 
    "_readConfig", 
    "_readExportParams", 
    "_readWeight", 
    "_vehWeightFraction", 
    "_weight", 
    "archetype", 
    "checkCompatibilityWithActiveOther", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithOther", 
    "checkCompatibilityWithVehicle", 
    "compatibleNations", 
    "extraName", 
    "getVehicleFilter", 
    "groupName", 
    "icon", 
    "iconName", 
    "init", 
    "isAvatarEquipment", 
    "isImproved", 
    "kpi", 
    "price", 
    "removable", 
    "removeItem", 
    "showInShop", 
    "tooltipParams", 
    "tooltipSection", 
    "updatePrice", 
    "updateVehicleAttrFactorsForAspect", 
    "weightOnVehicle"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

### items.artefacts.Artefact._getExportParamsDict

- Kind: method
- Signature: (self, exportTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact._readExportParams

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact._readWeight

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.archetype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithActiveOther

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithComponents

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithOther

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.checkCompatibilityWithVehicle

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.compatibleNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.getVehicleFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.groupName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.init

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.isAvatarEquipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.removeItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.tooltipParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.tooltipSection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.updatePrice

- Kind: method
- Signature: (self, newPrice, showInShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.Artefact.weightOnVehicle

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Artefact"
}

### items.artefacts.ArtilleryConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ARTILLERY_SLOTS", 
    "initArtillerySlots", 
    "readArtilleryConfig"
  ], 
  "bases": [
    "items.artefacts.AreaMarkerConfigReader"
  ]
}

### items.artefacts.ArtilleryConfigReader.initArtillerySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ArtilleryConfigReader"
}

### items.artefacts.ArtilleryConfigReader.readArtilleryConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ArtilleryConfigReader"
}

### items.artefacts.AttackArtilleryFortEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_AttackArtilleryFortEquipment__readDamageVehicleAction", 
    "_readConfig", 
    "enemyAreaColor", 
    "enemyAreaColorBlind", 
    "maxDamage"
  ], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment"
  ]
}

### items.artefacts.AttackArtilleryFortEquipment._AttackArtilleryFortEquipment__readDamageVehicleAction

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AttackArtilleryFortEquipment"
}

### items.artefacts.AttackArtilleryFortEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AttackArtilleryFortEquipment"
}

### items.artefacts.AttackBomberEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.AreaOfEffectEquipment"
  ]
}

### items.artefacts.AttrsOperation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "MUL", 
    "_DEFAULT_VALUES", 
    "_OPERATIONS", 
    "updateDictWithAttribute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.AttrsOperation.updateDictWithAttribute

- Kind: method
- Signature: (attrsDict, attrName, opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.AttrsOperation"
}

### items.artefacts.BaseMarkerConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MARKER_SLOTS_", 
    "initMarkerInformation", 
    "readMarkerConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.BaseMarkerConfigReader.initMarkerInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BaseMarkerConfigReader"
}

### items.artefacts.BaseMarkerConfigReader.readMarkerConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BaseMarkerConfigReader"
}

### items.artefacts.BasicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.artefacts.BasicItem._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.shortUserString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.BasicItem.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.BasicItem"
}

### items.artefacts.Bomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombingMask", 
    "bombsNumber", 
    "consumeAmmo", 
    "cooldownTime", 
    "delay", 
    "deployTime", 
    "gravity", 
    "heights", 
    "influenceZone", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.BomberConfigReader"
  ]
}

### items.artefacts.Bomber._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Bomber"
}

### items.artefacts.BomberConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BOMBER_SLOTS", 
    "initBomberSlots", 
    "readBomberConfig"
  ], 
  "bases": [
    "items.artefacts.PlaneConfigReader"
  ]
}

### items.artefacts.BomberConfigReader.initBomberSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BomberConfigReader"
}

### items.artefacts.BomberConfigReader.readBomberConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BomberConfigReader"
}

### items.artefacts.BuffConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BUFF_SLOTS", 
    "initBuffSlots", 
    "readBuffConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.BuffConfigReader.initBuffSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BuffConfigReader"
}

### items.artefacts.BuffConfigReader.readBuffConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.BuffConfigReader"
}

### items.artefacts.CGFEquipmentItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "durationSeconds", 
    "filters", 
    "prefab"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.CGFEquipmentItem._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CGFEquipmentItem"
}

### items.artefacts.CamouflageNet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_checkAspect", 
    "competesBy", 
    "extraName", 
    "invisibilityAttr", 
    "invisibilityBonusName", 
    "transformFactors", 
    "updateFactorsDictWithTransformed"
  ], 
  "bases": [
    "items.artefacts.StillVehicleOptionalDevice"
  ]
}

### items.artefacts.CamouflageNet._checkAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CamouflageNet"
}

### items.artefacts.CamouflageNet.competesBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.CamouflageNet"
}

### items.artefacts.CamouflageNet.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CamouflageNet"
}

### items.artefacts.CamouflageNet.transformFactors

- Kind: method
- Signature: (self, level, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CamouflageNet"
}

### items.artefacts.CamouflageNet.updateFactorsDictWithTransformed

- Kind: method
- Signature: (self, factorsDict, transformedFactors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CamouflageNet"
}

### items.artefacts.Circle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "abilityRadius", 
    "readConfig", 
    "safeZoneRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.Circle.readConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Circle"
}

### items.artefacts.CommonXmlSectionReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CommonXmlSectionReader__createReaders", 
    "read"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.CommonXmlSectionReader._CommonXmlSectionReader__createReaders

- Kind: method
- Signature: (dictInstance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CommonXmlSectionReader"
}

### items.artefacts.CommonXmlSectionReader.read

- Kind: method
- Signature: (self, xmlCtx, section, subsection_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CommonXmlSectionReader"
}

### items.artefacts.ConsumableArtillery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaUsedPrefab", 
    "areaVisual", 
    "areaWidth", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "duration", 
    "longDescription", 
    "longFilterAlert", 
    "noOwner", 
    "piercingPower", 
    "prepareTime", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shellCompactDescr", 
    "shortDescription", 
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
    "items.artefacts.ArtilleryConfigReader"
  ]
}

### items.artefacts.ConsumableArtillery._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ConsumableArtillery"
}

### items.artefacts.ConsumableBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombingMask", 
    "bombsNumber", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "gravity", 
    "heights", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "prepareTime", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shellCompactDescr", 
    "shootingDistance", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "tooltipIdentifiers", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.BomberConfigReader"
  ]
}

### items.artefacts.ConsumableBomber._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ConsumableBomber"
}

### items.artefacts.ConsumableInspire

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_readConfig", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "disableAllyDamage", 
    "duration", 
    "inactivationDelay", 
    "increaseFactors", 
    "longDescription", 
    "longFilterAlert", 
    "prepareTime", 
    "radius", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.InspireConfigReader"
  ]
}

### items.artefacts.ConsumableInspire._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ConsumableInspire"
}

### items.artefacts.ConsumableRecon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaVisual", 
    "areaWidth", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "entitiesToSearch", 
    "heights", 
    "lateropositions", 
    "longDescription", 
    "longFilterAlert", 
    "modelName", 
    "prepareTime", 
    "scanPointsAmount", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "soundEvent", 
    "speed", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ReconConfigReader"
  ]
}

### items.artefacts.ConsumableRecon._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ConsumableRecon"
}

### items.artefacts.ConsumableSmoke

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_readConfig", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "deltaDelayRange", 
    "disableAllyDamage", 
    "dispersionRadius", 
    "dotParams", 
    "expandedHeight", 
    "expandedRadius", 
    "expansionDuration", 
    "heightUpFraction", 
    "longDescription", 
    "longFilterAlert", 
    "minDelay", 
    "noOwner", 
    "orthogonalDir", 
    "postEffectTeams", 
    "prepareTime", 
    "projectilesNumber", 
    "randomizeDuration", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shellCompactDescr", 
    "shortDescription", 
    "shotSoundPreDelay", 
    "smokeEffectNameAlly", 
    "smokeEffectNameEnemy", 
    "smokeModelName", 
    "smokeOpacity", 
    "startHeight", 
    "startRadius", 
    "tooltipIdentifiers", 
    "totalDuration", 
    "vignetteColor", 
    "vignetteIntensity", 
    "visionRadiusFactor", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.SmokeConfigReader"
  ]
}

### items.artefacts.ConsumableSmoke._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ConsumableSmoke"
}

### items.artefacts.CooldownConsumableConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CONSUMABLE_SLOTS", 
    "initConsumableWithDeployTimeSlots", 
    "readConsumableWithTimeConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.CooldownConsumableConfigReader.initConsumableWithDeployTimeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CooldownConsumableConfigReader"
}

### items.artefacts.CooldownConsumableConfigReader.readConsumableWithTimeConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CooldownConsumableConfigReader"
}

### items.artefacts.CountableConsumableConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CONSUMABLE_SLOTS", 
    "initCountableConsumableSlots", 
    "readCountableConsumableConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.CountableConsumableConfigReader.initCountableConsumableSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CountableConsumableConfigReader"
}

### items.artefacts.CountableConsumableConfigReader.readCountableConsumableConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.CountableConsumableConfigReader"
}

### items.artefacts.DOTParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_readConfig", 
    "attackReasonID", 
    "canDie", 
    "damagePerTick", 
    "groupID", 
    "restoreHealth", 
    "tickInterval"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.DOTParams._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DOTParams"
}

### items.artefacts.DataSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "asBinary", 
    "asBlob", 
    "asBool", 
    "asFloat", 
    "asInt", 
    "asInt64", 
    "asMatrix", 
    "asString", 
    "asVector2", 
    "asVector3", 
    "asVector4", 
    "asWideString", 
    "child", 
    "childName", 
    "cleanName", 
    "copy", 
    "copyToZip", 
    "createSection", 
    "createSectionFromString", 
    "deleteSection", 
    "getFirstIndex", 
    "has_key", 
    "insertSection", 
    "isAttribute", 
    "isNameClean", 
    "items", 
    "keys", 
    "name", 
    "parentSection", 
    "readBlob", 
    "readBool", 
    "readFloat", 
    "readFloats", 
    "readInt", 
    "readInt64", 
    "readInts", 
    "readMatrix", 
    "readString", 
    "readStrings", 
    "readVector2", 
    "readVector2s", 
    "readVector3", 
    "readVector3s", 
    "readVector4", 
    "readVector4s", 
    "readWideString", 
    "readWideStrings", 
    "references", 
    "rootSection", 
    "save", 
    "values", 
    "write", 
    "writeBlob", 
    "writeBool", 
    "writeFloat", 
    "writeFloats", 
    "writeInt", 
    "writeInt64", 
    "writeInts", 
    "writeMatrix", 
    "writeString", 
    "writeStrings", 
    "writeVector2", 
    "writeVector2s", 
    "writeVector3", 
    "writeVector3s", 
    "writeVector4", 
    "writeWideString", 
    "writeWideStrings", 
    "writewriteVector4sBlob"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### items.artefacts.DataSection.asBinary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asBlob

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asBool

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asFloat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asInt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asInt64

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asVector2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asVector3

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asVector4

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.asWideString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.child

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

child(self: ResMgr.DataSection, arg0: int) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.childName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

childName(self: ResMgr.DataSection, arg0: int) -> unicode


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.cleanName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cleanName(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.copy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.copyToZip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

copyToZip(self: ResMgr.DataSection) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.createSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSection(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.createSectionFromString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.deleteSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.getFirstIndex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.has_key

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

has_key(self: ResMgr.DataSection, arg0: unicode) -> int


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.insertSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.isAttribute

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.isNameClean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isNameClean(self: ResMgr.DataSection) -> int


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.parentSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readVector4s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.readWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.references

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.rootSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

save(self: ResMgr.DataSection, path: unicode = u'') -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: ResMgr.DataSection) -> list


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.write

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeFloat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeFloats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeInt64

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeInts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeVector2

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeVector2s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeVector3

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeVector3s

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeVector4

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeWideString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writeWideStrings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.DataSection.writewriteVector4sBlob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.DataSection"
}

### items.artefacts.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.artefacts.DowngradeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DowngradeInfo(downgradedCompDescr,)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "downgradedCompDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.artefacts.DowngradeInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DowngradeInfo"
}

### items.artefacts.DowngradeInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DowngradeInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.artefacts.DowngradeInfo"
}

### items.artefacts.DowngradeInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DowngradeInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.artefacts.DowngradeInfo"
}

### items.artefacts.DowngradeInfo.downgradedCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.DowngradeInfo"
}

### items.artefacts.DynComponentsGroupEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "durationSeconds", 
    "dynComponentsGroups"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.DynComponentsGroupEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynComponentsGroupEquipment"
}

### items.artefacts.DynamicEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_config", 
    "_readConfig", 
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl", 
    "configContainCrewLevelIncrease", 
    "doesDependOnOptionalDevice", 
    "getLevelIDForVehicle", 
    "getLevelParamsForDevice", 
    "updateVehicleAttrFactorsForAspect", 
    "updateVehicleAttrFactorsForLevel"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.DynamicEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment._readLevelConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment._updateVehicleAttrFactorsImpl

- Kind: method
- Signature: (self, factors, levelParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.configContainCrewLevelIncrease

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.doesDependOnOptionalDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.getLevelIDForVehicle

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.getLevelParamsForDevice

- Kind: method
- Signature: (self, optionalDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, _, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForLevel

- Kind: method
- Signature: (self, factors, levelID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.DynamicEquipment"
}

### items.artefacts.EffectsConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EFFECTS_SLOTS_", 
    "_readEffect", 
    "_readSequencesConfig", 
    "initEffectsInformation", 
    "readEffectConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.EffectsConfigReader._readEffect

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

### items.artefacts.EffectsConfigReader._readSequencesConfig

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

### items.artefacts.EffectsConfigReader.initEffectsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

### items.artefacts.EffectsConfigReader.readEffectConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.EffectsConfigReader"
}

### items.artefacts.Enum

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

### items.artefacts.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Enum"
}

### items.artefacts.EpicArtillery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableArtillery"
  ]
}

### items.artefacts.EpicBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableBomber"
  ]
}

### items.artefacts.EpicEmptySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.EpicInspire

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "selfIncreaseFactors"
  ], 
  "bases": [
    "items.artefacts.ConsumableInspire"
  ]
}

### items.artefacts.EpicInspire._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.EpicInspire"
}

### items.artefacts.EpicRecon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableRecon"
  ]
}

### items.artefacts.EpicSmoke

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableSmoke"
  ]
}

### items.artefacts.Equipment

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

### items.artefacts.Equipment._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.Equipment.checkCompatibilityWithActiveEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.Equipment.checkCompatibilityWithEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.Equipment.doesDependOnOptionalDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.Equipment.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.Equipment.offload

- Kind: method
- Signature: (self, inventoryCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.Equipment.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Equipment"
}

### items.artefacts.ExportParamsTag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "TOOLTIP", 
    "VSE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### items.artefacts.Extinguisher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "autoactivate", 
    "fireStartingChanceFactor", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Extinguisher._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Extinguisher"
}

### items.artefacts.Extinguisher.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Extinguisher"
}

### items.artefacts.ExtraHealthReserve

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.ExtraHealthReserve.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ExtraHealthReserve"
}

### items.artefacts.FLAvatarStealthRadar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_readConfig", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "deployTime", 
    "detectionTime", 
    "disableAllyDamage", 
    "duration", 
    "inactivationDelay", 
    "increaseFactors", 
    "longDescription", 
    "longFilterAlert", 
    "overridableFactors", 
    "passiveCircularVisionRadius", 
    "prepareTime", 
    "radius", 
    "readOverFactorsFromConfig", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.CooldownConsumableConfigReader", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.InspireConfigReader"
  ]
}

### items.artefacts.FLAvatarStealthRadar._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FLAvatarStealthRadar"
}

### items.artefacts.FLAvatarStealthRadar.readOverFactorsFromConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FLAvatarStealthRadar"
}

### items.artefacts.FLPassiveEngineering

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.PassiveEngineering"
  ]
}

### items.artefacts.FLRegenerationKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_readConfig", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "disableAllyDamage", 
    "expireByDamageReceived", 
    "longDescription", 
    "longFilterAlert", 
    "prepareTime", 
    "resupplyHealthPointsFactor", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.TooltipConfigReader"
  ]
}

### items.artefacts.FLRegenerationKit._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FLRegenerationKit"
}

### items.artefacts.FactorBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl"
  ], 
  "bases": [
    "items.artefacts.DynamicEquipment"
  ]
}

### items.artefacts.FactorBattleBooster._readLevelConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FactorBattleBooster"
}

### items.artefacts.FactorBattleBooster._updateVehicleAttrFactorsImpl

- Kind: method
- Signature: (self, factors, levelParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FactorBattleBooster"
}

### items.artefacts.FactorSkillBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "efficiencyFactor", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.SkillEquipment"
  ]
}

### items.artefacts.FactorSkillBattleBooster._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FactorSkillBattleBooster"
}

### items.artefacts.FactorSkillBattleBooster.updateCrewSkill

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FactorSkillBattleBooster"
}

### items.artefacts.FortConsumableInspire

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ConsumableInspire"
  ]
}

### items.artefacts.FrontLineMinefield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombsNumber", 
    "bombsPattern", 
    "mineParams", 
    "noOwner"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.CooldownConsumableConfigReader"
  ]
}

### items.artefacts.FrontLineMinefield._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.FrontLineMinefield"
}

### items.artefacts.Fuel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "enginePowerFactor", 
    "turretRotationSpeedFactor", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Fuel._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Fuel"
}

### items.artefacts.Fuel.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Fuel"
}

### items.artefacts.GroupSkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "baseAvgLevel", 
    "factor", 
    "skillEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.Grousers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "rollingFrictionFactor", 
    "rotationFactor", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.Grousers._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Grousers"
}

### items.artefacts.Grousers.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Grousers"
}

### items.artefacts.HOTParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_readConfig", 
    "healCrew", 
    "healDevices", 
    "healGroup", 
    "healPerTick", 
    "tickInterval"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.HOTParams._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.HOTParams"
}

### items.artefacts.HealPointConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_HEAL_POINT_SLOTS", 
    "initHealPointSlots", 
    "readHealPointConfig"
  ], 
  "bases": [
    "items.artefacts.BuffConfigReader"
  ]
}

### items.artefacts.HealPointConfigReader.initHealPointSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.HealPointConfigReader"
}

### items.artefacts.HealPointConfigReader.readHealPointConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.HealPointConfigReader"
}

### items.artefacts.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.artefacts.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.artefacts.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.artefacts.ITEM_OPERATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "UPGRADE"
  ], 
  "bases": []
}

### items.artefacts.ImprovedConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "ammoBayReduceFineFactor", 
    "engineReduceFineFactor", 
    "extraName"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.ImprovedConfiguration._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ImprovedConfiguration"
}

### items.artefacts.ImprovedConfiguration.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ImprovedConfiguration"
}

### items.artefacts.InspireConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_INSPIRE_SLOTS", 
    "initInspireSlots", 
    "readInspireConfig"
  ], 
  "bases": [
    "items.artefacts.BuffConfigReader"
  ]
}

### items.artefacts.InspireConfigReader.initInspireSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.InspireConfigReader"
}

### items.artefacts.InspireConfigReader.readInspireConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.InspireConfigReader"
}

### items.artefacts.InvisibilityBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readLevelConfig", 
    "_updateVehicleAttrFactorsImpl"
  ], 
  "bases": [
    "items.artefacts.DynamicEquipment"
  ]
}

### items.artefacts.InvisibilityBattleBooster._readLevelConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.InvisibilityBattleBooster"
}

### items.artefacts.InvisibilityBattleBooster._updateVehicleAttrFactorsImpl

- Kind: method
- Signature: (self, factors, levelParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.InvisibilityBattleBooster"
}

### items.artefacts.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.LastEffortBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "chanceToHitPerLevel", 
    "durationPerLevel", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.SkillEquipment"
  ]
}

### items.artefacts.LastEffortBattleBooster._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LastEffortBattleBooster"
}

### items.artefacts.LastEffortBattleBooster.updateCrewSkill

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LastEffortBattleBooster"
}

### items.artefacts.LevelBasedVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_LEVEL_BASED_SLOTS", 
    "_readConfig", 
    "getRadiusBasedOnSkillLevel"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### items.artefacts.LevelBasedVisualScriptEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelBasedVisualScriptEquipment"
}

### items.artefacts.LevelBasedVisualScriptEquipment.getRadiusBasedOnSkillLevel

- Kind: method
- Signature: (self, skillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelBasedVisualScriptEquipment"
}

### items.artefacts.LevelsFactor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_readFactorValues", 
    "applyLevelToAttrsDict", 
    "getActiveValue", 
    "opType", 
    "readLevelsFactor", 
    "readTypelessLevelsFactor", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.LevelsFactor._readFactorValues

- Kind: method
- Signature: (xmlCtx, section, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelsFactor"
}

### items.artefacts.LevelsFactor.applyLevelToAttrsDict

- Kind: method
- Signature: (self, level, attrsDict, attrName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelsFactor"
}

### items.artefacts.LevelsFactor.getActiveValue

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelsFactor"
}

### items.artefacts.LevelsFactor.readLevelsFactor

- Kind: method
- Signature: (xmlCtx, factorSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelsFactor"
}

### items.artefacts.LevelsFactor.readTypelessLevelsFactor

- Kind: method
- Signature: (xmlCtx, factorSection, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LevelsFactor"
}

### items.artefacts.List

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

### items.artefacts.LowNoiseTracks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "invisibilityBonusName", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.LowNoiseTracks.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.LowNoiseTracks"
}

### items.artefacts.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.artefacts.Marker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_sectionName", 
    "_validate", 
    "name", 
    "readConfig", 
    "textColor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.Marker._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Marker"
}

### items.artefacts.Marker.readConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Marker"
}

### items.artefacts.Markers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_sectionName", 
    "ally", 
    "enemy", 
    "readConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.Markers.readConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Markers"
}

### items.artefacts.MarkersConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MARKERS_CONFIG_SLOTS", 
    "initMarkers", 
    "readMarkersConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.MarkersConfigReader.initMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.MarkersConfigReader"
}

### items.artefacts.MarkersConfigReader.readMarkersConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.MarkersConfigReader"
}

### items.artefacts.MineParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_readConfig", 
    "activationDelay", 
    "damage", 
    "destroyMyMinesOverlappingAlliedMines", 
    "directDetectionTypes", 
    "influenceType", 
    "lifetime", 
    "resistAllyDamage", 
    "shell", 
    "shellLowDamage", 
    "triggerDepth", 
    "triggerHeight", 
    "triggerRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.MineParams._readConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.MineParams"
}

### items.artefacts.Minefield

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_readConfig", 
    "applyRadiusVisible", 
    "areaColor", 
    "areaLength", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownTime", 
    "disableAllyDamage", 
    "longDescription", 
    "longFilterAlert", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "mineParams", 
    "noOwner", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.CountableConsumableConfigReader"
  ]
}

### items.artefacts.Minefield._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Minefield"
}

### items.artefacts.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.OPT_DEV_TYPE_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "checkTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.OPT_DEV_TYPE_TAG.checkTags

- Kind: method
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OPT_DEV_TYPE_TAG"
}

### items.artefacts.OptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_defineFactorFor", 
    "_isModernized", 
    "_isUpgradable", 
    "_isUpgraded", 
    "_overridableFactors", 
    "_readBasicConfig", 
    "_readCategories", 
    "_readSpecFactorsFromConfig", 
    "_readTier", 
    "_tier", 
    "_tierlessName", 
    "canUseDemountKit", 
    "categories", 
    "defineActiveLevel", 
    "defineActiveValueForSpecFactor", 
    "extraName", 
    "groupName", 
    "isDeluxe", 
    "isModernized", 
    "isRegular", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "tier", 
    "tierlessName", 
    "updateVehicleAttrFactorsForAspect", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### items.artefacts.OptionalDevice._defineFactorFor

- Kind: method
- Signature: (self, vehicleDescr, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readCategories

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readSpecFactorsFromConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice._readTier

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.canUseDemountKit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.defineActiveLevel

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.defineActiveValueForSpecFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.groupName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isDeluxe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isModernized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isRegular

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isTrophy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isUpgradable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.isUpgraded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.tier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.tierlessName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OptionalDevice.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OptionalDevice"
}

### items.artefacts.OrderTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "RANDOM", 
    "SEQUENTIALLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### items.artefacts.OrderTypes.values

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.OrderTypes"
}

### items.artefacts.PassiveConsumable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_readConfig", 
    "longDescription", 
    "longFilterAlert", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader"
  ]
}

### items.artefacts.PassiveConsumable._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PassiveConsumable"
}

### items.artefacts.PassiveEngineering

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_readConfig", 
    "captureBlockBonusTime", 
    "captureSpeedFactor", 
    "captureStopping", 
    "longDescription", 
    "longFilterAlert", 
    "resupplyCooldownFactor", 
    "resupplyShellsFactor", 
    "shortDescription", 
    "tooltipIdentifiers"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader"
  ]
}

### items.artefacts.PassiveEngineering._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PassiveEngineering"
}

### items.artefacts.PedantBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "ammoBayHealthFactor", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.SkillEquipment"
  ]
}

### items.artefacts.PedantBattleBooster._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PedantBattleBooster"
}

### items.artefacts.PedantBattleBooster.updateCrewSkill

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PedantBattleBooster"
}

### items.artefacts.PlaneConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PLANE_SLOTS", 
    "initPlaneSlots", 
    "readPlaneConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.PlaneConfigReader.initPlaneSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PlaneConfigReader"
}

### items.artefacts.PlaneConfigReader.readPlaneConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PlaneConfigReader"
}

### items.artefacts.PoiArtilleryEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaMarker", 
    "areaShow", 
    "areaUsedPrefab", 
    "areaVisual", 
    "damage", 
    "delay", 
    "duration", 
    "effects", 
    "fraction", 
    "radius", 
    "requireAssists", 
    "stunDuration"
  ], 
  "bases": [
    "items.artefacts.PointVisualScriptEquipment", 
    "items.artefacts.BaseMarkerConfigReader", 
    "items.artefacts.EffectsConfigReader"
  ]
}

### items.artefacts.PoiArtilleryEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PoiArtilleryEquipment"
}

### items.artefacts.PoiIlluminationFlareEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaMarker", 
    "areaPrefabColorAlly", 
    "areaPrefabColorEnemy", 
    "areaPrefabColorEnemyCB", 
    "areaUsedPrefab", 
    "areaVisual", 
    "damageIncomeFactor", 
    "decayPhaseDuration", 
    "delay", 
    "duration", 
    "endRadius", 
    "endYFlare", 
    "initMarkerInformation", 
    "startRadius", 
    "startYFlare", 
    "unSpotDuration"
  ], 
  "bases": [
    "items.artefacts.PointVisualScriptEquipment", 
    "items.artefacts.BaseMarkerConfigReader"
  ]
}

### items.artefacts.PoiIlluminationFlareEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PoiIlluminationFlareEquipment"
}

### items.artefacts.PoiIlluminationFlareEquipment.initMarkerInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PoiIlluminationFlareEquipment"
}

### items.artefacts.PoiRadarEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readConfig", 
    "duration"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### items.artefacts.PoiRadarEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PoiRadarEquipment"
}

### items.artefacts.PointVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isActivationConfirmed"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### items.artefacts.PointVisualScriptEquipment.isActivationConfirmed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.PointVisualScriptEquipment"
}

### items.artefacts.RageArtillery

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_readConfig", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaRadius", 
    "areaUsedPrefab", 
    "areaVisual", 
    "areaWidth", 
    "cooldownTime", 
    "delay", 
    "deployTime", 
    "duration", 
    "noOwner", 
    "piercingPower", 
    "reusable", 
    "shellCompactDescr", 
    "shotSoundPreDelay", 
    "shotsNumber", 
    "wwsoundEquipmentUsed", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.RageEquipmentConfigReader", 
    "items.artefacts.ArtilleryConfigReader"
  ]
}

### items.artefacts.RageArtillery._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RageArtillery"
}

### items.artefacts.RageBomber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_readConfig", 
    "antepositions", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "bombingMask", 
    "bombsNumber", 
    "cooldownTime", 
    "delay", 
    "deployTime", 
    "gravity", 
    "heights", 
    "lateropositions", 
    "modelName", 
    "noOwner", 
    "piercingPower", 
    "reusable", 
    "shellCompactDescr", 
    "shootingDistance", 
    "soundEvent", 
    "speed", 
    "tracerKind", 
    "waveFraction", 
    "wwsoundEquipmentUsed"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.RageEquipmentConfigReader", 
    "items.artefacts.BomberConfigReader"
  ]
}

### items.artefacts.RageBomber._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RageBomber"
}

### items.artefacts.RageEquipmentConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RAGE_EQUIPMENT_SLOTS", 
    "initRageEquipmentSlots", 
    "readRageEquipmentConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.RageEquipmentConfigReader.initRageEquipmentSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RageEquipmentConfigReader"
}

### items.artefacts.RageEquipmentConfigReader.readRageEquipmentConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RageEquipmentConfigReader"
}

### items.artefacts.ReconConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RECON_SLOTS", 
    "_ReconConfigReader__readEntitiesToSearch", 
    "initReconSlots", 
    "readReconConfig"
  ], 
  "bases": [
    "items.artefacts.PlaneConfigReader"
  ]
}

### items.artefacts.ReconConfigReader._ReconConfigReader__readEntitiesToSearch

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ReconConfigReader"
}

### items.artefacts.ReconConfigReader.initReconSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ReconConfigReader"
}

### items.artefacts.ReconConfigReader.readReconConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.ReconConfigReader"
}

### items.artefacts.RemovedRpmLimiter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "engineHpLossPerSecond", 
    "enginePowerFactor", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.RemovedRpmLimiter._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RemovedRpmLimiter"
}

### items.artefacts.RemovedRpmLimiter.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RemovedRpmLimiter"
}

### items.artefacts.Repairkit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "bonusValue"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Repairkit._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Repairkit"
}

### items.artefacts.RotationMechanisms

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_readConfig", 
    "trackMoveSpeedFactor", 
    "trackRotateSpeedFactor", 
    "updateVehicleDescrAttrs", 
    "wheelCenterRotationFwdSpeed", 
    "wheelMoveSpeedFactor", 
    "wheelRotateSpeedFactor"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.RotationMechanisms._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RotationMechanisms"
}

### items.artefacts.RotationMechanisms.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.RotationMechanisms"
}

### items.artefacts.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.artefacts.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### items.artefacts.SharedCooldownConsumableConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SHARED_COOLDOWN_CONSUMABLE_SLOTS", 
    "_readCooldownFactors", 
    "initSharedCooldownConsumableSlots", 
    "readSharedCooldownConsumableConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.SharedCooldownConsumableConfigReader._readCooldownFactors

- Kind: method
- Signature: (self, xmlCtx, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SharedCooldownConsumableConfigReader"
}

### items.artefacts.SharedCooldownConsumableConfigReader.initSharedCooldownConsumableSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SharedCooldownConsumableConfigReader"
}

### items.artefacts.SharedCooldownConsumableConfigReader.readSharedCooldownConsumableConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SharedCooldownConsumableConfigReader"
}

### items.artefacts.SixthSenseBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "delay", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.SkillEquipment"
  ]
}

### items.artefacts.SixthSenseBattleBooster._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SixthSenseBattleBooster"
}

### items.artefacts.SixthSenseBattleBooster.updateCrewSkill

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SixthSenseBattleBooster"
}

### items.artefacts.SkillEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "perkLevelMultiplier", 
    "skillName", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.SkillEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SkillEquipment"
}

### items.artefacts.SkillEquipment.updateCrewSkill

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SkillEquipment"
}

### items.artefacts.SkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_isZeroLevelActive", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isBoostedSkill", 
    "isBoosterApplicable", 
    "isFire", 
    "isSkillActive", 
    "level", 
    "levelIncrease", 
    "skillConfig", 
    "skillsEfficiency", 
    "tankmenSkillConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.SkillProcessorArgs._isZeroLevelActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SkillProcessorArgs"
}

### items.artefacts.SkillProcessorArgs.isBoosterApplicable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SkillProcessorArgs"
}

### items.artefacts.SkillProcessorArgs.isSkillActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SkillProcessorArgs"
}

### items.artefacts.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.Smoke

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_readConfig", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth", 
    "consumeAmmo", 
    "cooldownTime", 
    "deltaDelayRange", 
    "dispersionRadius", 
    "dotParams", 
    "expandedHeight", 
    "expandedRadius", 
    "expansionDuration", 
    "heightUpFraction", 
    "longDescription", 
    "longFilterAlert", 
    "minDelay", 
    "noOwner", 
    "orthogonalDir", 
    "postEffectTeams", 
    "projectilesNumber", 
    "randomizeDuration", 
    "shellCompactDescr", 
    "shortDescription", 
    "shotSoundPreDelay", 
    "smokeEffectNameAlly", 
    "smokeEffectNameEnemy", 
    "smokeModelName", 
    "smokeOpacity", 
    "startHeight", 
    "startRadius", 
    "tooltipIdentifiers", 
    "totalDuration", 
    "vignetteColor", 
    "vignetteIntensity", 
    "visionRadiusFactor", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.CountableConsumableConfigReader", 
    "items.artefacts.SmokeConfigReader"
  ]
}

### items.artefacts.Smoke._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Smoke"
}

### items.artefacts.SmokeConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SMOKE_SLOTS", 
    "_readAttrFactorMods", 
    "_readPostEffectTeams", 
    "initSmokeSlots", 
    "readSmokeConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.SmokeConfigReader._readAttrFactorMods

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

### items.artefacts.SmokeConfigReader._readPostEffectTeams

- Kind: method
- Signature: (self, _, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

### items.artefacts.SmokeConfigReader.initSmokeSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

### items.artefacts.SmokeConfigReader.readSmokeConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SmokeConfigReader"
}

### items.artefacts.SoftException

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

### items.artefacts.StaticOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_factors", 
    "_readConfig", 
    "_readFactorsFromConfig", 
    "defineAttrsDict", 
    "factorsContainCrewLevelIncrease", 
    "getFactorValue", 
    "updateVehicleDescrAttrs"
  ], 
  "bases": [
    "items.artefacts.OptionalDevice"
  ]
}

### items.artefacts.StaticOptionalDevice._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice._readFactorsFromConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.defineAttrsDict

- Kind: method
- Signature: (vehicleDescr, modulePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.factorsContainCrewLevelIncrease

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.getFactorValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.StaticOptionalDevice.updateVehicleDescrAttrs

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StaticOptionalDevice"
}

### items.artefacts.Stereoscope

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CIRCULAR_VISION_RADIUS", 
    "_checkAspect", 
    "_readConfig", 
    "circularVisionRadiusFactor", 
    "extraName", 
    "transformFactors", 
    "updateFactorsDictWithTransformed"
  ], 
  "bases": [
    "items.artefacts.StillVehicleOptionalDevice"
  ]
}

### items.artefacts.Stereoscope._checkAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Stereoscope"
}

### items.artefacts.Stereoscope._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Stereoscope"
}

### items.artefacts.Stereoscope.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Stereoscope"
}

### items.artefacts.Stereoscope.transformFactors

- Kind: method
- Signature: (self, level, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Stereoscope"
}

### items.artefacts.Stereoscope.updateFactorsDictWithTransformed

- Kind: method
- Signature: (self, factorsDict, transformedFactors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Stereoscope"
}

### items.artefacts.StillVehicleOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkAspect", 
    "_readConfig", 
    "activateWhenStillSec", 
    "transformFactors", 
    "updateFactorsDictWithTransformed", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### items.artefacts.StillVehicleOptionalDevice._checkAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StillVehicleOptionalDevice"
}

### items.artefacts.StillVehicleOptionalDevice._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StillVehicleOptionalDevice"
}

### items.artefacts.StillVehicleOptionalDevice.transformFactors

- Kind: method
- Signature: (self, level, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StillVehicleOptionalDevice"
}

### items.artefacts.StillVehicleOptionalDevice.updateFactorsDictWithTransformed

- Kind: method
- Signature: (self, factorsDict, transformedFactors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StillVehicleOptionalDevice"
}

### items.artefacts.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.StillVehicleOptionalDevice"
}

### items.artefacts.Stimulator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readConfig", 
    "crewLevelIncrease"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.Stimulator._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.Stimulator"
}

### items.artefacts.SupplySlotFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defineActiveValuesLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.SupplySlotFilter.defineActiveValuesLevel

- Kind: method
- Signature: (slotCategories, supplyCategories)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.SupplySlotFilter"
}

### items.artefacts.TTC_TOOLTIP_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CREW_MASTERY", 
    "EQUIPMENT", 
    "SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.TooltipConfigReader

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

### items.artefacts.TooltipConfigReader.initTooltipInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.TooltipConfigReader"
}

### items.artefacts.TooltipConfigReader.readTooltipInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.TooltipConfigReader"
}

### items.artefacts.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.artefacts.UpgradableExtraHealthReserve

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ExtraHealthReserve", 
    "items.artefacts.UpgradableItem"
  ]
}

### items.artefacts.UpgradableImprovedConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ImprovedConfiguration", 
    "items.artefacts.UpgradableItem"
  ]
}

### items.artefacts.UpgradableItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initDowngradeInfo", 
    "_initUpgradeInfo", 
    "_readConfig", 
    "_readUpgradableConfig", 
    "downgradeInfo", 
    "level", 
    "upgradeInfo"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### items.artefacts.UpgradableItem._initDowngradeInfo

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableItem._initUpgradeInfo

- Kind: method
- Signature: (self, xmlCtx, upgradeInfoSection, upgradedCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableItem._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableItem._readUpgradableConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableItem.downgradeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableItem.upgradeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradableItem"
}

### items.artefacts.UpgradableLowNoiseTracks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.LowNoiseTracks", 
    "items.artefacts.UpgradableItem"
  ]
}

### items.artefacts.UpgradableRotationMechanisms

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.RotationMechanisms", 
    "items.artefacts.UpgradableItem"
  ]
}

### items.artefacts.UpgradableStaticDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.StaticOptionalDevice", 
    "items.artefacts.UpgradableItem"
  ]
}

### items.artefacts.UpgradeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UpgradeInfo(upgradedCompDescr,)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "upgradedCompDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.artefacts.UpgradeInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradeInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UpgradeInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradeInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UpgradeInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradeInfo.upgradedCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradeInfo"
}

### items.artefacts.UpgradedExtraHealthReserve

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ExtraHealthReserve", 
    "items.artefacts.UpgradedItem"
  ]
}

### items.artefacts.UpgradedImprovedConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.ImprovedConfiguration", 
    "items.artefacts.UpgradedItem"
  ]
}

### items.artefacts.UpgradedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "downgradeInfo", 
    "level"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### items.artefacts.UpgradedItem.downgradeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradedItem"
}

### items.artefacts.UpgradedItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.UpgradedItem"
}

### items.artefacts.UpgradedLowNoiseTracks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.LowNoiseTracks", 
    "items.artefacts.UpgradedItem"
  ]
}

### items.artefacts.UpgradedRotationMechanisms

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.RotationMechanisms", 
    "items.artefacts.UpgradedItem"
  ]
}

### items.artefacts.UpgradedStaticDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "items.artefacts.StaticOptionalDevice", 
    "items.artefacts.UpgradedItem"
  ]
}

### items.artefacts.VEHICLE_TTC_ASPECTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "RANGE", 
    "WHEN_MOVING", 
    "WHEN_SIEGE", 
    "WHEN_STILL"
  ], 
  "bases": []
}

### items.artefacts.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### items.artefacts.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.Vector3"
}

### items.artefacts.VehicleDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 143, 
  "attribute_names": [
    "_VehicleDescriptor__activeGunShotIdx", 
    "_VehicleDescriptor__activeGunShotPosition", 
    "_VehicleDescriptor__activeTurretPos", 
    "_VehicleDescriptor__applyExternalData", 
    "_VehicleDescriptor__boundingRadius", 
    "_VehicleDescriptor__checkCompatibilityWithOptDevices", 
    "_VehicleDescriptor__computeWeight", 
    "_VehicleDescriptor__getChassisEffectNames", 
    "_VehicleDescriptor__getExtDataValue", 
    "_VehicleDescriptor__getIsHullAimingAvailable", 
    "_VehicleDescriptor__get_boundingRadius", 
    "_VehicleDescriptor__initFromCompactDescr", 
    "_VehicleDescriptor__installGun", 
    "_VehicleDescriptor__recoveryOriginalComponents", 
    "_VehicleDescriptor__selectBestHull", 
    "_VehicleDescriptor__selectTurretForGun", 
    "_VehicleDescriptor__setHullAndCall", 
    "_VehicleDescriptor__set_activeGunShotIndex", 
    "_VehicleDescriptor__set_activeGunShotPosition", 
    "_VehicleDescriptor__set_activeTurretPos", 
    "_VehicleDescriptor__updateAttributes", 
    "_customRoleSlotTypeId", 
    "_defaultMaxHealth", 
    "_maxHealth", 
    "_modifications", 
    "_optDevSlotsMap", 
    "_rebuildOptDevSlotsMap", 
    "_updateSupplySlots", 
    "activeGunShotIndex", 
    "activeGunShotPosition", 
    "activeTurretPosition", 
    "applyDescrModifyAttrs", 
    "applyModificationsAttrs", 
    "applyOptDevFactorsForAspect", 
    "applyOptionalDevicesMiscAttrs", 
    "battleModifiers", 
    "boundingRadius", 
    "camouflages", 
    "chassis", 
    "chassisCfg", 
    "clipReloadExtraName", 
    "computeBaseInvisibility", 
    "customRoleSlotTypeId", 
    "defaultMaxHealth", 
    "descrModifyAttrsApplied", 
    "engine", 
    "enhancements", 
    "extras", 
    "extrasDict", 
    "fuelTank", 
    "getComponentsByType", 
    "getCost", 
    "getDevices", 
    "getHitTesterManagers", 
    "getMaxRepairCost", 
    "getModificationsFilter", 
    "getOptDevSupplySlot", 
    "getPostProgressionDynAttrs", 
    "getPostProgressionModifications", 
    "getShot", 
    "getSlotPrefabs", 
    "gun", 
    "gunInstallations", 
    "gunReloadExtraName", 
    "hasAutoSiegeMode", 
    "hasBurnout", 
    "hasBurst", 
    "hasCharge", 
    "hasDualAccuracy", 
    "hasHydraulicChassis", 
    "hasRocketAcceleration", 
    "hasSiegeMode", 
    "hasSpeedometer", 
    "hasStagedJetBoosters", 
    "hasTag", 
    "hasTurboshaftEngine", 
    "hasWheeledDash", 
    "hull", 
    "installComponent", 
    "installCustomRoleSlot", 
    "installEnhancements", 
    "installModifications", 
    "installOptDevsSequence", 
    "installOptionalDevice", 
    "installTurret", 
    "isAutoShootGunVehicle", 
    "isDualgunVehicle", 
    "isHullAimingAvailable", 
    "isPitchHullAimingAvailable", 
    "isTrackWithinTrack", 
    "isTwinGunVehicle", 
    "isUnlimitedClipVehicle", 
    "isWheeledOnMoveRotation", 
    "isWheeledOnSpotRotation", 
    "isWheeledVehicle", 
    "isYawHullAimingAvailable", 
    "iterOptDevsWithSlots", 
    "keepPrereqs", 
    "level", 
    "makeCompactDescr", 
    "maxHealth", 
    "maxHullAimingPitch", 
    "mayInstallComponent", 
    "mayInstallOptDevsSequence", 
    "mayInstallOptionalDevice", 
    "mayInstallTurret", 
    "maySwapOptionalDevice", 
    "mechanicsParams", 
    "minHullAimingPitch", 
    "miscAttrs", 
    "modifications", 
    "name", 
    "objectSlots", 
    "observerPosOnChassis", 
    "observerPosOnTurret", 
    "onSiegeStateChanged", 
    "optionalDevices", 
    "physics", 
    "playerEmblems", 
    "playerInscriptions", 
    "prerequisites", 
    "radio", 
    "rebuildAttrs", 
    "removeOptionalDevice", 
    "role", 
    "rollingFriction", 
    "setCamouflage", 
    "setPlayerEmblem", 
    "setPlayerInscription", 
    "shootExtraName", 
    "shot", 
    "supplySlots", 
    "swapOptionalDevice", 
    "turret", 
    "turrets", 
    "type", 
    "visibilityCheckPoints", 
    "xphysics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__applyExternalData

- Kind: method
- Signature: (self, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices

- Kind: method
- Signature: (self, optDevicesLayouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__computeWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames

- Kind: method
- Signature: (self, effectGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__getExtDataValue

- Kind: method
- Signature: (self, extData, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__get_boundingRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__installGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__selectBestHull

- Kind: method
- Signature: (self, turrets, chassis)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__selectTurretForGun

- Kind: method
- Signature: (self, gunID, turretPositionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__setHullAndCall

- Kind: method
- Signature: (self, hullDescr, callable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex

- Kind: method
- Signature: (self, shotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition

- Kind: method
- Signature: (self, gunShotPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos

- Kind: method
- Signature: (self, turretPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._VehicleDescriptor__updateAttributes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._rebuildOptDevSlotsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor._updateSupplySlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.activeGunShotIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.activeGunShotPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.activeTurretPosition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.applyDescrModifyAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.applyModificationsAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.applyOptDevFactorsForAspect

- Kind: method
- Signature: (self, factors, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.applyOptionalDevicesMiscAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.boundingRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.chassisCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.clipReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.computeBaseInvisibility

- Kind: method
- Signature: (self, crewFactor, camouflageId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.customRoleSlotTypeId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.defaultMaxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getComponentsByType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getCost

- Kind: method
- Signature: (self, itemPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getHitTesterManagers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getMaxRepairCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getModificationsFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getOptDevSupplySlot

- Kind: method
- Signature: (self, optDevCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getPostProgressionDynAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getPostProgressionModifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getShot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.gunReloadExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasAutoSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasBurnout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasBurst

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasDualAccuracy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasHydraulicChassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasRocketAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasSiegeMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasStagedJetBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasTurboshaftEngine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.hasWheeledDash

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installCustomRoleSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installEnhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.installTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isAutoShootGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isDualgunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isPitchHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isTwinGunVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isUnlimitedClipVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isWheeledOnMoveRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isWheeledOnSpotRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isWheeledVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.isYawHullAimingAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.iterOptDevsWithSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.keepPrereqs

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.maxHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.mayInstallComponent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.mayInstallOptDevsSequence

- Kind: method
- Signature: (self, optDevSequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.mayInstallOptionalDevice

- Kind: method
- Signature: (self, compactDescr, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.mayInstallTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.maySwapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.minHullAimingPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.modifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.onSiegeStateChanged

- Kind: method
- Signature: (self, siegeMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.prerequisites

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.rebuildAttrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.removeOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.rollingFriction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.setCamouflage

- Kind: method
- Signature: (self, position, camouflageID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.setPlayerEmblem

- Kind: method
- Signature: (self, position, emblemID, startTime, durationDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.setPlayerInscription

- Kind: method
- Signature: (self, position, inscriptionID, startTime, durationDays, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.shootExtraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleDescriptor.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleDescriptor"
}

### items.artefacts.VehicleFactorsXmlReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_VehicleFactorsXmlReader__readerImpl", 
    "readFactors"
  ], 
  "bases": [
    "items.artefacts.CommonXmlSectionReader"
  ]
}

### items.artefacts.VehicleFactorsXmlReader.readFactors

- Kind: method
- Signature: (xmlCtx, section, subsection_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFactorsXmlReader"
}

### items.artefacts.VehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_checkCompatibility", 
    "_getSubFilters", 
    "_getSubFiltersForVehType", 
    "_readVehicleFilterInfo", 
    "checkCompatibility", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithVehType", 
    "compatibleNations", 
    "getLevelRange", 
    "readVehicleFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts.VehicleFilter._checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter._getSubFilters

- Kind: method
- Signature: (filters, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter._getSubFiltersForVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter._readVehicleFilterInfo

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter.checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter.checkCompatibilityWithComponents

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter.checkCompatibilityWithVehType

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter.compatibleNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter.getLevelRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VehicleFilter.readVehicleFilter

- Kind: method
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VehicleFilter"
}

### items.artefacts.VisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_exportSlotsToVSE", 
    "_readConfig", 
    "isActivationConfirmed", 
    "visualScript"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.artefacts.VisualScriptEquipment._exportSlotsToVSE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VisualScriptEquipment"
}

### items.artefacts.VisualScriptEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VisualScriptEquipment"
}

### items.artefacts.VisualScriptEquipment.isActivationConfirmed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts.VisualScriptEquipment"
}

### items.artefacts._APPLICATION_POSITION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.artefacts._ArtefactFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "inActive", 
    "inInstalled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts._ArtefactFilter.inActive

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts._ArtefactFilter"
}

### items.artefacts._ArtefactFilter.inInstalled

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts._ArtefactFilter"
}

### items.artefacts._OptionalDeviceFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "checkCompatibility", 
    "checkCompatibilityWithDevice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.artefacts._OptionalDeviceFilter.checkCompatibility

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts._OptionalDeviceFilter"
}

### items.artefacts._OptionalDeviceFilter.checkCompatibilityWithDevice

- Kind: method
- Signature: (self, optionalDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.artefacts._OptionalDeviceFilter"
}

### items.artefacts._readPriceForOperation

- Kind: function
- Signature: (xmlCtx, section, opType, opKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts._readReuseParams

- Kind: function
- Signature: (xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts._readStun

- Kind: function
- Signature: (xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts._readTags

- Kind: function
- Signature: (xmlCtx, section, subsectionName, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.findall

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.getVehicleFilters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.readKpi

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.readVisualScriptSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.artefacts.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- items.artefacts.ATTACK_REASON — DECLARES_METHOD → items.artefacts.ATTACK_REASON.getIndex (Runtime class dictionary)
- items.artefacts.ATTACK_REASON — DECLARES_METHOD → items.artefacts.ATTACK_REASON.getValue (Runtime class dictionary)
- items.artefacts.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.AdditiveBattleBooster — DECLARES_METHOD → items.artefacts.AdditiveBattleBooster._readLevelConfig (Runtime class dictionary)
- items.artefacts.AdditiveBattleBooster — DECLARES_METHOD → items.artefacts.AdditiveBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.AdditiveBattleBooster — INHERITS → items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.artefacts.Afterburning — DECLARES_METHOD → items.artefacts.Afterburning._readConfig (Runtime class dictionary)
- items.artefacts.Afterburning — DECLARES_METHOD → items.artefacts.Afterburning.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Afterburning — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.AoeEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.ArcadeEquipmentConfigReader — DECLARES_METHOD → items.artefacts.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- items.artefacts.ArcadeEquipmentConfigReader — DECLARES_METHOD → items.artefacts.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- items.artefacts.ArcadeEquipmentConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.AreaMarkerConfigReader — DECLARES_METHOD → items.artefacts.AreaMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- items.artefacts.AreaMarkerConfigReader — DECLARES_METHOD → items.artefacts.AreaMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- items.artefacts.AreaMarkerConfigReader — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment — DECLARES_METHOD → items.artefacts.AreaOfEffectEquipment._readActionConfig (Runtime class dictionary)
- items.artefacts.AreaOfEffectEquipment — DECLARES_METHOD → items.artefacts.AreaOfEffectEquipment._readConfig (Runtime class dictionary)
- items.artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.EffectsConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.MarkersConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.AreaOfEffectEquipment — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.AreaShow — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.ArenaAimLimits — DECLARES_METHOD → items.artefacts.ArenaAimLimits._readConfig (Runtime class dictionary)
- items.artefacts.ArenaAimLimits — DECLARES_METHOD → items.artefacts.ArenaAimLimits.readConfig (Runtime class dictionary)
- items.artefacts.ArenaAimLimits — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact._getExportParamsDict (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact._readBasicConfig (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact._readConfig (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact._readExportParams (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact._readWeight (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.checkCompatibilityWithActiveOther (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.checkCompatibilityWithComponents (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.checkCompatibilityWithOther (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.checkCompatibilityWithVehicle (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.compatibleNations (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.extraName (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.getVehicleFilter (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.init (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.removeItem (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.updatePrice (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_METHOD → items.artefacts.Artefact.weightOnVehicle (Runtime class dictionary)
- items.artefacts.Artefact — DECLARES_PROPERTY → items.artefacts.Artefact.archetype (Runtime property descriptor)
- items.artefacts.Artefact — DECLARES_PROPERTY → items.artefacts.Artefact.groupName (Runtime property descriptor)
- items.artefacts.Artefact — DECLARES_PROPERTY → items.artefacts.Artefact.isAvatarEquipment (Runtime property descriptor)
- items.artefacts.Artefact — DECLARES_PROPERTY → items.artefacts.Artefact.tooltipParams (Runtime property descriptor)
- items.artefacts.Artefact — DECLARES_PROPERTY → items.artefacts.Artefact.tooltipSection (Runtime property descriptor)
- items.artefacts.Artefact — INHERITS → items.basic_item.BasicItem (Runtime class __bases__)
- items.artefacts.ArtilleryConfigReader — DECLARES_METHOD → items.artefacts.ArtilleryConfigReader.initArtillerySlots (Runtime class dictionary)
- items.artefacts.ArtilleryConfigReader — DECLARES_METHOD → items.artefacts.ArtilleryConfigReader.readArtilleryConfig (Runtime class dictionary)
- items.artefacts.ArtilleryConfigReader — INHERITS → items.artefacts.AreaMarkerConfigReader (Runtime class __bases__)
- items.artefacts.AttackArtilleryFortEquipment — DECLARES_METHOD → items.artefacts.AttackArtilleryFortEquipment._AttackArtilleryFortEquipment__readDamageVehicleAction (Runtime class dictionary)
- items.artefacts.AttackArtilleryFortEquipment — DECLARES_METHOD → items.artefacts.AttackArtilleryFortEquipment._readConfig (Runtime class dictionary)
- items.artefacts.AttackArtilleryFortEquipment — INHERITS → items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- items.artefacts.AttackBomberEquipment — INHERITS → items.artefacts.AreaOfEffectEquipment (Runtime class __bases__)
- items.artefacts.AttrsOperation — DECLARES_METHOD → items.artefacts.AttrsOperation.updateDictWithAttribute (Runtime class dictionary)
- items.artefacts.AttrsOperation — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.BaseMarkerConfigReader — DECLARES_METHOD → items.artefacts.BaseMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- items.artefacts.BaseMarkerConfigReader — DECLARES_METHOD → items.artefacts.BaseMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- items.artefacts.BaseMarkerConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.BasicItem — DECLARES_METHOD → items.artefacts.BasicItem._getDescription (Runtime class dictionary)
- items.artefacts.BasicItem — DECLARES_METHOD → items.artefacts.BasicItem.copy (Runtime class dictionary)
- items.artefacts.BasicItem — DECLARES_PROPERTY → items.artefacts.BasicItem.description (Runtime property descriptor)
- items.artefacts.BasicItem — DECLARES_PROPERTY → items.artefacts.BasicItem.itemTypeName (Runtime property descriptor)
- items.artefacts.BasicItem — DECLARES_PROPERTY → items.artefacts.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.artefacts.BasicItem — DECLARES_PROPERTY → items.artefacts.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.artefacts.BasicItem — DECLARES_PROPERTY → items.artefacts.BasicItem.shortUserString (Runtime property descriptor)
- items.artefacts.BasicItem — DECLARES_PROPERTY → items.artefacts.BasicItem.userString (Runtime property descriptor)
- items.artefacts.BasicItem — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.artefacts.BomberConfigReader — DECLARES_METHOD → items.artefacts.BomberConfigReader.initBomberSlots (Runtime class dictionary)
- items.artefacts.BomberConfigReader — DECLARES_METHOD → items.artefacts.BomberConfigReader.readBomberConfig (Runtime class dictionary)
- items.artefacts.BomberConfigReader — INHERITS → items.artefacts.PlaneConfigReader (Runtime class __bases__)
- items.artefacts.Bomber — DECLARES_METHOD → items.artefacts.Bomber._readConfig (Runtime class dictionary)
- items.artefacts.Bomber — INHERITS → items.artefacts.BomberConfigReader (Runtime class __bases__)
- items.artefacts.Bomber — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- items.artefacts.Bomber — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Bomber — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.BuffConfigReader — DECLARES_METHOD → items.artefacts.BuffConfigReader.initBuffSlots (Runtime class dictionary)
- items.artefacts.BuffConfigReader — DECLARES_METHOD → items.artefacts.BuffConfigReader.readBuffConfig (Runtime class dictionary)
- items.artefacts.BuffConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.CGFEquipmentItem — DECLARES_METHOD → items.artefacts.CGFEquipmentItem._readConfig (Runtime class dictionary)
- items.artefacts.CGFEquipmentItem — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.CamouflageNet — DECLARES_METHOD → items.artefacts.CamouflageNet._checkAspect (Runtime class dictionary)
- items.artefacts.CamouflageNet — DECLARES_METHOD → items.artefacts.CamouflageNet.extraName (Runtime class dictionary)
- items.artefacts.CamouflageNet — DECLARES_METHOD → items.artefacts.CamouflageNet.transformFactors (Runtime class dictionary)
- items.artefacts.CamouflageNet — DECLARES_METHOD → items.artefacts.CamouflageNet.updateFactorsDictWithTransformed (Runtime class dictionary)
- items.artefacts.CamouflageNet — DECLARES_PROPERTY → items.artefacts.CamouflageNet.competesBy (Runtime property descriptor)
- items.artefacts.CamouflageNet — INHERITS → items.artefacts.StillVehicleOptionalDevice (Runtime class __bases__)
- items.artefacts.Circle — DECLARES_METHOD → items.artefacts.Circle.readConfig (Runtime class dictionary)
- items.artefacts.Circle — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.CommonXmlSectionReader — DECLARES_METHOD → items.artefacts.CommonXmlSectionReader._CommonXmlSectionReader__createReaders (Runtime class dictionary)
- items.artefacts.CommonXmlSectionReader — DECLARES_METHOD → items.artefacts.CommonXmlSectionReader.read (Runtime class dictionary)
- items.artefacts.CommonXmlSectionReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.ConsumableArtillery — DECLARES_METHOD → items.artefacts.ConsumableArtillery._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableArtillery — INHERITS → items.artefacts.ArtilleryConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableArtillery — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableArtillery — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableArtillery — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableBomber — DECLARES_METHOD → items.artefacts.ConsumableBomber._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableBomber — INHERITS → items.artefacts.BomberConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableBomber — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableBomber — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableBomber — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableInspire — DECLARES_METHOD → items.artefacts.ConsumableInspire._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableInspire — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableInspire — INHERITS → items.artefacts.InspireConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableInspire — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableInspire — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableRecon — DECLARES_METHOD → items.artefacts.ConsumableRecon._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableRecon — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableRecon — INHERITS → items.artefacts.ReconConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableRecon — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableRecon — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableSmoke — DECLARES_METHOD → items.artefacts.ConsumableSmoke._readConfig (Runtime class dictionary)
- items.artefacts.ConsumableSmoke — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ConsumableSmoke — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableSmoke — INHERITS → items.artefacts.SmokeConfigReader (Runtime class __bases__)
- items.artefacts.ConsumableSmoke — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.CooldownConsumableConfigReader — DECLARES_METHOD → items.artefacts.CooldownConsumableConfigReader.initConsumableWithDeployTimeSlots (Runtime class dictionary)
- items.artefacts.CooldownConsumableConfigReader — DECLARES_METHOD → items.artefacts.CooldownConsumableConfigReader.readConsumableWithTimeConfig (Runtime class dictionary)
- items.artefacts.CooldownConsumableConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.CountableConsumableConfigReader — DECLARES_METHOD → items.artefacts.CountableConsumableConfigReader.initCountableConsumableSlots (Runtime class dictionary)
- items.artefacts.CountableConsumableConfigReader — DECLARES_METHOD → items.artefacts.CountableConsumableConfigReader.readCountableConsumableConfig (Runtime class dictionary)
- items.artefacts.CountableConsumableConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.DOTParams — DECLARES_METHOD → items.artefacts.DOTParams._readConfig (Runtime class dictionary)
- items.artefacts.DOTParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.child (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.childName (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.cleanName (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.copy (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.copyToZip (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.createSection (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.createSectionFromString (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.deleteSection (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.getFirstIndex (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.has_key (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.insertSection (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.isNameClean (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.items (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.keys (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.parentSection (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readBlob (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readBool (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readFloat (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readFloats (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readInt (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readInt64 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readInts (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readMatrix (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readString (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readStrings (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readVector2 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readVector2s (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readVector3 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readVector3s (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readVector4 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readVector4s (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readWideString (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.readWideStrings (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.rootSection (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.save (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.values (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.write (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeBlob (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeBool (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeFloat (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeFloats (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeInt (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeInt64 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeInts (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeMatrix (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeString (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeStrings (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeVector2 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeVector2s (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeVector3 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeVector3s (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeVector4 (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeWideString (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writeWideStrings (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_METHOD → items.artefacts.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asBinary (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asBlob (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asBool (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asFloat (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asInt (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asInt64 (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asMatrix (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asString (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asVector2 (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asVector3 (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asVector4 (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.asWideString (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.isAttribute (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.name (Runtime property descriptor)
- items.artefacts.DataSection — DECLARES_PROPERTY → items.artefacts.DataSection.references (Runtime property descriptor)
- items.artefacts.DataSection — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.artefacts.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.artefacts.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.artefacts.DowngradeInfo — DECLARES_METHOD → items.artefacts.DowngradeInfo._asdict (Runtime class dictionary)
- items.artefacts.DowngradeInfo — DECLARES_METHOD → items.artefacts.DowngradeInfo._make (Runtime class dictionary)
- items.artefacts.DowngradeInfo — DECLARES_METHOD → items.artefacts.DowngradeInfo._replace (Runtime class dictionary)
- items.artefacts.DowngradeInfo — DECLARES_PROPERTY → items.artefacts.DowngradeInfo.downgradedCompDescr (Runtime property descriptor)
- items.artefacts.DowngradeInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.artefacts.DynComponentsGroupEquipment — DECLARES_METHOD → items.artefacts.DynComponentsGroupEquipment._readConfig (Runtime class dictionary)
- items.artefacts.DynComponentsGroupEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment._readConfig (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment._readLevelConfig (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment.configContainCrewLevelIncrease (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment.doesDependOnOptionalDevice (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment.getLevelIDForVehicle (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment.getLevelParamsForDevice (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.DynamicEquipment — DECLARES_METHOD → items.artefacts.DynamicEquipment.updateVehicleAttrFactorsForLevel (Runtime class dictionary)
- items.artefacts.DynamicEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.EffectsConfigReader — DECLARES_METHOD → items.artefacts.EffectsConfigReader._readEffect (Runtime class dictionary)
- items.artefacts.EffectsConfigReader — DECLARES_METHOD → items.artefacts.EffectsConfigReader._readSequencesConfig (Runtime class dictionary)
- items.artefacts.EffectsConfigReader — DECLARES_METHOD → items.artefacts.EffectsConfigReader.initEffectsInformation (Runtime class dictionary)
- items.artefacts.EffectsConfigReader — DECLARES_METHOD → items.artefacts.EffectsConfigReader.readEffectConfig (Runtime class dictionary)
- items.artefacts.EffectsConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Enum — DECLARES_METHOD → items.artefacts.Enum._convert (Runtime class dictionary)
- items.artefacts.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.EpicArtillery — INHERITS → items.artefacts.ConsumableArtillery (Runtime class __bases__)
- items.artefacts.EpicBomber — INHERITS → items.artefacts.ConsumableBomber (Runtime class __bases__)
- items.artefacts.EpicEmptySlot — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.EpicInspire — DECLARES_METHOD → items.artefacts.EpicInspire._readConfig (Runtime class dictionary)
- items.artefacts.EpicInspire — INHERITS → items.artefacts.ConsumableInspire (Runtime class __bases__)
- items.artefacts.EpicRecon — INHERITS → items.artefacts.ConsumableRecon (Runtime class __bases__)
- items.artefacts.EpicSmoke — INHERITS → items.artefacts.ConsumableSmoke (Runtime class __bases__)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment._readBasicConfig (Runtime class dictionary)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment.extraName (Runtime class dictionary)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment.offload (Runtime class dictionary)
- items.artefacts.Equipment — DECLARES_METHOD → items.artefacts.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Equipment — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.ExportParamsTag — INHERITS → enum.Enum (Runtime class __bases__)
- items.artefacts.Extinguisher — DECLARES_METHOD → items.artefacts.Extinguisher._readConfig (Runtime class dictionary)
- items.artefacts.Extinguisher — DECLARES_METHOD → items.artefacts.Extinguisher.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Extinguisher — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.ExtraHealthReserve — DECLARES_METHOD → items.artefacts.ExtraHealthReserve.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.ExtraHealthReserve — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar — DECLARES_METHOD → items.artefacts.FLAvatarStealthRadar._readConfig (Runtime class dictionary)
- items.artefacts.FLAvatarStealthRadar — DECLARES_METHOD → items.artefacts.FLAvatarStealthRadar.readOverFactorsFromConfig (Runtime class dictionary)
- items.artefacts.FLAvatarStealthRadar — INHERITS → items.artefacts.CooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar — INHERITS → items.artefacts.InspireConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FLAvatarStealthRadar — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.FLPassiveEngineering — INHERITS → items.artefacts.PassiveEngineering (Runtime class __bases__)
- items.artefacts.FLRegenerationKit — DECLARES_METHOD → items.artefacts.FLRegenerationKit._readConfig (Runtime class dictionary)
- items.artefacts.FLRegenerationKit — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.FLRegenerationKit — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FLRegenerationKit — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.FactorBattleBooster — DECLARES_METHOD → items.artefacts.FactorBattleBooster._readLevelConfig (Runtime class dictionary)
- items.artefacts.FactorBattleBooster — DECLARES_METHOD → items.artefacts.FactorBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.FactorBattleBooster — INHERITS → items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.artefacts.FactorSkillBattleBooster — DECLARES_METHOD → items.artefacts.FactorSkillBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.FactorSkillBattleBooster — DECLARES_METHOD → items.artefacts.FactorSkillBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.FactorSkillBattleBooster — INHERITS → items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.FortConsumableInspire — INHERITS → items.artefacts.ConsumableInspire (Runtime class __bases__)
- items.artefacts.FrontLineMinefield — DECLARES_METHOD → items.artefacts.FrontLineMinefield._readConfig (Runtime class dictionary)
- items.artefacts.FrontLineMinefield — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield — INHERITS → items.artefacts.CooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.FrontLineMinefield — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- items.artefacts.FrontLineMinefield — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.Fuel — DECLARES_METHOD → items.artefacts.Fuel._readConfig (Runtime class dictionary)
- items.artefacts.Fuel — DECLARES_METHOD → items.artefacts.Fuel.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.Fuel — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.GroupSkillProcessorArgs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Grousers — DECLARES_METHOD → items.artefacts.Grousers._readConfig (Runtime class dictionary)
- items.artefacts.Grousers — DECLARES_METHOD → items.artefacts.Grousers.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.Grousers — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.HOTParams — DECLARES_METHOD → items.artefacts.HOTParams._readConfig (Runtime class dictionary)
- items.artefacts.HOTParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.HealPointConfigReader — DECLARES_METHOD → items.artefacts.HealPointConfigReader.initHealPointSlots (Runtime class dictionary)
- items.artefacts.HealPointConfigReader — DECLARES_METHOD → items.artefacts.HealPointConfigReader.readHealPointConfig (Runtime class dictionary)
- items.artefacts.HealPointConfigReader — INHERITS → items.artefacts.BuffConfigReader (Runtime class __bases__)
- items.artefacts.ImprovedConfiguration — DECLARES_METHOD → items.artefacts.ImprovedConfiguration._readConfig (Runtime class dictionary)
- items.artefacts.ImprovedConfiguration — DECLARES_METHOD → items.artefacts.ImprovedConfiguration.extraName (Runtime class dictionary)
- items.artefacts.ImprovedConfiguration — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.InspireConfigReader — DECLARES_METHOD → items.artefacts.InspireConfigReader.initInspireSlots (Runtime class dictionary)
- items.artefacts.InspireConfigReader — DECLARES_METHOD → items.artefacts.InspireConfigReader.readInspireConfig (Runtime class dictionary)
- items.artefacts.InspireConfigReader — INHERITS → items.artefacts.BuffConfigReader (Runtime class __bases__)
- items.artefacts.InvisibilityBattleBooster — DECLARES_METHOD → items.artefacts.InvisibilityBattleBooster._readLevelConfig (Runtime class dictionary)
- items.artefacts.InvisibilityBattleBooster — DECLARES_METHOD → items.artefacts.InvisibilityBattleBooster._updateVehicleAttrFactorsImpl (Runtime class dictionary)
- items.artefacts.InvisibilityBattleBooster — INHERITS → items.artefacts.DynamicEquipment (Runtime class __bases__)
- items.artefacts.LastEffortBattleBooster — DECLARES_METHOD → items.artefacts.LastEffortBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.LastEffortBattleBooster — DECLARES_METHOD → items.artefacts.LastEffortBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.LastEffortBattleBooster — INHERITS → items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.LevelBasedVisualScriptEquipment — DECLARES_METHOD → items.artefacts.LevelBasedVisualScriptEquipment._readConfig (Runtime class dictionary)
- items.artefacts.LevelBasedVisualScriptEquipment — DECLARES_METHOD → items.artefacts.LevelBasedVisualScriptEquipment.getRadiusBasedOnSkillLevel (Runtime class dictionary)
- items.artefacts.LevelBasedVisualScriptEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- items.artefacts.LevelsFactor — DECLARES_METHOD → items.artefacts.LevelsFactor._readFactorValues (Runtime class dictionary)
- items.artefacts.LevelsFactor — DECLARES_METHOD → items.artefacts.LevelsFactor.applyLevelToAttrsDict (Runtime class dictionary)
- items.artefacts.LevelsFactor — DECLARES_METHOD → items.artefacts.LevelsFactor.getActiveValue (Runtime class dictionary)
- items.artefacts.LevelsFactor — DECLARES_METHOD → items.artefacts.LevelsFactor.readLevelsFactor (Runtime class dictionary)
- items.artefacts.LevelsFactor — DECLARES_METHOD → items.artefacts.LevelsFactor.readTypelessLevelsFactor (Runtime class dictionary)
- items.artefacts.LevelsFactor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.artefacts.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.artefacts.LowNoiseTracks — DECLARES_METHOD → items.artefacts.LowNoiseTracks.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.LowNoiseTracks — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.MarkersConfigReader — DECLARES_METHOD → items.artefacts.MarkersConfigReader.initMarkers (Runtime class dictionary)
- items.artefacts.MarkersConfigReader — DECLARES_METHOD → items.artefacts.MarkersConfigReader.readMarkersConfig (Runtime class dictionary)
- items.artefacts.MarkersConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Markers — DECLARES_METHOD → items.artefacts.Markers.readConfig (Runtime class dictionary)
- items.artefacts.Markers — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Marker — DECLARES_METHOD → items.artefacts.Marker._validate (Runtime class dictionary)
- items.artefacts.Marker — DECLARES_METHOD → items.artefacts.Marker.readConfig (Runtime class dictionary)
- items.artefacts.Marker — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.MineParams — DECLARES_METHOD → items.artefacts.MineParams._readConfig (Runtime class dictionary)
- items.artefacts.MineParams — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Minefield — DECLARES_METHOD → items.artefacts.Minefield._readConfig (Runtime class dictionary)
- items.artefacts.Minefield — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.Minefield — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- items.artefacts.Minefield — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Minefield — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.OPT_DEV_TYPE_TAG — DECLARES_METHOD → items.artefacts.OPT_DEV_TYPE_TAG.checkTags (Runtime class dictionary)
- items.artefacts.OPT_DEV_TYPE_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice._defineFactorFor (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice._readBasicConfig (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice._readCategories (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice._readSpecFactorsFromConfig (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice._readTier (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice.defineActiveLevel (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice.defineActiveValueForSpecFactor (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice.extraName (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_METHOD → items.artefacts.OptionalDevice.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.groupName (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.isDeluxe (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.isModernized (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.isRegular (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.isTrophy (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.isUpgradable (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.isUpgraded (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.tier (Runtime property descriptor)
- items.artefacts.OptionalDevice — DECLARES_PROPERTY → items.artefacts.OptionalDevice.tierlessName (Runtime property descriptor)
- items.artefacts.OptionalDevice — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.OrderTypes — DECLARES_METHOD → items.artefacts.OrderTypes.values (Runtime class dictionary)
- items.artefacts.OrderTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- items.artefacts.OrderTypes — INHERITS → enum.Enum (Runtime class __bases__)
- items.artefacts.PassiveConsumable — DECLARES_METHOD → items.artefacts.PassiveConsumable._readConfig (Runtime class dictionary)
- items.artefacts.PassiveConsumable — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.PassiveConsumable — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.PassiveEngineering — DECLARES_METHOD → items.artefacts.PassiveEngineering._readConfig (Runtime class dictionary)
- items.artefacts.PassiveEngineering — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.PassiveEngineering — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.PedantBattleBooster — DECLARES_METHOD → items.artefacts.PedantBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.PedantBattleBooster — DECLARES_METHOD → items.artefacts.PedantBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.PedantBattleBooster — INHERITS → items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.PlaneConfigReader — DECLARES_METHOD → items.artefacts.PlaneConfigReader.initPlaneSlots (Runtime class dictionary)
- items.artefacts.PlaneConfigReader — DECLARES_METHOD → items.artefacts.PlaneConfigReader.readPlaneConfig (Runtime class dictionary)
- items.artefacts.PlaneConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.PoiArtilleryEquipment — DECLARES_METHOD → items.artefacts.PoiArtilleryEquipment._readConfig (Runtime class dictionary)
- items.artefacts.PoiArtilleryEquipment — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- items.artefacts.PoiArtilleryEquipment — INHERITS → items.artefacts.EffectsConfigReader (Runtime class __bases__)
- items.artefacts.PoiArtilleryEquipment — INHERITS → items.artefacts.PointVisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PoiIlluminationFlareEquipment — DECLARES_METHOD → items.artefacts.PoiIlluminationFlareEquipment._readConfig (Runtime class dictionary)
- items.artefacts.PoiIlluminationFlareEquipment — DECLARES_METHOD → items.artefacts.PoiIlluminationFlareEquipment.initMarkerInformation (Runtime class dictionary)
- items.artefacts.PoiIlluminationFlareEquipment — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- items.artefacts.PoiIlluminationFlareEquipment — INHERITS → items.artefacts.PointVisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PoiRadarEquipment — DECLARES_METHOD → items.artefacts.PoiRadarEquipment._readConfig (Runtime class dictionary)
- items.artefacts.PoiRadarEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- items.artefacts.PointVisualScriptEquipment — DECLARES_METHOD → items.artefacts.PointVisualScriptEquipment.isActivationConfirmed (Runtime class dictionary)
- items.artefacts.PointVisualScriptEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- items.artefacts.RageArtillery — DECLARES_METHOD → items.artefacts.RageArtillery._readConfig (Runtime class dictionary)
- items.artefacts.RageArtillery — INHERITS → items.artefacts.ArtilleryConfigReader (Runtime class __bases__)
- items.artefacts.RageArtillery — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.RageArtillery — INHERITS → items.artefacts.RageEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.RageBomber — DECLARES_METHOD → items.artefacts.RageBomber._readConfig (Runtime class dictionary)
- items.artefacts.RageBomber — INHERITS → items.artefacts.BomberConfigReader (Runtime class __bases__)
- items.artefacts.RageBomber — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.RageBomber — INHERITS → items.artefacts.RageEquipmentConfigReader (Runtime class __bases__)
- items.artefacts.RageEquipmentConfigReader — DECLARES_METHOD → items.artefacts.RageEquipmentConfigReader.initRageEquipmentSlots (Runtime class dictionary)
- items.artefacts.RageEquipmentConfigReader — DECLARES_METHOD → items.artefacts.RageEquipmentConfigReader.readRageEquipmentConfig (Runtime class dictionary)
- items.artefacts.RageEquipmentConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.ReconConfigReader — DECLARES_METHOD → items.artefacts.ReconConfigReader._ReconConfigReader__readEntitiesToSearch (Runtime class dictionary)
- items.artefacts.ReconConfigReader — DECLARES_METHOD → items.artefacts.ReconConfigReader.initReconSlots (Runtime class dictionary)
- items.artefacts.ReconConfigReader — DECLARES_METHOD → items.artefacts.ReconConfigReader.readReconConfig (Runtime class dictionary)
- items.artefacts.ReconConfigReader — INHERITS → items.artefacts.PlaneConfigReader (Runtime class __bases__)
- items.artefacts.RemovedRpmLimiter — DECLARES_METHOD → items.artefacts.RemovedRpmLimiter._readConfig (Runtime class dictionary)
- items.artefacts.RemovedRpmLimiter — DECLARES_METHOD → items.artefacts.RemovedRpmLimiter.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.RemovedRpmLimiter — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Repairkit — DECLARES_METHOD → items.artefacts.Repairkit._readConfig (Runtime class dictionary)
- items.artefacts.Repairkit — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.RotationMechanisms — DECLARES_METHOD → items.artefacts.RotationMechanisms._readConfig (Runtime class dictionary)
- items.artefacts.RotationMechanisms — DECLARES_METHOD → items.artefacts.RotationMechanisms.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.RotationMechanisms — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.artefacts.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.artefacts.SharedCooldownConsumableConfigReader — DECLARES_METHOD → items.artefacts.SharedCooldownConsumableConfigReader._readCooldownFactors (Runtime class dictionary)
- items.artefacts.SharedCooldownConsumableConfigReader — DECLARES_METHOD → items.artefacts.SharedCooldownConsumableConfigReader.initSharedCooldownConsumableSlots (Runtime class dictionary)
- items.artefacts.SharedCooldownConsumableConfigReader — DECLARES_METHOD → items.artefacts.SharedCooldownConsumableConfigReader.readSharedCooldownConsumableConfig (Runtime class dictionary)
- items.artefacts.SharedCooldownConsumableConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.SixthSenseBattleBooster — DECLARES_METHOD → items.artefacts.SixthSenseBattleBooster._readConfig (Runtime class dictionary)
- items.artefacts.SixthSenseBattleBooster — DECLARES_METHOD → items.artefacts.SixthSenseBattleBooster.updateCrewSkill (Runtime class dictionary)
- items.artefacts.SixthSenseBattleBooster — INHERITS → items.artefacts.SkillEquipment (Runtime class __bases__)
- items.artefacts.SkillEquipment — DECLARES_METHOD → items.artefacts.SkillEquipment._readConfig (Runtime class dictionary)
- items.artefacts.SkillEquipment — DECLARES_METHOD → items.artefacts.SkillEquipment.updateCrewSkill (Runtime class dictionary)
- items.artefacts.SkillEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.SkillProcessorArgs — DECLARES_METHOD → items.artefacts.SkillProcessorArgs._isZeroLevelActive (Runtime class dictionary)
- items.artefacts.SkillProcessorArgs — DECLARES_METHOD → items.artefacts.SkillProcessorArgs.isBoosterApplicable (Runtime class dictionary)
- items.artefacts.SkillProcessorArgs — DECLARES_METHOD → items.artefacts.SkillProcessorArgs.isSkillActive (Runtime class dictionary)
- items.artefacts.SkillProcessorArgs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.SmokeConfigReader — DECLARES_METHOD → items.artefacts.SmokeConfigReader._readAttrFactorMods (Runtime class dictionary)
- items.artefacts.SmokeConfigReader — DECLARES_METHOD → items.artefacts.SmokeConfigReader._readPostEffectTeams (Runtime class dictionary)
- items.artefacts.SmokeConfigReader — DECLARES_METHOD → items.artefacts.SmokeConfigReader.initSmokeSlots (Runtime class dictionary)
- items.artefacts.SmokeConfigReader — DECLARES_METHOD → items.artefacts.SmokeConfigReader.readSmokeConfig (Runtime class dictionary)
- items.artefacts.SmokeConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Smoke — DECLARES_METHOD → items.artefacts.Smoke._readConfig (Runtime class dictionary)
- items.artefacts.Smoke — INHERITS → items.artefacts.CountableConsumableConfigReader (Runtime class __bases__)
- items.artefacts.Smoke — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.Smoke — INHERITS → items.artefacts.SmokeConfigReader (Runtime class __bases__)
- items.artefacts.Smoke — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- items.artefacts.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.artefacts.StaticOptionalDevice — DECLARES_METHOD → items.artefacts.StaticOptionalDevice._readConfig (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice — DECLARES_METHOD → items.artefacts.StaticOptionalDevice._readFactorsFromConfig (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice — DECLARES_METHOD → items.artefacts.StaticOptionalDevice.defineAttrsDict (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice — DECLARES_METHOD → items.artefacts.StaticOptionalDevice.factorsContainCrewLevelIncrease (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice — DECLARES_METHOD → items.artefacts.StaticOptionalDevice.getFactorValue (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice — DECLARES_METHOD → items.artefacts.StaticOptionalDevice.updateVehicleDescrAttrs (Runtime class dictionary)
- items.artefacts.StaticOptionalDevice — INHERITS → items.artefacts.OptionalDevice (Runtime class __bases__)
- items.artefacts.Stereoscope — DECLARES_METHOD → items.artefacts.Stereoscope._checkAspect (Runtime class dictionary)
- items.artefacts.Stereoscope — DECLARES_METHOD → items.artefacts.Stereoscope._readConfig (Runtime class dictionary)
- items.artefacts.Stereoscope — DECLARES_METHOD → items.artefacts.Stereoscope.extraName (Runtime class dictionary)
- items.artefacts.Stereoscope — DECLARES_METHOD → items.artefacts.Stereoscope.transformFactors (Runtime class dictionary)
- items.artefacts.Stereoscope — DECLARES_METHOD → items.artefacts.Stereoscope.updateFactorsDictWithTransformed (Runtime class dictionary)
- items.artefacts.Stereoscope — INHERITS → items.artefacts.StillVehicleOptionalDevice (Runtime class __bases__)
- items.artefacts.StillVehicleOptionalDevice — DECLARES_METHOD → items.artefacts.StillVehicleOptionalDevice._checkAspect (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice — DECLARES_METHOD → items.artefacts.StillVehicleOptionalDevice._readConfig (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice — DECLARES_METHOD → items.artefacts.StillVehicleOptionalDevice.transformFactors (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice — DECLARES_METHOD → items.artefacts.StillVehicleOptionalDevice.updateFactorsDictWithTransformed (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice — DECLARES_METHOD → items.artefacts.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- items.artefacts.StillVehicleOptionalDevice — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.Stimulator — DECLARES_METHOD → items.artefacts.Stimulator._readConfig (Runtime class dictionary)
- items.artefacts.Stimulator — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts.SupplySlotFilter — DECLARES_METHOD → items.artefacts.SupplySlotFilter.defineActiveValuesLevel (Runtime class dictionary)
- items.artefacts.SupplySlotFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.TTC_TOOLTIP_SECTIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.TooltipConfigReader — DECLARES_METHOD → items.artefacts.TooltipConfigReader.initTooltipInformation (Runtime class dictionary)
- items.artefacts.TooltipConfigReader — DECLARES_METHOD → items.artefacts.TooltipConfigReader.readTooltipInformation (Runtime class dictionary)
- items.artefacts.TooltipConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.artefacts.UpgradableExtraHealthReserve — INHERITS → items.artefacts.ExtraHealthReserve (Runtime class __bases__)
- items.artefacts.UpgradableExtraHealthReserve — INHERITS → items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.UpgradableImprovedConfiguration — INHERITS → items.artefacts.ImprovedConfiguration (Runtime class __bases__)
- items.artefacts.UpgradableImprovedConfiguration — INHERITS → items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.UpgradableItem — DECLARES_METHOD → items.artefacts.UpgradableItem._initDowngradeInfo (Runtime class dictionary)
- items.artefacts.UpgradableItem — DECLARES_METHOD → items.artefacts.UpgradableItem._initUpgradeInfo (Runtime class dictionary)
- items.artefacts.UpgradableItem — DECLARES_METHOD → items.artefacts.UpgradableItem._readConfig (Runtime class dictionary)
- items.artefacts.UpgradableItem — DECLARES_METHOD → items.artefacts.UpgradableItem._readUpgradableConfig (Runtime class dictionary)
- items.artefacts.UpgradableItem — DECLARES_PROPERTY → items.artefacts.UpgradableItem.downgradeInfo (Runtime property descriptor)
- items.artefacts.UpgradableItem — DECLARES_PROPERTY → items.artefacts.UpgradableItem.level (Runtime property descriptor)
- items.artefacts.UpgradableItem — DECLARES_PROPERTY → items.artefacts.UpgradableItem.upgradeInfo (Runtime property descriptor)
- items.artefacts.UpgradableItem — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.UpgradableLowNoiseTracks — INHERITS → items.artefacts.LowNoiseTracks (Runtime class __bases__)
- items.artefacts.UpgradableLowNoiseTracks — INHERITS → items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.UpgradableRotationMechanisms — INHERITS → items.artefacts.RotationMechanisms (Runtime class __bases__)
- items.artefacts.UpgradableRotationMechanisms — INHERITS → items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.UpgradableStaticDevice — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.UpgradableStaticDevice — INHERITS → items.artefacts.UpgradableItem (Runtime class __bases__)
- items.artefacts.UpgradeInfo — DECLARES_METHOD → items.artefacts.UpgradeInfo._asdict (Runtime class dictionary)
- items.artefacts.UpgradeInfo — DECLARES_METHOD → items.artefacts.UpgradeInfo._make (Runtime class dictionary)
- items.artefacts.UpgradeInfo — DECLARES_METHOD → items.artefacts.UpgradeInfo._replace (Runtime class dictionary)
- items.artefacts.UpgradeInfo — DECLARES_PROPERTY → items.artefacts.UpgradeInfo.upgradedCompDescr (Runtime property descriptor)
- items.artefacts.UpgradeInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.artefacts.UpgradedExtraHealthReserve — INHERITS → items.artefacts.ExtraHealthReserve (Runtime class __bases__)
- items.artefacts.UpgradedExtraHealthReserve — INHERITS → items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.UpgradedImprovedConfiguration — INHERITS → items.artefacts.ImprovedConfiguration (Runtime class __bases__)
- items.artefacts.UpgradedImprovedConfiguration — INHERITS → items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.UpgradedItem — DECLARES_PROPERTY → items.artefacts.UpgradedItem.downgradeInfo (Runtime property descriptor)
- items.artefacts.UpgradedItem — DECLARES_PROPERTY → items.artefacts.UpgradedItem.level (Runtime property descriptor)
- items.artefacts.UpgradedItem — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- items.artefacts.UpgradedLowNoiseTracks — INHERITS → items.artefacts.LowNoiseTracks (Runtime class __bases__)
- items.artefacts.UpgradedLowNoiseTracks — INHERITS → items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.UpgradedRotationMechanisms — INHERITS → items.artefacts.RotationMechanisms (Runtime class __bases__)
- items.artefacts.UpgradedRotationMechanisms — INHERITS → items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.UpgradedStaticDevice — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- items.artefacts.UpgradedStaticDevice — INHERITS → items.artefacts.UpgradedItem (Runtime class __bases__)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.angle (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.cross2D (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.distSqrTo (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.distTo (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.dot (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.flatDistTo (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.getVector (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.isZero (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.list (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.normalise (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.scale (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.set (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.setPitchYaw (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.setVector (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.signedAngle (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_METHOD → items.artefacts.Vector3.tuple (Runtime class dictionary)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.isReference (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.length (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.lengthSquared (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.pitch (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.x (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.y (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.yaw (Runtime property descriptor)
- items.artefacts.Vector3 — DECLARES_PROPERTY → items.artefacts.Vector3.z (Runtime property descriptor)
- items.artefacts.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__applyExternalData (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__checkCompatibilityWithOptDevices (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__computeWeight (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__getChassisEffectNames (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__getExtDataValue (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__getIsHullAimingAvailable (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__get_boundingRadius (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__initFromCompactDescr (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__installGun (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__recoveryOriginalComponents (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__selectBestHull (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__selectTurretForGun (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__setHullAndCall (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotIndex (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeGunShotPosition (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__set_activeTurretPos (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._VehicleDescriptor__updateAttributes (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._rebuildOptDevSlotsMap (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor._updateSupplySlots (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.applyDescrModifyAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.applyModificationsAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.applyOptDevFactorsForAspect (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.applyOptionalDevicesMiscAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.computeBaseInvisibility (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getComponentsByType (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getCost (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getDevices (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getHitTesterManagers (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getMaxRepairCost (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getModificationsFilter (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getOptDevSupplySlot (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getPostProgressionDynAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getPostProgressionModifications (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getShot (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.getSlotPrefabs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.hasTag (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installComponent (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installCustomRoleSlot (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installEnhancements (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installModifications (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installOptDevsSequence (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.installTurret (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.iterOptDevsWithSlots (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.keepPrereqs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.makeCompactDescr (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.mayInstallComponent (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.mayInstallOptDevsSequence (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.mayInstallOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.mayInstallTurret (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.maySwapOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.onSiegeStateChanged (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.prerequisites (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.rebuildAttrs (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.removeOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.setCamouflage (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.setPlayerEmblem (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.setPlayerInscription (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_METHOD → items.artefacts.VehicleDescriptor.swapOptionalDevice (Runtime class dictionary)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.activeGunShotIndex (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.activeGunShotPosition (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.activeTurretPosition (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.boundingRadius (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.chassisCfg (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.clipReloadExtraName (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.customRoleSlotTypeId (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.defaultMaxHealth (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.gunReloadExtraName (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasAutoSiegeMode (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasBurnout (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasBurst (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasCharge (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasDualAccuracy (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasHydraulicChassis (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasRocketAcceleration (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasSiegeMode (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasSpeedometer (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasStagedJetBoosters (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasTurboshaftEngine (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.hasWheeledDash (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isAutoShootGunVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isDualgunVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isHullAimingAvailable (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isPitchHullAimingAvailable (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isTrackWithinTrack (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isTwinGunVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isUnlimitedClipVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isWheeledOnMoveRotation (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isWheeledOnSpotRotation (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isWheeledVehicle (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.isYawHullAimingAvailable (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.maxHealth (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.maxHullAimingPitch (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.minHullAimingPitch (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.modifications (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.objectSlots (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.role (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.rollingFriction (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — DECLARES_PROPERTY → items.artefacts.VehicleDescriptor.shootExtraName (Runtime property descriptor)
- items.artefacts.VehicleDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.VehicleFactorsXmlReader — DECLARES_METHOD → items.artefacts.VehicleFactorsXmlReader.readFactors (Runtime class dictionary)
- items.artefacts.VehicleFactorsXmlReader — INHERITS → items.artefacts.CommonXmlSectionReader (Runtime class __bases__)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter._checkCompatibility (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter._getSubFilters (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter._getSubFiltersForVehType (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter._readVehicleFilterInfo (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter.checkCompatibility (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter.checkCompatibilityWithComponents (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter.checkCompatibilityWithVehType (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter.compatibleNations (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter.getLevelRange (Runtime class dictionary)
- items.artefacts.VehicleFilter — DECLARES_METHOD → items.artefacts.VehicleFilter.readVehicleFilter (Runtime class dictionary)
- items.artefacts.VehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts.VisualScriptEquipment — DECLARES_METHOD → items.artefacts.VisualScriptEquipment._exportSlotsToVSE (Runtime class dictionary)
- items.artefacts.VisualScriptEquipment — DECLARES_METHOD → items.artefacts.VisualScriptEquipment._readConfig (Runtime class dictionary)
- items.artefacts.VisualScriptEquipment — DECLARES_METHOD → items.artefacts.VisualScriptEquipment.isActivationConfirmed (Runtime class dictionary)
- items.artefacts.VisualScriptEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.artefacts._ArtefactFilter — DECLARES_METHOD → items.artefacts._ArtefactFilter.inActive (Runtime class dictionary)
- items.artefacts._ArtefactFilter — DECLARES_METHOD → items.artefacts._ArtefactFilter.inInstalled (Runtime class dictionary)
- items.artefacts._ArtefactFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts._OptionalDeviceFilter — DECLARES_METHOD → items.artefacts._OptionalDeviceFilter.checkCompatibility (Runtime class dictionary)
- items.artefacts._OptionalDeviceFilter — DECLARES_METHOD → items.artefacts._OptionalDeviceFilter.checkCompatibilityWithDevice (Runtime class dictionary)
- items.artefacts._OptionalDeviceFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- items.artefacts — IMPORTS → helpers.i18n (Runtime module namespace reference)
- items.artefacts — IMPORTS → items (Runtime module namespace reference)
- items.artefacts — IMPORTS → items._xml (Runtime module namespace reference)
- items.artefacts — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.artefacts — IMPORTS → items.components.shared_components (Runtime module namespace reference)
- items.artefacts — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.artefacts — IMPORTS → nations (Runtime module namespace reference)
- items.artefacts — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:38Z | runtime_introspection | Read-only REPL inventory: 600 symbols and 646 relationships.
