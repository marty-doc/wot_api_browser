# gui.shared.gui_items.Tankman runtime API

- Module: gui.shared.gui_items.Tankman
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:51Z
- Symbols: 225
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.Tankman

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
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
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "header", 
      "qtyPrefix"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.setCrewBooks

- Kind: method
- Signature: (self, crewBooks, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "crewBooks", 
      "itemsCache"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 957, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.BaseBookConvertingFormatter.sortCrewBooks

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.BaseBookConvertingFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.CrewTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.shared.gui_items.Tankman.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.GUIItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "gui.shared.gui_items.Tankman.GUIItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 53, 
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
  "attribute_count": 2, 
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
  "attribute_count": 10, 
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
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 1, 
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
  "owner_class": "gui.shared.gui_items.Tankman.ItemsCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 3, 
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
  "attribute_count": 18, 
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
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.Tankman.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.RRLBonuses

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RRLBonuses(commBonus, brothersBonus, eqsBonus, optDevsBonus, penalty)

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.RRLBonuses._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RRLBonuses object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.RRLBonuses._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RRLBonuses object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.RRLBonuses", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 2, 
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
  "attribute_count": 9, 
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
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.gui_items.Tankman.SkillEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.SkillEquipment.updateCrewSkill

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.SkillEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.SkinInvData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 128, 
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "gui.shared.gui_items.Tankman.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 1, 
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
  "owner_class": "gui.shared.gui_items.Tankman.TankmenCollection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "item", 
      "nation", 
      "role", 
      "isInTank"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.TankmenComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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
  "attribute_count": 6, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "crew", 
      "skillName", 
      "tankmenSkillLevels", 
      "booster"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman._getSkillLevelWithIncrease

- Kind: function
- Signature: (booster, skillLevel, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "booster", 
      "skillLevel", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.calculateRankID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "startRoleLevel", 
      "freeXpValue", 
      "typeID", 
      "skills", 
      "freeSkills", 
      "lastSkillLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>", 
      "100"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.calculateRoleLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "startRoleLevel", 
      "freeXpValue", 
      "typeID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 2, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.Tankman.collectKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descriptor", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.crewMemberRealSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehicle", 
      "skillName", 
      "commonWithIncrease", 
      "skipIrrelevantState", 
      "shouldIncrease"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getBarracksIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getBattleBooster

- Kind: function
- Signature: (vehicle, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getBigIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getCrewSkinIconBig

- Kind: function
- Signature: (iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getDynIconName

- Kind: function
- Signature: (iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "iconName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getExtensionLessIconName

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getFirstUserName

- Kind: function
- Signature: (nationID, firstNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "firstNameID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getFullUserName

- Kind: function
- Signature: (nationID, firstNameID, lastNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "firstNameID", 
      "lastNameID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getIconName

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getLastUserName

- Kind: function
- Signature: (nationID, lastNameID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "lastNameID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getLoreDescr

- Kind: function
- Signature: (group, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "group", 
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getRankIconName

- Kind: function
- Signature: (nationID, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "rankID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getRankUserName

- Kind: function
- Signature: (nationID, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "rankID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getRoleUserName

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/role_presenter_helper.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getSkillStates

- Kind: function
- Signature: (skillName, skillRole, tankman, tdescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankman", 
      "tdescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getSpecialIconPath

- Kind: function
- Signature: (nationID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankman", 
      "proxy", 
      "customCrewName", 
      "level", 
      "tankmanRole"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.Tankman.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### gui.shared.gui_items.Tankman.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.Tankman.nationSortKeyByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "gui.shared.gui_items.Tankman.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.Tankman.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.sortTankmanRoles

- Kind: function
- Signature: (roles, rolesOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "roles", 
      "rolesOrder"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.tankmanPersonalSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tankman", 
      "skillName", 
      "booster", 
      "withIncrease", 
      "hasMaxSkillsInRole"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.Tankman.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T12:45:51Z | runtime_introspection | Read-only REPL inventory: 225 symbols and 190 relationships.
