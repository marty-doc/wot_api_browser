# advanced_achievements_client.items runtime API

- Module: advanced_achievements_client.items
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:53Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### advanced_achievements_client.items

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AchievementType", 
    "CumulativeAchievement", 
    "IItemsCache", 
    "IconPositions", 
    "IconSizeMap", 
    "RegularAchievement", 
    "SoftException", 
    "SteppedAchievement", 
    "UIConfigFields", 
    "VirtualStepAchievement", 
    "_BaseGuiAchievement", 
    "_Progress", 
    "_Rewards", 
    "absolute_import", 
    "createAchievement", 
    "division", 
    "getCache", 
    "getNonQuestBonuses", 
    "replace_none_kwargs", 
    "splitAdvancedAchievementsBonuses", 
    "sys", 
    "typing"
  ]
}

### advanced_achievements_client.items.AchievementType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CUMULATIVE", 
    "REGULAR", 
    "STEPPED", 
    "SUBCATEGORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advanced_achievements_client.items.CumulativeAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CumulativeAchievement__getChildIDs", 
    "_TYPE", 
    "getChildsIterator", 
    "getProgress", 
    "getScore"
  ], 
  "bases": [
    "advanced_achievements_client.items._BaseGuiAchievement"
  ]
}

### advanced_achievements_client.items.CumulativeAchievement._CumulativeAchievement__getChildIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

### advanced_achievements_client.items.CumulativeAchievement.getChildsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

### advanced_achievements_client.items.CumulativeAchievement.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

### advanced_achievements_client.items.CumulativeAchievement.getScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.CumulativeAchievement"
}

### advanced_achievements_client.items.IItemsCache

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

### advanced_achievements_client.items.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items.IItemsCache"
}

### advanced_achievements_client.items.IconPositions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOM", 
    "CENTER", 
    "TOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advanced_achievements_client.items.IconSizeMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "PERSONAL_MISSIONS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advanced_achievements_client.items.RegularAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getConditionID", 
    "getProgress"
  ], 
  "bases": [
    "advanced_achievements_client.items._BaseGuiAchievement"
  ]
}

### advanced_achievements_client.items.RegularAchievement.getChildsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.RegularAchievement"
}

### advanced_achievements_client.items.RegularAchievement.getConditionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.RegularAchievement"
}

### advanced_achievements_client.items.RegularAchievement.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.RegularAchievement"
}

### advanced_achievements_client.items.SoftException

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

### advanced_achievements_client.items.SteppedAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TYPE", 
    "getChildsIterator", 
    "getFakeAchievementForStage"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

### advanced_achievements_client.items.SteppedAchievement.getChildsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.SteppedAchievement"
}

### advanced_achievements_client.items.SteppedAchievement.getFakeAchievementForStage

- Kind: method
- Signature: (self, stageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.SteppedAchievement"
}

### advanced_achievements_client.items.UIConfigFields

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BACKGROUND", 
    "ICON_POSITION", 
    "ICON_SIZE_MAP", 
    "ORDER", 
    "STRING_KEY", 
    "THEME", 
    "TYPE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advanced_achievements_client.items.VirtualStepAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TYPE", 
    "_VirtualStepAchievement__realProgress", 
    "_VirtualStepAchievement__stepData", 
    "getFakeAchievementForStage", 
    "getNextOrLastStageID", 
    "getOwnScore", 
    "getProgress", 
    "getRewards"
  ], 
  "bases": [
    "advanced_achievements_client.items.RegularAchievement"
  ]
}

### advanced_achievements_client.items.VirtualStepAchievement.getFakeAchievementForStage

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

### advanced_achievements_client.items.VirtualStepAchievement.getNextOrLastStageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

### advanced_achievements_client.items.VirtualStepAchievement.getOwnScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

### advanced_achievements_client.items.VirtualStepAchievement.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

### advanced_achievements_client.items.VirtualStepAchievement.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items.VirtualStepAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_BaseGuiAchievement__dossierDescr", 
    "_FieldNames", 
    "_OWN_SCORE", 
    "_TYPE", 
    "_getDossier", 
    "_getOrder", 
    "_staticData", 
    "getBackground", 
    "getCategory", 
    "getChildsIterator", 
    "getCurrentStageID", 
    "getDisplayType", 
    "getFakeAchievementForStage", 
    "getID", 
    "getIconPosition", 
    "getIconSizeMap", 
    "getInheritorsIterator", 
    "getNextOrLastStageID", 
    "getOpenByUnlock", 
    "getOwnScore", 
    "getProgress", 
    "getRewards", 
    "getScore", 
    "getStringKey", 
    "getTheme", 
    "getTimeStamp", 
    "getType", 
    "getVehicle", 
    "isDeprecated", 
    "makeAchievement"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advanced_achievements_client.items._BaseGuiAchievement._getDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement._getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getBackground

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getChildsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getCurrentStageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getFakeAchievementForStage

- Kind: method
- Signature: (self, stageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getIconPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getIconSizeMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getInheritorsIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getNextOrLastStageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getOpenByUnlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getOwnScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getScore

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getStringKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getTheme

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getTimeStamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.isDeprecated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._BaseGuiAchievement.makeAchievement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._BaseGuiAchievement"
}

### advanced_achievements_client.items._Progress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "current", 
    "getAsPercent", 
    "isCompleted", 
    "total"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advanced_achievements_client.items._Progress.getAsPercent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._Progress"
}

### advanced_achievements_client.items._Progress.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._Progress"
}

### advanced_achievements_client.items._Rewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Rewards__bonuses", 
    "_Rewards__points", 
    "getBonuses", 
    "getPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advanced_achievements_client.items._Rewards.getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._Rewards"
}

