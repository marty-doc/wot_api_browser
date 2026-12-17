# web.web_client_api.shop.formatters runtime API

- Module: web.web_client_api.shop.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:39Z
- Symbols: 387
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 96, 
  "attribute_names": [
    "COLOR_TAG_CLOSE", 
    "COLOR_TAG_OPEN", 
    "CREW_SKILL_TO_KPI_NAME_MAP", 
    "Field", 
    "Formatter", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "KPI", 
    "R", 
    "RentType", 
    "SHOP_RENT_SEASON_TYPE_MAP", 
    "SHOP_RENT_TYPE_MAP", 
    "STORE_CONSTANTS", 
    "SeasonRentDuration", 
    "SlotCategories", 
    "Vehicle", 
    "_RENT_DURATION_MAP", 
    "_WHITESPACE_RE", 
    "_formatActionParams", 
    "_formatFloat", 
    "_formatImagePaths", 
    "_formatKPI", 
    "_formatOptDeviceCategories", 
    "_formatOptDeviceEffects", 
    "_formatPrice", 
    "_formatShortUserName", 
    "_formatTags", 
    "_formatTankmanIcons", 
    "_formatTankmanNames", 
    "_formatTankmanNationInfo", 
    "_formatTankmanRank", 
    "_formatTankmanRole", 
    "_formatTechName", 
    "_formatUserName", 
    "_formatVehicleComparingAvailability", 
    "_formatVehicleInfo", 
    "_formatVehicleNationChange", 
    "_formatVehicleOwnership", 
    "_formatVehicleRestore", 
    "_vehicleArtifactsFieldSet", 
    "_vehicleComponentsFieldSet", 
    "_vehicleOptDeviceFieldSet", 
    "absolute_import", 
    "backport", 
    "buyPriceField", 
    "decimal_round", 
    "dependency", 
    "descriptionField", 
    "first", 
    "formatValueToColorTag", 
    "getGroupByVehTypeCompactDescr", 
    "getShortUserName", 
    "getUserName", 
    "i18n", 
    "idField", 
    "imagesField", 
    "inventoryCountField", 
    "isValidVehicleForComparing", 
    "iterVehTypeCDsInNationGroup", 
    "kpiField", 
    "longDescriptionSpecialField", 
    "makeActionFormatter", 
    "makeBattleBoosterFormatter", 
    "makeBoosterFormatter", 
    "makeCrewBooksFormatter", 
    "makeCrewFormatter", 
    "makeCustomizationFormatter", 
    "makeDeviceFormatter", 
    "makeEquipmentFormatter", 
    "makeInstalledEnhancementsFormatter", 
    "makeInventoryEnhancementsFormatter", 
    "makeModuleFormatter", 
    "makePremiumPackFormatter", 
    "makeShellFormatter", 
    "makeShopTankmanFormatter", 
    "makeVehicleFormatter", 
    "nameField", 
    "namedtuple", 
    "nationField", 
    "nationNameField", 
    "nations", 
    "optDeviceCategoriesField", 
    "optDeviceEffectField", 
    "optDeviceGroupName", 
    "re", 
    "replaceImgPrefix", 
    "sellPriceField", 
    "shortDescriptionSpecialField", 
    "tagsField", 
    "techNameField", 
    "time_utils", 
    "typeField", 
    "typeNameField", 
    "typing", 
    "vehicles"
  ]
}

### web.web_client_api.shop.formatters.COLOR_TAG_CLOSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.shop.formatters.COLOR_TAG_OPEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.shop.formatters.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Field(name, getter)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "getter", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.shop.formatters.Field._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Field", 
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

### web.web_client_api.shop.formatters.Field._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Field object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Field", 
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

### web.web_client_api.shop.formatters.Field._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Field object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Field", 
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

### web.web_client_api.shop.formatters.Field.getter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.Field.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.Formatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Formatter__fields", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.formatters.Formatter.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Formatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "allowedFields"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.GUI_ITEM_TYPE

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

### web.web_client_api.shop.formatters.IItemsCache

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

### web.web_client_api.shop.formatters.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

### web.web_client_api.shop.formatters.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache", 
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

### web.web_client_api.shop.formatters.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache", 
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

### web.web_client_api.shop.formatters.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

### web.web_client_api.shop.formatters.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache", 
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

### web.web_client_api.shop.formatters.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache", 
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

### web.web_client_api.shop.formatters.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.IItemsCache"
}

