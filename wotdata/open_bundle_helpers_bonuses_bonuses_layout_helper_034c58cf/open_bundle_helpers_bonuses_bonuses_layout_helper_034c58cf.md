# open_bundle.helpers.bonuses.bonuses_layout_helper runtime API

- Module: open_bundle.helpers.bonuses.bonuses_layout_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:10:52Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### open_bundle.helpers.bonuses.bonuses_layout_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BonusesHelper", 
    "BonusesLayoutAttrs", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IntelligenceBlueprintBonus", 
    "NationalBlueprintBonus", 
    "TYPE_CHECKING", 
    "_BaseSubTypeGetter", 
    "_BaseValueGetter", 
    "_BlueprintValueGetter", 
    "_CurrenciesSubTypeGetter", 
    "_CustomizationSubTypeGetter", 
    "_CustomizationValueGetter", 
    "_GoodiesSubTypeGetter", 
    "_HelperTypes", 
    "_IntCDValueGetter", 
    "_ItemsSubTypeGetter", 
    "_LootBoxValueGetter", 
    "_SUBTYPE_GETTERS", 
    "_TankmanSubTypeGetter", 
    "_TankmanValueGetter", 
    "_TokenValueGetter", 
    "_VALUE_GETTERS", 
    "_VehiclesSubTypeGetter", 
    "_VehiclesValueGetter", 
    "_logger", 
    "absolute_import", 
    "first", 
    "getCustomizationItem", 
    "getRecruitInfo", 
    "getVehicleCDForIntelligence", 
    "getVehicleCDForNational", 
    "logging"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonus", 
      "getters", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.Enum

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

### open_bundle.helpers.bonuses.bonuses_layout_helper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.Enum", 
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

### open_bundle.helpers.bonuses.bonuses_layout_helper.GUI_ITEM_TYPE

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

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_HTML_TEMPLATE", 
    "_NationalBlueprintBonus__getNationID", 
    "_getDescription", 
    "_getFormattedMessage", 
    "_getWrapperType", 
    "_isFinalFragment", 
    "_localizedNationName", 
    "canPacked", 
    "formatBlueprintValue", 
    "formatUserNameValue", 
    "getBlueprintName", 
    "getBlueprintSpecialAlias", 
    "getBlueprintSpecialArgs", 
    "getBlueprintTooltipName", 
    "getImageCategory", 
    "getLabel", 
    "getLightViewModelData"
  ], 
  "bases": [
    "gui.server_events.bonuses.VehicleBlueprintBonus"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getFormattedMessage

- Kind: method
- Signature: (self, styleSubset, formattedValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleSubset", 
      "formattedValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getWrapperType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._isFinalFragment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._localizedNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.canPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatBlueprintValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatUserNameValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintTooltipName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getImageCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BlueprintValueGetter__transformKey", 
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey

- Kind: method
- Signature: (key, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CONSUMABLE", 
    "CREW_BATTLE_BOOSTER", 
    "DEMOUNT_KIT", 
    "DEVICE_BATTLE_BOOSTER", 
    "IMPROVED_DEVICE", 
    "LOCKED_3D_STYLE", 
    "LOCKED_STYLE", 
    "MENTORING_LICENSE", 
    "MODERNIZED_DEVICE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RENT", 
    "STIMULATOR", 
    "STYLE_3D", 
    "TANKWOMAN", 
    "TROPHY_DEVICE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getSubType"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter.getSubType

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter"
  ]
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter.getValue

- Kind: method
- Signature: (cls, bonus, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "open_bundle/scripts/client/open_bundle/helpers/bonuses/bonuses_layout_helper.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.first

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

### open_bundle.helpers.bonuses.bonuses_layout_helper.getCustomizationItem

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemId", 
      "customizationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.getVehicleCDForIntelligence

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### open_bundle.helpers.bonuses.bonuses_layout_helper.getVehicleCDForNational

- Kind: function
- Signature: (fragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fragmentCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/blueprints_requester.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper.getParameter (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.Enum — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.Enum._convert (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getDescription (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._getWrapperType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus._isFinalFragment (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.canPacked (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus.getImageCategory (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.IntelligenceBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._NationalBlueprintBonus__getNationID (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getDescription (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getFormattedMessage (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._getWrapperType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._isFinalFragment (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus._localizedNationName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.canPacked (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatBlueprintValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.formatUserNameValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialAlias (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintSpecialArgs (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getBlueprintTooltipName (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getImageCategory (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLabel (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus.getLightViewModelData (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper.NationalBlueprintBonus — INHERITS → gui.server_events.bonuses.VehicleBlueprintBonus (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter — INHERITS → __builtin__.object (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter._BlueprintValueGetter__transformKey (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._BlueprintValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CurrenciesSubTypeGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationSubTypeGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._CustomizationValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._GoodiesSubTypeGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes — INHERITS → __builtin__.str (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._HelperTypes — INHERITS → enum.Enum (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._IntCDValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._ItemsSubTypeGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._LootBoxValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanSubTypeGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TankmanValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._TokenValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter.getSubType (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesSubTypeGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseSubTypeGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter — DECLARES_METHOD → open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter.getValue (Runtime class dictionary)
- open_bundle.helpers.bonuses.bonuses_layout_helper._VehiclesValueGetter — INHERITS → open_bundle.helpers.bonuses.bonuses_layout_helper._BaseValueGetter (Runtime class __bases__)
- open_bundle.helpers.bonuses.bonuses_layout_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- open_bundle.helpers.bonuses.bonuses_layout_helper — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:10:52Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 74 relationships.