### advanced_achievements_client.items._Rewards.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advanced_achievements_client.items._Rewards"
}

### advanced_achievements_client.items.createAchievement

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advanced_achievements_client.items.getCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advanced_achievements_client.items.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### advanced_achievements_client.items.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### advanced_achievements_client.items.splitAdvancedAchievementsBonuses

- Kind: function
- Signature: (bonuses)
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

- advanced_achievements_client.items.AchievementType — INHERITS → enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.CumulativeAchievement — DECLARES_METHOD → advanced_achievements_client.items.CumulativeAchievement._CumulativeAchievement__getChildIDs (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement — DECLARES_METHOD → advanced_achievements_client.items.CumulativeAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement — DECLARES_METHOD → advanced_achievements_client.items.CumulativeAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement — DECLARES_METHOD → advanced_achievements_client.items.CumulativeAchievement.getScore (Runtime class dictionary)
- advanced_achievements_client.items.CumulativeAchievement — INHERITS → advanced_achievements_client.items._BaseGuiAchievement (Runtime class __bases__)
- advanced_achievements_client.items.IItemsCache — DECLARES_METHOD → advanced_achievements_client.items.IItemsCache.fini (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache — DECLARES_METHOD → advanced_achievements_client.items.IItemsCache.init (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache — DECLARES_METHOD → advanced_achievements_client.items.IItemsCache.onDisconnected (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache — DECLARES_METHOD → advanced_achievements_client.items.IItemsCache.update (Runtime class dictionary)
- advanced_achievements_client.items.IItemsCache — DECLARES_PROPERTY → advanced_achievements_client.items.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advanced_achievements_client.items.IItemsCache — DECLARES_PROPERTY → advanced_achievements_client.items.IItemsCache.items (Runtime property descriptor)
- advanced_achievements_client.items.IItemsCache — DECLARES_PROPERTY → advanced_achievements_client.items.IItemsCache.waitForSync (Runtime property descriptor)
- advanced_achievements_client.items.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advanced_achievements_client.items.IconPositions — INHERITS → enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.IconSizeMap — INHERITS → enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.RegularAchievement — DECLARES_METHOD → advanced_achievements_client.items.RegularAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items.RegularAchievement — DECLARES_METHOD → advanced_achievements_client.items.RegularAchievement.getConditionID (Runtime class dictionary)
- advanced_achievements_client.items.RegularAchievement — DECLARES_METHOD → advanced_achievements_client.items.RegularAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items.RegularAchievement — INHERITS → advanced_achievements_client.items._BaseGuiAchievement (Runtime class __bases__)
- advanced_achievements_client.items.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- advanced_achievements_client.items.SteppedAchievement — DECLARES_METHOD → advanced_achievements_client.items.SteppedAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items.SteppedAchievement — DECLARES_METHOD → advanced_achievements_client.items.SteppedAchievement.getFakeAchievementForStage (Runtime class dictionary)
- advanced_achievements_client.items.SteppedAchievement — INHERITS → advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- advanced_achievements_client.items.UIConfigFields — INHERITS → enum.Enum (Runtime class __bases__)
- advanced_achievements_client.items.VirtualStepAchievement — DECLARES_METHOD → advanced_achievements_client.items.VirtualStepAchievement.getFakeAchievementForStage (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement — DECLARES_METHOD → advanced_achievements_client.items.VirtualStepAchievement.getNextOrLastStageID (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement — DECLARES_METHOD → advanced_achievements_client.items.VirtualStepAchievement.getOwnScore (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement — DECLARES_METHOD → advanced_achievements_client.items.VirtualStepAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement — DECLARES_METHOD → advanced_achievements_client.items.VirtualStepAchievement.getRewards (Runtime class dictionary)
- advanced_achievements_client.items.VirtualStepAchievement — INHERITS → advanced_achievements_client.items.RegularAchievement (Runtime class __bases__)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement._getDossier (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement._getOrder (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getBackground (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getCategory (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getChildsIterator (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getCurrentStageID (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getDisplayType (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getFakeAchievementForStage (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getID (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getIconPosition (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getIconSizeMap (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getInheritorsIterator (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getNextOrLastStageID (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getOpenByUnlock (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getOwnScore (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getProgress (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getRewards (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getScore (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getStringKey (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getTheme (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getTimeStamp (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getType (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.getVehicle (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_METHOD → advanced_achievements_client.items._BaseGuiAchievement.makeAchievement (Runtime class dictionary)
- advanced_achievements_client.items._BaseGuiAchievement — DECLARES_PROPERTY → advanced_achievements_client.items._BaseGuiAchievement.isDeprecated (Runtime property descriptor)
- advanced_achievements_client.items._BaseGuiAchievement — INHERITS → __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items._Progress — DECLARES_METHOD → advanced_achievements_client.items._Progress.getAsPercent (Runtime class dictionary)
- advanced_achievements_client.items._Progress — DECLARES_METHOD → advanced_achievements_client.items._Progress.isCompleted (Runtime class dictionary)
- advanced_achievements_client.items._Progress — INHERITS → __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items._Rewards — DECLARES_METHOD → advanced_achievements_client.items._Rewards.getBonuses (Runtime class dictionary)
- advanced_achievements_client.items._Rewards — DECLARES_METHOD → advanced_achievements_client.items._Rewards.getPoints (Runtime class dictionary)
- advanced_achievements_client.items._Rewards — INHERITS → __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- advanced_achievements_client.items — IMPORTS → sys (Runtime module namespace reference)
- advanced_achievements_client.items — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:14Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 66 relationships.