### web.web_client_api.shop.formatters.ITEM_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 161, 
  "attribute_names": [
    "AMMOBAY_NAME", 
    "BATTLEABILITY_NAME", 
    "BATTLEBOOSTER_NAME", 
    "CHASSIS_DESC", 
    "CHASSIS_NAME", 
    "CHASSIS_TAGS", 
    "CREWSKINS_ITEMTYPE_COMMON", 
    "CREWSKINS_ITEMTYPE_EPIC", 
    "CREWSKINS_ITEMTYPE_RARE", 
    "CUSTOMIZATION_ATTACHMENT", 
    "CUSTOMIZATION_ATTACHMENT_RARITY", 
    "CUSTOMIZATION_CAMOUFLAGE", 
    "CUSTOMIZATION_DECAL", 
    "CUSTOMIZATION_EMBLEM", 
    "CUSTOMIZATION_ENUM", 
    "CUSTOMIZATION_INSCRIPTION", 
    "CUSTOMIZATION_MODIFICATION", 
    "CUSTOMIZATION_OUTFIT", 
    "CUSTOMIZATION_PAINT", 
    "CUSTOMIZATION_PERSONALNUMBER_1", 
    "CUSTOMIZATION_PERSONALNUMBER_2", 
    "CUSTOMIZATION_PERSONALNUMBER_3", 
    "CUSTOMIZATION_PLURAL_ATTACHMENT", 
    "CUSTOMIZATION_PLURAL_CAMOUFLAGE", 
    "CUSTOMIZATION_PLURAL_CUSTOMSTYLE", 
    "CUSTOMIZATION_PLURAL_DECAL", 
    "CUSTOMIZATION_PLURAL_EMBLEM", 
    "CUSTOMIZATION_PLURAL_ENUM", 
    "CUSTOMIZATION_PLURAL_INSCRIPTION", 
    "CUSTOMIZATION_PLURAL_MODIFICATION", 
    "CUSTOMIZATION_PLURAL_OUTFIT", 
    "CUSTOMIZATION_PLURAL_PAINT", 
    "CUSTOMIZATION_PLURAL_PERSONALNUMBER", 
    "CUSTOMIZATION_PLURAL_PROJECTIONDECAL", 
    "CUSTOMIZATION_PLURAL_STATTRACKER", 
    "CUSTOMIZATION_PLURAL_UNCUSTOMSTYLE", 
    "CUSTOMIZATION_PROJECTIONDECAL", 
    "CUSTOMIZATION_STATTRACKER", 
    "CUSTOMIZATION_STYLE", 
    "DUALGUN_NAME", 
    "ENGINE_DESC", 
    "ENGINE_NAME", 
    "ENGINE_TAGS", 
    "EQUIPMENT_DESC", 
    "EQUIPMENT_NAME", 
    "EQUIPMENT_TAGS", 
    "FUELTANK_NAME", 
    "FUEL_TANK_DESC", 
    "FUEL_TANK_NAME", 
    "FUEL_TANK_TAGS", 
    "GUN_DESC", 
    "GUN_NAME", 
    "GUN_TAGS", 
    "MARKER_IGR", 
    "OPTIONALDEVICE_DESC", 
    "OPTIONALDEVICE_NAME", 
    "OPTIONALDEVICE_TAGS", 
    "RADIO_DESC", 
    "RADIO_NAME", 
    "RADIO_TAGS", 
    "SHELL_DIMENSION_INCH", 
    "SHELL_DIMENSION_MM", 
    "SHELL_DIMENSION_SM", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_CR", 
    "SHELL_KINDSABBREVIATION_ARMOR_PIERCING_HE", 
    "SHELL_KINDSABBREVIATION_ENUM", 
    "SHELL_KINDSABBREVIATION_HIGH_EXPLOSIVE", 
    "SHELL_KINDSABBREVIATION_HOLLOW_CHARGE", 
    "SHELL_KINDS_ARMOR_PIERCING", 
    "SHELL_KINDS_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_HOLLOW_CHARGE", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_CR", 
    "SHELL_KINDS_UPPERCASE_ARMOR_PIERCING_HE", 
    "SHELL_KINDS_UPPERCASE_HIGH_EXPLOSIVE", 
    "SHELL_KINDS_UPPERCASE_HOLLOW_CHARGE", 
    "SHELL_NAME", 
    "SHOT_DESC", 
    "SHOT_NAME", 
    "SHOT_TAGS", 
    "SURVEYINGDEVICE_NAME", 
    "TANKMAN_GENDER_MAN", 
    "TANKMAN_GENDER_WOMAN", 
    "TANKMAN_ROLES_COMMANDER", 
    "TANKMAN_ROLES_DRIVER", 
    "TANKMAN_ROLES_ENUM", 
    "TANKMAN_ROLES_FEMALE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_FEMALE_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_FEMALE_RADIOMAN", 
    "TANKMAN_ROLES_GUNNER", 
    "TANKMAN_ROLES_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_COMMANDER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_DRIVER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_GUNNER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_LOADER", 
    "TANKMAN_ROLES_OBJECTIVECASE_UPPERCASE_RADIOMAN", 
    "TANKMAN_ROLES_POSSESSIVECASE_COMMANDER", 
    "TANKMAN_ROLES_POSSESSIVECASE_DRIVER", 
    "TANKMAN_ROLES_POSSESSIVECASE_GUNNER", 
    "TANKMAN_ROLES_POSSESSIVECASE_LOADER", 
    "TANKMAN_ROLES_POSSESSIVECASE_RADIOMAN", 
    "TANKMAN_ROLES_RADIOMAN", 
    "TANKMAN_SKILLS_ENUM", 
    "TANKMAN_SKILLS_MAIN", 
    "TANKMAN_SKILLS_TYPE_ENUM", 
    "TANKMAN_SKILLS_TYPE_PERK", 
    "TANKMAN_SKILLS_TYPE_PERK_COMMON", 
    "TANKMAN_SKILLS_TYPE_PERK_SHORT", 
    "TANKMAN_SKILLS_TYPE_SKILL", 
    "TANKMAN_SKILLS_TYPE_SKILL_SHORT", 
    "TANKMAN_SKILL_NOT_BE_USED", 
    "TRACK_NAME", 
    "TURRETROTATOR_NAME", 
    "TURRET_DESC", 
    "TURRET_NAME", 
    "TURRET_TAGS", 
    "TWINGUN_NAME", 
    "VEHICLE_DESC", 
    "VEHICLE_NAME", 
    "VEHICLE_TAGS_AT_SPG_DESC", 
    "VEHICLE_TAGS_AT_SPG_NAME", 
    "VEHICLE_TAGS_HEAVY_TANK_DESC", 
    "VEHICLE_TAGS_HEAVY_TANK_NAME", 
    "VEHICLE_TAGS_LIGHT_TANK_DESC", 
    "VEHICLE_TAGS_LIGHT_TANK_NAME", 
    "VEHICLE_TAGS_MEDIUM_TANK_DESC", 
    "VEHICLE_TAGS_MEDIUM_TANK_NAME", 
    "VEHICLE_TAGS_SPG_DESC", 
    "VEHICLE_TAGS_SPG_NAME", 
    "WHEEL_NAME", 
    "customization", 
    "customizationPlural", 
    "shell_kindsabbreviation", 
    "tankman_roles", 
    "tankman_skills", 
    "tankman_skills_type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.formatters.ITEM_TYPES.customization

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.ITEM_TYPES.customizationPlural

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.ITEM_TYPES.shell_kindsabbreviation

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.ITEM_TYPES.tankman_roles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.ITEM_TYPES.tankman_skills

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.ITEM_TYPES.tankman_skills_type

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.ITEM_TYPES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/ITEM_TYPES.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.formatters.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.KPI"
}

