# gui.shared.gui_items.dossier.achievements.simple_progress_achvs runtime API

- Module: gui.shared.gui_items.dossier.achievements.simple_progress_achvs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:09Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BeasthunterAchievement", 
    "BruteForceAchievement", 
    "Collector20Achievement", 
    "CrucialShotAchievement", 
    "Deprecated", 
    "FightingReconnaissanceAchievement", 
    "FireAndSteelAchievement", 
    "GeniusForWarAchievement", 
    "GuerrillaAchievement", 
    "HasVehiclesList", 
    "HeavyFireAchievement", 
    "IItemsCache", 
    "InfiltratorAchievement", 
    "MousebaneAchievement", 
    "PattonValleyAchievement", 
    "PrematureDetonationAchievement", 
    "PromisingFighterAchievement", 
    "PyromaniacAchievement", 
    "REQ_CRITERIA", 
    "RangerAchievement", 
    "ReliableComradeAchievement", 
    "SentinelAchievement", 
    "SimpleProgressAchievement", 
    "SinaiAchievement", 
    "TankwomenAchievement", 
    "WolfAmongSheepAchievement", 
    "_AB", 
    "absolute_import", 
    "dependency", 
    "getCollector20Config", 
    "getCollector20Requirements", 
    "getDossiersCache"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_Collector20Achievement__itemsCache", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_sortKey"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._sortKey

- Kind: method
- Signature: (cls, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._sortKey

- Kind: method
- Signature: (cls, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.hasVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readProgressValue", 
    "getNextLevelInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_readProgressValue"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement"
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs._AB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.getCollector20Config

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.getCollector20Requirements

- Kind: function
- Signature: (inventoryVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.simple_progress_achvs.getDossiersCache

- Kind: function
- Signature: ()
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

- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BeasthunterAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.BruteForceAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Collector20Achievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.CrucialShotAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.Deprecated — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FightingReconnaissanceAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.FireAndSteelAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GeniusForWarAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.GuerrillaAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HasVehiclesList — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.HeavyFireAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.InfiltratorAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.MousebaneAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PattonValleyAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PrematureDetonationAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PromisingFighterAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.PyromaniacAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.RangerAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.ReliableComradeAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SentinelAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SimpleProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.SinaiAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.TankwomenAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs.WolfAmongSheepAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.simple_progress_achvs — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:09Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 81 relationships.
