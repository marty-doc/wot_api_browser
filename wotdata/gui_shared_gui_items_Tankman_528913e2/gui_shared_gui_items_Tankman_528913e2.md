# gui.shared.gui_items.Tankman runtime API

- Module: gui.shared.gui_items.Tankman
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:18Z
- Symbols: 225
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.Tankman

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 96, 
  "attribute_names": [
    "BROTHERHOOD_SKILL_NAME", 
    "BaseBookConvertingFormatter", 
    "CrewTypes", 
    "Enum", 
    "GUIItem", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDEX", 
    "HasStrCD", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "ItemsCollection", 
    "MAP", 
    "MAX_ROLE_LEVEL", 
    "MAX_SKILL_LEVEL", 
    "NO_CREW_SKIN_ID", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NPS", 
    "OrderedDict", 
    "R", 
    "RRLBonuses", 
    "RealRoleLevel", 
    "SKILLS", 
    "SKILLS_BY_ROLES", 
    "SKILLS_BY_ROLES_ORDERED", 
    "SKILLS_BY_ROLES_ST", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SkillEquipment", 
    "SkinInvData", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "Tankman", 
    "TankmenCollection", 
    "TankmenComparator", 
    "Target", 
    "UNLEARNABLE_SKILLS", 
    "_boostSkill", 
    "_getSkillLevelWithIncrease", 
    "absolute_import", 
    "backport", 
    "calculateRankID", 
    "calculateRoleLevel", 
    "chain", 
    "cmp", 
    "collectKpi", 
    "copy", 
    "crewMemberRealSkillLevel", 
    "dependency", 
    "division", 
    "findFirst", 
    "getBarracksIconPath", 
    "getBattleBooster", 
    "getBigIconPath", 
    "getCrewSkinIconBig", 
    "getDynIconName", 
    "getExtensionLessIconName", 
    "getFirstUserName", 
    "getFullUserName", 
    "getIconName", 
    "getLastUserName", 
    "getLoreDescr", 
    "getRankIconName", 
    "getRankUserName", 
    "getRoleUserName", 
    "getSkillStates", 
    "getSpecialIconPath", 
    "getTankmanSkill", 
    "i18n", 
    "isSkillLearnt", 
    "iteritems", 
    "lfilter", 
    "listvalues", 
    "namedtuple", 
    "nationSortKeyByIndex", 
    "range", 
    "replaceHyphenToUnderscore", 
    "skills_constants", 
    "sortTankmanRoles", 
    "tankmanPersonalSkillLevel", 
    "tankmen", 
    "tankmen_cfg", 
    "time", 
    "typing", 
    "vehicles", 
    "viewitems"
  ]
}

### gui.shared.gui_items.Tankman.BROTHERHOOD_SKILL_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BaseBookConvertingFormatter__crewBooks", 
    "getTextMessage", 
    "setCrewBooks", 
    "sortCrewBooks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.getTextMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
}

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.setCrewBooks

- Kind: method
- Signature: (self, crewBooks, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
}

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.sortCrewBooks

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter"
}

### gui.shared.gui_items.Tankman.CrewTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.Tankman.Enum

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

### gui.shared.gui_items.Tankman.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Enum"
}

### gui.shared.gui_items.Tankman.GUIItem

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

### gui.shared.gui_items.Tankman.GUIItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.innationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.intCDO

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUIItem.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem"
}

### gui.shared.gui_items.Tankman.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.Tankman.HasStrCD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "strCD", 
    "strCompactDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.Tankman.HasStrCD.strCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.HasStrCD"
}

### gui.shared.gui_items.Tankman.IItemsCache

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

### gui.shared.gui_items.Tankman.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache"
}

### gui.shared.gui_items.Tankman.ItemsCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.gui_items.Tankman.ItemsCollection.filter

- Kind: method
- Signature: (self, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.ItemsCollection"
}

### gui.shared.gui_items.Tankman.MAX_ROLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.Tankman.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.Tankman.NO_CREW_SKIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.Tankman.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.Tankman.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.Tankman.NPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### gui.shared.gui_items.Tankman.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.shared.gui_items.Tankman.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict"
}

