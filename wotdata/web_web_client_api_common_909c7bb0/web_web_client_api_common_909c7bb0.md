# web.web_client_api.common runtime API

- Module: web.web_client_api.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:29Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### web.web_client_api.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CompensationSpec", 
    "CompensationType", 
    "Enum", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "MONEY_UNDEFINED", 
    "SPA_ID_TYPES", 
    "ShopItemType", 
    "TManGender", 
    "TManLocation", 
    "VehicleOfferEntry", 
    "_Enum", 
    "absolute_import", 
    "getItemPackByGroupAndName", 
    "itertools", 
    "long", 
    "namedtuple", 
    "sanitizeResPath", 
    "unique"
  ]
}

### web.web_client_api.common.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.common.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.CompensationSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CompensationSpec(type, value, count)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "type", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.common.CompensationSpec._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CompensationSpec", 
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

### web.web_client_api.common.CompensationSpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CompensationSpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CompensationSpec", 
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

### web.web_client_api.common.CompensationSpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CompensationSpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.CompensationSpec", 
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

### web.web_client_api.common.CompensationSpec.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

### web.web_client_api.common.CompensationSpec.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

### web.web_client_api.common.CompensationSpec.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.CompensationSpec"
}

### web.web_client_api.common.CompensationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MONEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.common.Enum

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

### web.web_client_api.common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.Enum", 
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

### web.web_client_api.common.ItemPackEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.common.ItemPackEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.ItemPackEntry", 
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

### web.web_client_api.common.ItemPackEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemPackEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.ItemPackEntry", 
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

### web.web_client_api.common.ItemPackEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemPackEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.ItemPackEntry", 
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

### web.web_client_api.common.ItemPackEntry.compensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.iconSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackEntry.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.ItemPackEntry"
}

### web.web_client_api.common.ItemPackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.common.ItemPackTypeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.common.ShopItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTACHMENT", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "DECAL", 
    "DEVICE", 
    "EMBLEM", 
    "ENHANCEMENT", 
    "EQUIPMENT", 
    "INSCRIPTION", 
    "MODIFICATION", 
    "MODULE", 
    "PAINT", 
    "PREMIUM", 
    "PROJECTION_DECAL", 
    "SHELL", 
    "STYLE", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.common.TManGender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FEMALE", 
    "MALE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

### web.web_client_api.common.TManLocation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BARRACKS", 
    "DEMOBILIZED", 
    "NEWBIES", 
    "TANKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

### web.web_client_api.common.VehicleOfferEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleOfferEntry(id, eventType, rent, crew, name, label, left, buyPrice, bestOffer, buyParams, preferred)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bestOffer", 
    "buyParams", 
    "buyPrice", 
    "crew", 
    "eventType", 
    "id", 
    "label", 
    "left", 
    "name", 
    "preferred", 
    "rent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### web.web_client_api.common.VehicleOfferEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.VehicleOfferEntry", 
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

### web.web_client_api.common.VehicleOfferEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleOfferEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.VehicleOfferEntry", 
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

### web.web_client_api.common.VehicleOfferEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleOfferEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "web.web_client_api.common.VehicleOfferEntry", 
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

### web.web_client_api.common.VehicleOfferEntry.bestOffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.buyParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.buyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.eventType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.left

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.preferred

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common.VehicleOfferEntry.rent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.common.VehicleOfferEntry"
}

### web.web_client_api.common._Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### web.web_client_api.common._Enum.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.common._Enum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.getItemPackByGroupAndName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "group", 
      "name", 
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/common.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.long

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
  "attribute_count": 6, 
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

### web.web_client_api.common.namedtuple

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

### web.web_client_api.common.sanitizeResPath

- Kind: function
- Signature: (relPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "relPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/common.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.common.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- web.web_client_api.common.CONST_CONTAINER — DECLARES_METHOD → web.web_client_api.common.CONST_CONTAINER.ALL (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER — DECLARES_METHOD → web.web_client_api.common.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER — DECLARES_METHOD → web.web_client_api.common.CONST_CONTAINER.getIterator (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER — DECLARES_METHOD → web.web_client_api.common.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER — DECLARES_METHOD → web.web_client_api.common.CONST_CONTAINER.hasKey (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER — DECLARES_METHOD → web.web_client_api.common.CONST_CONTAINER.hasValue (Runtime class dictionary)
- web.web_client_api.common.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.common.CompensationSpec — DECLARES_METHOD → web.web_client_api.common.CompensationSpec._asdict (Runtime class dictionary)
- web.web_client_api.common.CompensationSpec — DECLARES_METHOD → web.web_client_api.common.CompensationSpec._make (Runtime class dictionary)
- web.web_client_api.common.CompensationSpec — DECLARES_METHOD → web.web_client_api.common.CompensationSpec._replace (Runtime class dictionary)
- web.web_client_api.common.CompensationSpec — DECLARES_PROPERTY → web.web_client_api.common.CompensationSpec.count (Runtime property descriptor)
- web.web_client_api.common.CompensationSpec — DECLARES_PROPERTY → web.web_client_api.common.CompensationSpec.type (Runtime property descriptor)
- web.web_client_api.common.CompensationSpec — DECLARES_PROPERTY → web.web_client_api.common.CompensationSpec.value (Runtime property descriptor)
- web.web_client_api.common.CompensationSpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.common.CompensationType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.Enum — DECLARES_METHOD → web.web_client_api.common.Enum._convert (Runtime class dictionary)
- web.web_client_api.common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.common.ItemPackEntry — DECLARES_METHOD → web.web_client_api.common.ItemPackEntry._asdict (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry — DECLARES_METHOD → web.web_client_api.common.ItemPackEntry._make (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry — DECLARES_METHOD → web.web_client_api.common.ItemPackEntry._replace (Runtime class dictionary)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.compensation (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.count (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.description (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.extra (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.groupID (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.iconSource (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.id (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.title (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — DECLARES_PROPERTY → web.web_client_api.common.ItemPackEntry.type (Runtime property descriptor)
- web.web_client_api.common.ItemPackEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.common.ItemPackTypeGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.ItemPackType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.ShopItemType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.common.TManGender — INHERITS → web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.common.TManLocation — INHERITS → web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.common.VehicleOfferEntry._asdict (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.common.VehicleOfferEntry._make (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_METHOD → web.web_client_api.common.VehicleOfferEntry._replace (Runtime class dictionary)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.bestOffer (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.buyParams (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.buyPrice (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.crew (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.eventType (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.id (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.label (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.left (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.name (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.preferred (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — DECLARES_PROPERTY → web.web_client_api.common.VehicleOfferEntry.rent (Runtime property descriptor)
- web.web_client_api.common.VehicleOfferEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.common._Enum — DECLARES_METHOD → web.web_client_api.common._Enum.hasValue (Runtime class dictionary)
- web.web_client_api.common._Enum — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.common.long — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.common — IMPORTS → itertools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:29Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 54 relationships.