### web.web_client_api.shop.formatters.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.formatters.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.formatters.SeasonRentDuration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.formatters.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### web.web_client_api.shop.formatters.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.formatters.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.formatters.Vehicle"
}

### web.web_client_api.shop.formatters._formatActionParams

- Kind: function
- Signature: (actionInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatFloat

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatImagePaths

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatKPI

- Kind: function
- Signature: (kpiList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "kpiList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatOptDeviceCategories

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatOptDeviceEffects

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatPrice

- Kind: function
- Signature: (itemPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatShortUserName

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTags

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTankmanIcons

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTankmanNames

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTankmanNationInfo

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTankmanRank

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTankmanRole

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatTechName

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatUserName

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatVehicleComparingAvailability

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatVehicleInfo

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatVehicleNationChange

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatVehicleOwnership

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters._formatVehicleRestore

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.buyPriceField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.descriptionField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.formatValueToColorTag

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.getGroupByVehTypeCompactDescr

- Kind: function
- Signature: (vehTypeCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehTypeCompactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.getShortUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "textPrefix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "textPrefix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.idField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.imagesField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.inventoryCountField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.isValidVehicleForComparing

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestVehTypeCD"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.kpiField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.longDescriptionSpecialField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.makeActionFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeBattleBoosterFormatter

- Kind: function
- Signature: (fittedVehGetter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fittedVehGetter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeBoosterFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeCrewBooksFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeCrewFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeCustomizationFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeDeviceFormatter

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.shop.formatters.makeEquipmentFormatter

- Kind: function
- Signature: (fittedVehGetter=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fittedVehGetter"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeInstalledEnhancementsFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeInventoryEnhancementsFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeModuleFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makePremiumPackFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeShellFormatter

- Kind: function
- Signature: (includeCount=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "includeCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeShopTankmanFormatter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.makeVehicleFormatter

- Kind: function
- Signature: (includeInventoryFields=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "includeInventoryFields"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/web/web_client_api/shop/formatters.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.nameField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.namedtuple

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

### web.web_client_api.shop.formatters.nationField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.nationNameField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.optDeviceCategoriesField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.optDeviceEffectField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.optDeviceGroupName

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.replaceImgPrefix

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/func_utils.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.formatters.sellPriceField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.shortDescriptionSpecialField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.tagsField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.techNameField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.typeField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

### web.web_client_api.shop.formatters.typeNameField

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "getter", 
      "type": "__builtin__.function"
    }
  ], 
  "class": "web.web_client_api.shop.formatters.Field"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.shop.formatters.Field — DECLARES_METHOD → web.web_client_api.shop.formatters.Field._asdict (Runtime class dictionary)
- web.web_client_api.shop.formatters.Field — DECLARES_METHOD → web.web_client_api.shop.formatters.Field._make (Runtime class dictionary)
- web.web_client_api.shop.formatters.Field — DECLARES_METHOD → web.web_client_api.shop.formatters.Field._replace (Runtime class dictionary)
- web.web_client_api.shop.formatters.Field — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Field.getter (Runtime property descriptor)
- web.web_client_api.shop.formatters.Field — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Field.name (Runtime property descriptor)
- web.web_client_api.shop.formatters.Field — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.shop.formatters.Formatter — DECLARES_METHOD → web.web_client_api.shop.formatters.Formatter.format (Runtime class dictionary)
- web.web_client_api.shop.formatters.Formatter — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.formatters.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.formatters.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.formatters.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_METHOD → web.web_client_api.shop.formatters.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.formatters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.formatters.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.shop.formatters.IItemsCache — DECLARES_PROPERTY → web.web_client_api.shop.formatters.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.formatters.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.shop.formatters.ITEM_TYPES — DECLARES_METHOD → web.web_client_api.shop.formatters.ITEM_TYPES.customization (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES — DECLARES_METHOD → web.web_client_api.shop.formatters.ITEM_TYPES.customizationPlural (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES — DECLARES_METHOD → web.web_client_api.shop.formatters.ITEM_TYPES.shell_kindsabbreviation (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES — DECLARES_METHOD → web.web_client_api.shop.formatters.ITEM_TYPES.tankman_roles (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES — DECLARES_METHOD → web.web_client_api.shop.formatters.ITEM_TYPES.tankman_skills (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES — DECLARES_METHOD → web.web_client_api.shop.formatters.ITEM_TYPES.tankman_skills_type (Runtime class dictionary)
- web.web_client_api.shop.formatters.ITEM_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.KPI — DECLARES_METHOD → web.web_client_api.shop.formatters.KPI.getDescriptionR (Runtime class dictionary)
- web.web_client_api.shop.formatters.KPI — DECLARES_METHOD → web.web_client_api.shop.formatters.KPI.getLongDescriptionR (Runtime class dictionary)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.isDebuff (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.isPositive (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.name (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.situational (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.specValue (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.type (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.value (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — DECLARES_PROPERTY → web.web_client_api.shop.formatters.KPI.vehicleTypes (Runtime property descriptor)
- web.web_client_api.shop.formatters.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.SeasonRentDuration — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__createModules (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._buildCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._calcSellPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._compare (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._getDescriptor (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._getShortInfo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._parseCompDescr (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._parserOptDevs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle._sortByType (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.calcCrewBonuses (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.checkUndamagedState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.clearCustomState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.clearPostProgression (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.copyCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.createAppliedOutfits (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getAnchors (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getCrewWithSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getCustomState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getDisclaimerTag (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getExtraIconInfo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getGUIEmblemID (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getMechanics (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getNewC11nItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getOutfitComponent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getPerfectCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getRentPackage (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getShopIcon (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getSimilarCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getUnlocksDescr (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasBonusCamo (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasDisclaimer (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasLimitedRestore (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasLockMode (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.hasStyle (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.initCrew (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.installPostProgression (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.installPostProgressionItem (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isAutoEquipFull (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isAutoLoadFull (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isCustomStateSet (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isGroupReady (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isPreviewAllowed (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isRecentlyRestored (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isRestoreAvailable (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isRestorePossible (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isRoleSlotExists (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isRotationApplied (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.mayPurchase (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.mayRent (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.mayRestore (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.postProgressionAvailability (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.setCustomOutfit (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.setCustomState (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_METHOD → web.web_client_api.shop.formatters.Vehicle.setOutfits (Runtime class dictionary)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.activeInNationGroup (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.ammoMaxSize (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.ammoMinSize (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.battleAbilities (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.battleBoosters (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.bonuses (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.buyPrices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.canNotBeSold (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.canSell (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.canTradeIn (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.canTradeOff (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.chassis (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.clanLock (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.compactDescr (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.consumables (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.crew (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.crewIndices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.currentSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.dailyXPFactor (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.discountPercentage (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.engine (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.fuelTank (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.fullDescription (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.groupIDs (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.gun (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasBattleTurrets (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasConsumables (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasCrew (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasModulesToSelect (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasNationGroup (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasOptionalDevices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasRentPackages (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasShells (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.hasTurrets (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.health (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.icon (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.iconContour (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.iconSmall (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.iconUnique (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.iconUniqueLight (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.invID (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAlive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAmmoEmpty (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAmmoFull (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAutoEquip (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAutoLoad (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAutoRentStyle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAutoRepair (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAutoReturn (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isAwaitingBattle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isBroken (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isCollectible (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isCrewFull (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isCrewHidden (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isCrewLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isDisabled (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isDisabledForBuy (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isEarnCrystals (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isElite (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isEquipmentLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isEvent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isExternalRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isFavorite (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isFreeExchange (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isFreeXpReserve (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isFullyElite (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isInBattle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isInPrebattle (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isInUnit (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isModeHidden (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isObserver (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isOutfitLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isPostProgressionActive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isPostProgressionExists (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isPremium (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isPremiumIGR (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isPurchased (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isReadyToFight (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isRentAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isRentPromotion (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isRentable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isRented (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isRoleSlotActive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isScout (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isSeasonRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isSecret (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isSelected (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isSpecial (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isStorageHidden (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isTelecom (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isTelecomDealOver (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isTelecomRent (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isTradeInAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isUnique (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isUnrecoverable (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isWheeledTech (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isWotPlus (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.isXPToTman (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.lastCrew (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.level (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.lock (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.longUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.maxRentDuration (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.minRentDuration (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.minRentPrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.miscAttrs (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.modelState (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.modules (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.name (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.optDevices (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.outfits (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.postProgression (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.radio (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentCompensation (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentExpiryState (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentExpiryTime (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentLeftBattles (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentLeftTime (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentLeftWins (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentPackages (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentalIsActive (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rentalIsOver (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.repairCost (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.restorePrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.role (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.roleActions (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.roleActionsLabels (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.roleLabel (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rotationGroupIdx (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.rotationGroupNum (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.searchableShortUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.searchableUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.settings (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.setupLayouts (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.shells (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.shortUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.tags (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.tradeOffPrice (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.turret (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.type (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.typeBigIconResource (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.typeDescr (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.typeOfLockingArena (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.typeUserName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.unlockedBy (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.userName (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — DECLARES_PROPERTY → web.web_client_api.shop.formatters.Vehicle.xp (Runtime property descriptor)
- web.web_client_api.shop.formatters.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- web.web_client_api.shop.formatters — EXPOSES_RUNTIME_INSTANCE → web.web_client_api.shop.formatters.Field (Instance found in module global namespace)
- web.web_client_api.shop.formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → items.vehicles (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → nations (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → re (Runtime module namespace reference)
- web.web_client_api.shop.formatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:39Z | runtime_introspection | Read-only REPL inventory: 387 symbols and 346 relationships.