### gui.shared.gui_items.Tankman.RRLBonuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RRLBonuses(commBonus, brothersBonus, eqsBonus, optDevsBonus, penalty)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "brothersBonus", 
    "commBonus", 
    "eqsBonus", 
    "optDevsBonus", 
    "penalty"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.gui_items.Tankman.RRLBonuses._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RRLBonuses object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RRLBonuses object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses.brothersBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses.commBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses.eqsBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses.optDevsBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RRLBonuses.penalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses"
}

### gui.shared.gui_items.Tankman.RealRoleLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "bonuses", 
    "lvl"
  ], 
  "bases": [
    "gui.shared.gui_items.Tankman.RealRoleLevel"
  ]
}

### gui.shared.gui_items.Tankman.RealRoleLevel.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RealRoleLevel"
}

### gui.shared.gui_items.Tankman.RealRoleLevel.lvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.RealRoleLevel"
}

### gui.shared.gui_items.Tankman.SKILLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BROTHERHOOD", 
    "CAMOUFLAGE", 
    "COMMANDER_ENEMY_SHOT_PREDICTOR", 
    "COMMANDER_SIXTH_SENSE", 
    "COMMANDER_TUTOR", 
    "DRIVER_BAD_ROADS_KING", 
    "GUNNER_ARMORER", 
    "GUNNER_RANCOROUS", 
    "REPAIR"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.gui_items.Tankman.SKILL_EFFICIENCY_UNTRAINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.Tankman.SkillEquipment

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

### gui.shared.gui_items.Tankman.SkillEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.SkillEquipment"
}

### gui.shared.gui_items.Tankman.SkillEquipment.updateCrewSkill

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.SkillEquipment"
}

### gui.shared.gui_items.Tankman.SkinInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ITEMS", 
    "OUTFITS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.Tankman.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 136, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.Tankman.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.Tankman"
}

### gui.shared.gui_items.Tankman.TankmenCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_filterItem"
  ], 
  "bases": [
    "gui.shared.gui_items.ItemsCollection"
  ]
}

### gui.shared.gui_items.Tankman.TankmenCollection._filterItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.TankmenCollection"
}

### gui.shared.gui_items.Tankman.TankmenComparator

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

### gui.shared.gui_items.Tankman.Target

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "SKILLS_TRAINING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.gui_items.Tankman._boostSkill

