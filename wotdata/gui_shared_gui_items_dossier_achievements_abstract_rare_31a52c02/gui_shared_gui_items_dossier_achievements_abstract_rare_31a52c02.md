# gui.shared.gui_items.dossier.achievements.abstract.rare runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract.rare
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:07Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract.rare

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "IMAGE_TYPE", 
    "IRaresCache", 
    "RareAchievement", 
    "RegularAchievement", 
    "_AB", 
    "absolute_import", 
    "dependency", 
    "imghdr", 
    "uuid", 
    "validators"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IMAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IT_180X180", 
    "IT_67X71"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getAchievementImageUrl

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "SHOW_COUNTER", 
    "_rareID", 
    "_readValue", 
    "_requestImageID", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getIconName", 
    "getIcons", 
    "getRareID", 
    "getRecordName", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "hasCounter", 
    "isAvailableInQuest", 
    "rareAchievesCache", 
    "requestBigImageID", 
    "requestBigImagePath", 
    "requestImageID", 
    "requestImagePath"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._requestImageID

- Kind: method
- Signature: (self, imgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, rareID, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRareID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement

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

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._RegularAchievement__getPredefinedValue

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcon32x32

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getShowCondSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasRibbon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isApproachable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetBigIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetMediumIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetSmallIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.rare._AB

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.dossier.achievements.abstract.rare.IMAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getConditions (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getImageData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.getTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache.request (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.IRaresCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement._requestImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRareID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestBigImagePath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement.requestImagePath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RareAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.rare.RegularAchievement — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.rare — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare — IMPORTS → gui.shared.gui_items.dossier.achievements.validators (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare — IMPORTS → imghdr (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract.rare — IMPORTS → uuid (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:07Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 85 relationships.
