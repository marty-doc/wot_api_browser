# gui.shared.utils.requesters.vehicle_items_getter runtime API

- Module: gui.shared.utils.requesters.vehicle_items_getter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:48Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.vehicle_items_getter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "DecalType", 
    "EQUIPMENT_TYPES", 
    "GUI_ITEM_TYPE", 
    "ItemsPrices", 
    "SoftException", 
    "_MODULES_GETTERS", 
    "_filterByNationAndEqType", 
    "_getAttachment", 
    "_getBattleAbilities", 
    "_getBattleBoosters", 
    "_getCamouflages", 
    "_getChassis", 
    "_getCrewBooks", 
    "_getCrewSkins", 
    "_getDecals", 
    "_getEmblems", 
    "_getEngines", 
    "_getEquipments", 
    "_getGuns", 
    "_getInscriptions", 
    "_getModifications", 
    "_getOptionalDevices", 
    "_getPaints", 
    "_getPersonalNumber", 
    "_getProjectionDecal", 
    "_getRadios", 
    "_getSequence", 
    "_getShells", 
    "_getStatTrackers", 
    "_getStyles", 
    "_getTurrets", 
    "_getVehicles", 
    "absolute_import", 
    "getItemsIterator", 
    "itervalues", 
    "nations", 
    "params", 
    "tankmen", 
    "vehicles", 
    "viewkeys", 
    "viewvalues"
  ]
}

### gui.shared.utils.requesters.vehicle_items_getter.DecalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.vehicle_items_getter.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.shared.utils.requesters.vehicle_items_getter.GUI_ITEM_TYPE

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

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_tuplePrice", 
    "copy", 
    "get", 
    "getCrystalPrice", 
    "getPrice", 
    "getPrices", 
    "getSpecialItemPrices", 
    "hasPriceIn", 
    "intersect", 
    "items", 
    "override", 
    "tryGetPrice", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices._tuplePrice

- Kind: method
- Signature: (priceInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getCrystalPrice

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrice

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrices

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getSpecialItemPrices

- Kind: method
- Signature: (self, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.hasPriceIn

- Kind: method
- Signature: (self, descriptor, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.intersect

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.override

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.tryGetPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.update

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices"
}

### gui.shared.utils.requesters.vehicle_items_getter.SoftException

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

### gui.shared.utils.requesters.vehicle_items_getter._filterByNationAndEqType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getAttachment

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getBattleAbilities

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getBattleBoosters

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getCamouflages

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getChassis

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getCrewBooks

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getCrewSkins

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getDecals

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getEmblems

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getEngines

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getEquipments

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getGuns

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getInscriptions

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getModifications

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getOptionalDevices

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getPaints

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getPersonalNumber

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getProjectionDecal

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getRadios

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getSequence

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getShells

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getStatTrackers

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getStyles

- Kind: function
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getTurrets

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter._getVehicles

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter.getItemsIterator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.requesters.vehicle_items_getter.viewvalues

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

- gui.shared.utils.requesters.vehicle_items_getter.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices._tuplePrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.copy (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.get (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getCrystalPrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getPrices (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.getSpecialItemPrices (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.hasPriceIn (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.intersect (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.items (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.override (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.tryGetPrice (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — DECLARES_METHOD → gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices.update (Runtime class dictionary)
- gui.shared.utils.requesters.vehicle_items_getter.ItemsPrices — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.shared.utils.requesters.vehicle_items_getter — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.utils.requesters.vehicle_items_getter — IMPORTS → gui.shared.items_parameters.params (Runtime module namespace reference)
- gui.shared.utils.requesters.vehicle_items_getter — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.utils.requesters.vehicle_items_getter — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.utils.requesters.vehicle_items_getter — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:48Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 22 relationships.
