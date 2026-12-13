# gui.shared.gui_items.dossier.achievements.abstract.historical runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.historical
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:06Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.historical

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Deprecated", 
    "HasVehiclesList", 
    "HistoricalAchievement", 
    "RegularAchievement", 
    "absolute_import"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.Deprecated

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

### gui.shared.gui_items.dossier.achievements.abstract.historical.Deprecated.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.Deprecated"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList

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

### gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList._sortKey

- Kind: method
- Signature: (cls, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList.hasVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LIST_NAME", 
    "_getVehiclesDescrsList"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ICON_DEFAULT", 
    "ICON_PATH_180X180", 
    "ICON_PATH_32X32", 
    "ICON_PATH_67X71", 
    "ICON_PATH_95X85", 
    "ICON_TYPE", 
    "_RegularAchievement__getPredefinedValue", 
    "_block", 
    "_compare", 
    "_getActualName", 
    "_getDoneStatus", 
    "_isDone", 
    "_isInDossier", 
    "_isValid", 
    "_lvlUpTotalValue", 
    "_lvlUpValue", 
    "_name", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readValue", 
    "_value", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getBigIcon", 
    "getBlock", 
    "getHugeIcon", 
    "getI18nValue", 
    "getIcon32x32", 
    "getIconName", 
    "getIcons", 
    "getLevelUpTotalValue", 
    "getLevelUpValue", 
    "getName", 
    "getNextLevelInfo", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getRecordName", 
    "getResourceName", 
    "getSection", 
    "getShowCondSeparator", 
    "getSmallIcon", 
    "getType", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "getUserWebDescription", 
    "getValue", 
    "getWeight", 
    "hasCounter", 
    "hasProgress", 
    "hasRibbon", 
    "isActive", 
    "isApproachable", 
    "isAvailableInQuest", 
    "isDone", 
    "isHidden", 
    "isInDossier", 
    "isValid", 
    "tryGetBigIcon", 
    "tryGetMediumIcon", 
    "tryGetSmallIcon"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._RegularAchievement__getPredefinedValue

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getIcon32x32

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getLevelUpTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getLevelUpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getShowCondSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.hasRibbon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isApproachable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.tryGetBigIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.tryGetMediumIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.tryGetSmallIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.historical.Deprecated — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.Deprecated — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HasVehiclesList — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.historical.HistoricalAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.historical.RegularAchievement — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:06Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 62 relationships.
