# gui.goodies.demount_kit runtime API

- Module: gui.goodies.demount_kit
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:32Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.goodies.demount_kit

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DemountKit", 
    "GUI_ITEM_TYPE", 
    "IGoodiesCache", 
    "IItemsCache", 
    "dependency", 
    "getDemountKitForOptDevice", 
    "isDemountKitApplicableTo"
  ]
}

### gui.goodies.demount_kit.DemountKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "demountKitGuiType", 
    "demountKitType", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIcon", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### gui.goodies.demount_kit.DemountKit.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.demountKitGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.demountKitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.DemountKit.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.DemountKit.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.DemountKit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.DemountKit.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.DemountKit.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.DemountKit.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.DemountKit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.DemountKit.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.DemountKit.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.DemountKit"
}

### gui.goodies.demount_kit.GUI_ITEM_TYPE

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

### gui.goodies.demount_kit.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.goodies.demount_kit.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.IItemsCache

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

### gui.goodies.demount_kit.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.IItemsCache"
}

### gui.goodies.demount_kit.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IItemsCache", 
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

### gui.goodies.demount_kit.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IItemsCache", 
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

### gui.goodies.demount_kit.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.IItemsCache"
}

### gui.goodies.demount_kit.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IItemsCache", 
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

### gui.goodies.demount_kit.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.goodies.demount_kit.IItemsCache", 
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

### gui.goodies.demount_kit.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.goodies.demount_kit.IItemsCache"
}

### gui.goodies.demount_kit.getDemountKitForOptDevice

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/demount_kit.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.goodies.demount_kit.isDemountKitApplicableTo

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "optDevice"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/demount_kit.py", 
    "first_line": 8, 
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

- gui.goodies.demount_kit.DemountKit — DECLARES_METHOD → gui.goodies.demount_kit.DemountKit.formattedShortDescription (Runtime class dictionary)
- gui.goodies.demount_kit.DemountKit — DECLARES_METHOD → gui.goodies.demount_kit.DemountKit.getFormattedValue (Runtime class dictionary)
- gui.goodies.demount_kit.DemountKit — DECLARES_METHOD → gui.goodies.demount_kit.DemountKit.getFullNameForResource (Runtime class dictionary)
- gui.goodies.demount_kit.DemountKit — DECLARES_METHOD → gui.goodies.demount_kit.DemountKit.getIcon (Runtime class dictionary)
- gui.goodies.demount_kit.DemountKit — DECLARES_METHOD → gui.goodies.demount_kit.DemountKit.getOverlayType (Runtime class dictionary)
- gui.goodies.demount_kit.DemountKit — DECLARES_METHOD → gui.goodies.demount_kit.DemountKit.getSellPrice (Runtime class dictionary)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.bigIcon (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.demountKitGuiType (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.demountKitType (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.description (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.icon (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.iconInfo (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.intCD (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.inventoryCount (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.isForSale (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.itemTypeID (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.itemTypeName (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.longDescription (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.nationID (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.shortDescription (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — DECLARES_PROPERTY → gui.goodies.demount_kit.DemountKit.userName (Runtime property descriptor)
- gui.goodies.demount_kit.DemountKit — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- gui.goodies.demount_kit.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.clear (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.fini (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — DECLARES_METHOD → gui.goodies.demount_kit.IGoodiesCache.init (Runtime class dictionary)
- gui.goodies.demount_kit.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.goodies.demount_kit.IItemsCache — DECLARES_METHOD → gui.goodies.demount_kit.IItemsCache.fini (Runtime class dictionary)
- gui.goodies.demount_kit.IItemsCache — DECLARES_METHOD → gui.goodies.demount_kit.IItemsCache.init (Runtime class dictionary)
- gui.goodies.demount_kit.IItemsCache — DECLARES_METHOD → gui.goodies.demount_kit.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.goodies.demount_kit.IItemsCache — DECLARES_METHOD → gui.goodies.demount_kit.IItemsCache.update (Runtime class dictionary)
- gui.goodies.demount_kit.IItemsCache — DECLARES_PROPERTY → gui.goodies.demount_kit.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.goodies.demount_kit.IItemsCache — DECLARES_PROPERTY → gui.goodies.demount_kit.IItemsCache.items (Runtime property descriptor)
- gui.goodies.demount_kit.IItemsCache — DECLARES_PROPERTY → gui.goodies.demount_kit.IItemsCache.waitForSync (Runtime property descriptor)
- gui.goodies.demount_kit.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.goodies.demount_kit — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:32Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 47 relationships.
