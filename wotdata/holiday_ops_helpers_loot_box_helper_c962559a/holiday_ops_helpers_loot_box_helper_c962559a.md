# holiday_ops.helpers.loot_box_helper runtime API

- Module: holiday_ops.helpers.loot_box_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:21Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.loot_box_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "CrewBooksBonus", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "GUARANTEED_REWARD_GROUP_NAME", 
    "HOCurrency", 
    "HO_COIN_TOKEN", 
    "HO_RANDOM_RESOURCE", 
    "HO_TOYS", 
    "HO_TREE_COLORS", 
    "ItemsBonus", 
    "LootBoxHelper", 
    "SimpleBonus", 
    "Slot", 
    "ToyTypes", 
    "_convertToHORandom", 
    "_extractRandomToy", 
    "_stripSlotName", 
    "absolute_import", 
    "copy", 
    "defaultdict", 
    "getNonQuestBonuses", 
    "namedtuple", 
    "object", 
    "parseHORewards", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CrewBooksBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getItems", 
    "getLightViewModelData", 
    "getWrappedLootBoxesBonusList", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CrewBooksBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CrewBooksBonus"
}

### holiday_ops.helpers.loot_box_helper.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CurrentToyInfo"
}

### holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.CurrentToyInfo"
}

### holiday_ops.helpers.loot_box_helper.GUARANTEED_REWARD_GROUP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper.HO_COIN_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.HO_RANDOM_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.HO_TOYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.HO_TREE_COLORS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.ItemsBonus"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootBoxHelper__parseAllOfSection", 
    "_LootBoxHelper__parseOneOfSection", 
    "_LootBoxHelper__parseRawData", 
    "_LootBoxHelper__parseSlotSection", 
    "_plainSlots", 
    "getLootBoxBonuses"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData

- Kind: method
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper._plainSlots

- Kind: method
- Signature: (slots, convertToNyRandom)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.LootBoxHelper.getLootBoxBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.LootBoxHelper"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.SimpleBonus"
}

### holiday_ops.helpers.loot_box_helper.Slot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Slot(name, probability, bonuses)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "name", 
    "probability"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.helpers.loot_box_helper.Slot._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Slot object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Slot object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.Slot.probability

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.loot_box_helper.Slot"
}

### holiday_ops.helpers.loot_box_helper.ToyTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AIR_BALLOON", 
    "ALL", 
    "ATTRACTION", 
    "BALL", 
    "BRIDGE", 
    "CASTLE", 
    "COLOR_FIR", 
    "DECORATION", 
    "EXPOSITION", 
    "FERRIS_WHEEL", 
    "FLOOR", 
    "GARLAND", 
    "GARLAND_FAIR", 
    "GARLAND_FIR", 
    "GARLAND_INSTALLATION", 
    "GROUND_LIGHT", 
    "KIOSK", 
    "KITCHEN", 
    "MEGA", 
    "MEGA_FIR", 
    "MEGA_ILLUMINATION", 
    "MEGA_INSTALLATION", 
    "MEGA_TABLEFUL", 
    "PAVILION", 
    "PYRO", 
    "SACK_OWNER", 
    "SACK_OWNER_BOWL", 
    "SACK_OWNER_HAT", 
    "SACK_OWNER_HOUSE", 
    "SACK_OWNER_TOY", 
    "SCULPTURE", 
    "SCULPTURE_LIGHT", 
    "SNOW_ITEM", 
    "TABLE", 
    "TENT", 
    "TOP", 
    "TREES", 
    "USUAL_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper._convertToHORandom

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper._extractRandomToy

- Kind: function
- Signature: (rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper._stripSlotName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### holiday_ops.helpers.loot_box_helper.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.object

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.loot_box_helper.object.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.loot_box_helper.object"
}

### holiday_ops.helpers.loot_box_helper.parseHORewards

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.loot_box_helper.viewvalues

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

- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus._CrewBooksBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus.format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus.formattedList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getItems (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CrewBooksBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CrewBooksBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.CurrentToyInfo — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CurrentToyInfo — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.getItems (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.getList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseAllOfSection (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseOneOfSection (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseRawData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.LootBoxHelper._LootBoxHelper__parseSlotSection (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.LootBoxHelper._plainSlots (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.LootBoxHelper.getLootBoxBonuses (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.LootBoxHelper — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus._format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.carouselFormat (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.format (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.formatValue (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.formattedList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getCompensationReason (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getContext (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getDescription (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getIcon (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconBySize (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconLabel (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getIconResource (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getName (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltip (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipData (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getValue (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.hasIconFormat (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.isCompensation (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.isEqual (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.isShowInGUI (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.setValue (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.updateContext (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.Slot — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.Slot._asdict (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.Slot — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.Slot._make (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.Slot — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.Slot._replace (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.Slot — DECLARES_PROPERTY → holiday_ops.helpers.loot_box_helper.Slot.bonuses (Runtime property descriptor)
- holiday_ops.helpers.loot_box_helper.Slot — DECLARES_PROPERTY → holiday_ops.helpers.loot_box_helper.Slot.name (Runtime property descriptor)
- holiday_ops.helpers.loot_box_helper.Slot — DECLARES_PROPERTY → holiday_ops.helpers.loot_box_helper.Slot.probability (Runtime property descriptor)
- holiday_ops.helpers.loot_box_helper.Slot — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.ToyTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops.helpers.loot_box_helper.object — DECLARES_METHOD → holiday_ops.helpers.loot_box_helper.object.next (Runtime class dictionary)
- holiday_ops.helpers.loot_box_helper.object — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:21Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 73 relationships.
