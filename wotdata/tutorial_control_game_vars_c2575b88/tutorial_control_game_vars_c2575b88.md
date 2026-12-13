# tutorial.control.game_vars runtime API

- Module: tutorial.control.game_vars
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:58Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### tutorial.control.game_vars

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "CONDITION_STATE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOG_ERROR", 
    "_ITEM_STATES", 
    "_isAnyCrewSkillLearned", 
    "_isItemInInventory", 
    "_isItemInstalled", 
    "_isItemLevelEqual", 
    "_isItemMayInstall", 
    "_isItemMoneyEnough", 
    "_isItemPremium", 
    "_isItemSelected", 
    "_isItemUnlocked", 
    "_isItemXPEnough", 
    "_vehicleHasOptionalDevices", 
    "_vehicleHasRegularConsumables", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_techTreeDP", 
    "getItemByIntCD", 
    "getItemStateGetter", 
    "getUnlockedItems", 
    "getVehicleByIntCD", 
    "lfilter", 
    "long"
  ]
}

### tutorial.control.game_vars.CONDITION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "CREW_HAS_ANY_SKILL", 
    "EQUALS", 
    "GAME_ITEM_RELATE_STATE", 
    "GAME_ITEM_SIMPLE_STATE", 
    "HAS_OPTIONAL_DEVICES", 
    "HAS_REGULAR_CONSUMABLES", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LEVEL", 
    "MAY_INSTALL", 
    "MONEY_ENOUGH", 
    "PREMIUM", 
    "RANGE", 
    "SELECTED", 
    "UNDEFINED", 
    "UNLOCKED", 
    "XP_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.game_vars.GUI_ITEM_TYPE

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

### tutorial.control.game_vars.IItemsCache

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

### tutorial.control.game_vars.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.game_vars.IItemsCache"
}

### tutorial.control.game_vars.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isAnyCrewSkillLearned

- Kind: function
- Signature: (intCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemInInventory

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemInstalled

- Kind: function
- Signature: (itemCD, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemLevelEqual

- Kind: function
- Signature: (itemCD, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemMayInstall

- Kind: function
- Signature: (itemCD, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemMoneyEnough

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemPremium

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemSelected

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemUnlocked

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._isItemXPEnough

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._vehicleHasOptionalDevices

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars._vehicleHasRegularConsumables

- Kind: function
- Signature: (vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### tutorial.control.game_vars.getItemByIntCD

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars.getItemStateGetter

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars.getUnlockedItems

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars.getVehicleByIntCD

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.game_vars.lfilter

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

### tutorial.control.game_vars.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.control.game_vars.CONDITION_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.game_vars.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- tutorial.control.game_vars.IItemsCache — DECLARES_METHOD → tutorial.control.game_vars.IItemsCache.fini (Runtime class dictionary)
- tutorial.control.game_vars.IItemsCache — DECLARES_METHOD → tutorial.control.game_vars.IItemsCache.init (Runtime class dictionary)
- tutorial.control.game_vars.IItemsCache — DECLARES_METHOD → tutorial.control.game_vars.IItemsCache.onDisconnected (Runtime class dictionary)
- tutorial.control.game_vars.IItemsCache — DECLARES_METHOD → tutorial.control.game_vars.IItemsCache.update (Runtime class dictionary)
- tutorial.control.game_vars.IItemsCache — DECLARES_PROPERTY → tutorial.control.game_vars.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- tutorial.control.game_vars.IItemsCache — DECLARES_PROPERTY → tutorial.control.game_vars.IItemsCache.items (Runtime property descriptor)
- tutorial.control.game_vars.IItemsCache — DECLARES_PROPERTY → tutorial.control.game_vars.IItemsCache.waitForSync (Runtime property descriptor)
- tutorial.control.game_vars.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- tutorial.control.game_vars.long — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.game_vars — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- tutorial.control.game_vars — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:58Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 13 relationships.
