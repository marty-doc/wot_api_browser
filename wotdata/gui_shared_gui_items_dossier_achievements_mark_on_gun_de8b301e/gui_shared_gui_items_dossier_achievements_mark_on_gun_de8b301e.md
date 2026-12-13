# gui.shared.gui_items.dossier.achievements.mark_on_gun runtime API

- Module: gui.shared.gui_items.dossier.achievements.mark_on_gun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:08Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.mark_on_gun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MARK_ON_GUN", 
    "MarkOnGunAchievement", 
    "NATION_NAMES", 
    "RegularAchievement", 
    "_AB", 
    "absolute_import", 
    "backport", 
    "i18n", 
    "makeHtmlString", 
    "vehicles"
  ]
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MARK_ON_GUN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "IT_95X85", 
    "_MarkOnGunAchievement__damageRating", 
    "_MarkOnGunAchievement__getIconPath", 
    "_MarkOnGunAchievement__nationId", 
    "_getActualName", 
    "_readDamageRating", 
    "_readVehicleNationID", 
    "getDamageRating", 
    "getI18nValue", 
    "getIcons", 
    "getUserCondition", 
    "getVehicleNationID", 
    "setDamageRating", 
    "setVehicleNationID"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath

- Kind: method
- Signature: (self, dir_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readDamageRating

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readVehicleNationID

- Kind: method
- Signature: (cls, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getDamageRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getVehicleNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setDamageRating

- Kind: method
- Signature: (self, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setVehicleNationID

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement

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

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._RegularAchievement__getPredefinedValue

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcon32x32

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getShowCondSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasRibbon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isApproachable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetBigIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetMediumIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetSmallIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.mark_on_gun._AB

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

### gui.shared.gui_items.dossier.achievements.mark_on_gun.makeHtmlString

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

- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._MarkOnGunAchievement__getIconPath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement._readVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.getVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setDamageRating (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement.setVehicleNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.MarkOnGunAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.mark_on_gun.RegularAchievement — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.mark_on_gun — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.mark_on_gun — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.mark_on_gun — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:08Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 65 relationships.
