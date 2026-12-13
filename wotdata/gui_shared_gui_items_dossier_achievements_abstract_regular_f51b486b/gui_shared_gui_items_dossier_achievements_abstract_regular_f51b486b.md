# gui.shared.gui_items.dossier.achievements.abstract.regular runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.regular
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:07Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.regular

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "GUIItem", 
    "R", 
    "RECORD_MAX_VALUES", 
    "RegularAchievement", 
    "absolute_import", 
    "achievements", 
    "backport", 
    "cmp", 
    "dyn_or_num", 
    "i18n"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_compare", 
    "_intCD", 
    "_strCD", 
    "innationID", 
    "intCD", 
    "intCDO", 
    "itemTypeID", 
    "itemTypeName", 
    "itemsFactory", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "strCD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement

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

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._RegularAchievement__getPredefinedValue

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcon32x32

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getShowCondSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasRibbon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isApproachable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetBigIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetMediumIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetSmallIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.regular.dyn_or_num

- Kind: function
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

- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.regular.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.regular — IMPORTS → dossiers2.ui.achievements (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.regular — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.regular — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:07Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 64 relationships.