- Kind: function
- Signature: (crew, skillName, tankmenSkillLevels, booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman._getSkillLevelWithIncrease

- Kind: function
- Signature: (booster, skillLevel, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.calculateRankID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.calculateRoleLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.Tankman.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.collectKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.crewMemberRealSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getBarracksIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getBattleBooster

- Kind: function
- Signature: (vehicle, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getBigIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getCrewSkinIconBig

- Kind: function
- Signature: (iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getDynIconName

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getExtensionLessIconName

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getFirstUserName

- Kind: function
- Signature: (nationID, firstNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getFullUserName

- Kind: function
- Signature: (nationID, firstNameID, lastNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getIconName

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getLastUserName

- Kind: function
- Signature: (nationID, lastNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getLoreDescr

- Kind: function
- Signature: (group, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getRankIconName

- Kind: function
- Signature: (nationID, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getRankUserName

- Kind: function
- Signature: (nationID, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getRoleUserName

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getSkillStates

- Kind: function
- Signature: (skillName, skillRole, tankman, tdescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getSpecialIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.nationSortKeyByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.gui_items.Tankman.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

### gui.shared.gui_items.Tankman.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

### gui.shared.gui_items.Tankman.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

### gui.shared.gui_items.Tankman.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

### gui.shared.gui_items.Tankman.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

### gui.shared.gui_items.Tankman.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.Tankman.range"
}

### gui.shared.gui_items.Tankman.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.sortTankmanRoles

- Kind: function
- Signature: (roles, rolesOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.tankmanPersonalSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.Tankman.viewitems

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

- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter — DECLARES_METHOD → gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.getTextMessage (Runtime class dictionary)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter — DECLARES_METHOD → gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.setCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter — DECLARES_METHOD → gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.sortCrewBooks (Runtime class dictionary)
- gui.shared.gui_items.Tankman.BaseBookConvertingFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.CrewTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Enum — DECLARES_METHOD → gui.shared.gui_items.Tankman.Enum._convert (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_METHOD → gui.shared.gui_items.Tankman.GUIItem._compare (Runtime class dictionary)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.innationID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.intCD (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.intCDO (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.nationID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.nationName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.nationUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.GUIItem.strCD (Runtime property descriptor)
- gui.shared.gui_items.Tankman.GUIItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Tankman.HasStrCD — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.HasStrCD.strCD (Runtime property descriptor)
- gui.shared.gui_items.Tankman.HasStrCD — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.Tankman.IItemsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.Tankman.IItemsCache.init (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.Tankman.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_METHOD → gui.shared.gui_items.Tankman.IItemsCache.update (Runtime class dictionary)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.IItemsCache.items (Runtime property descriptor)
- gui.shared.gui_items.Tankman.IItemsCache — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.Tankman.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.gui_items.Tankman.ItemsCollection — DECLARES_METHOD → gui.shared.gui_items.Tankman.ItemsCollection.filter (Runtime class dictionary)
- gui.shared.gui_items.Tankman.ItemsCollection — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.clear (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.copy (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.items (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.keys (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.pop (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.update (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — DECLARES_METHOD → gui.shared.gui_items.Tankman.OrderedDict.values (Runtime class dictionary)
- gui.shared.gui_items.Tankman.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.gui_items.Tankman.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_METHOD → gui.shared.gui_items.Tankman.RRLBonuses._asdict (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_METHOD → gui.shared.gui_items.Tankman.RRLBonuses._make (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_METHOD → gui.shared.gui_items.Tankman.RRLBonuses._replace (Runtime class dictionary)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RRLBonuses.brothersBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RRLBonuses.commBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RRLBonuses.eqsBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RRLBonuses.optDevsBonus (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RRLBonuses.penalty (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RRLBonuses — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.gui_items.Tankman.RealRoleLevel — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RealRoleLevel.bonuses (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RealRoleLevel — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.RealRoleLevel.lvl (Runtime property descriptor)
- gui.shared.gui_items.Tankman.RealRoleLevel — INHERITS → gui.shared.gui_items.Tankman.RealRoleLevel (Runtime class __bases__)
- gui.shared.gui_items.Tankman.SKILLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.Tankman.SkillEquipment — DECLARES_METHOD → gui.shared.gui_items.Tankman.SkillEquipment._readConfig (Runtime class dictionary)
- gui.shared.gui_items.Tankman.SkillEquipment — DECLARES_METHOD → gui.shared.gui_items.Tankman.SkillEquipment.updateCrewSkill (Runtime class dictionary)
- gui.shared.gui_items.Tankman.SkillEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.Tankman.SkinInvData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_METHOD → gui.shared.gui_items.Tankman.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.Tankman.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.Tankman.TankmenCollection — DECLARES_METHOD → gui.shared.gui_items.Tankman.TankmenCollection._filterItem (Runtime class dictionary)
- gui.shared.gui_items.Tankman.TankmenCollection — INHERITS → gui.shared.gui_items.ItemsCollection (Runtime class __bases__)
- gui.shared.gui_items.Tankman.TankmenComparator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.Target — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.gui_items.Tankman.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.Tankman.range — DECLARES_METHOD → gui.shared.gui_items.Tankman.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.gui_items.Tankman.range — DECLARES_METHOD → gui.shared.gui_items.Tankman.range.count (Runtime class dictionary)
- gui.shared.gui_items.Tankman.range — DECLARES_METHOD → gui.shared.gui_items.Tankman.range.index (Runtime class dictionary)
- gui.shared.gui_items.Tankman.range — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.range.start (Runtime property descriptor)
- gui.shared.gui_items.Tankman.range — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.range.step (Runtime property descriptor)
- gui.shared.gui_items.Tankman.range — DECLARES_PROPERTY → gui.shared.gui_items.Tankman.range.stop (Runtime property descriptor)
- gui.shared.gui_items.Tankman.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.gui_items.Tankman — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → items.components.skills_constants (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → items.tankmen_cfg (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → time (Runtime module namespace reference)
- gui.shared.gui_items.Tankman — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:18Z | runtime_introspection | Read-only REPL inventory: 225 symbols and 190 relationships.
