# grinch_common.cgf.presents runtime API

- Module: grinch_common.cgf.presents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:49Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### grinch_common.cgf.presents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "BIG_PRESENT_POINTS", 
    "BigPresentDeliverableComponent", 
    "CGF", 
    "ComponentProperty", 
    "DeliverableComponent", 
    "DeliveredPresentComponent", 
    "GrinchBigPresentSpawnTarget", 
    "GrinchBotSpawnTarget", 
    "GrinchCaptureRewardSpawnTarget", 
    "GrinchNavmeshPositionHolderComponent", 
    "GrinchNavmeshPositionTrackerComponent", 
    "GrinchPresentCenterSpawnTarget", 
    "GrinchPresentCoreSpawnTarget", 
    "GrinchPresentEarlygameSpawnTarget", 
    "GrinchPresentEarlygameSpawnTargetA", 
    "GrinchPresentEarlygameSpawnTargetB", 
    "GrinchPresentEarlygameSpawnTargetC", 
    "GrinchPresentInAbyss", 
    "GrinchPresentIslandSpawnTarget", 
    "GrinchPresentLategameSpawnTarget", 
    "GrinchPresentMidgameSpawnTarget", 
    "GrinchPresentOutskirtSpawnTarget", 
    "HomebaseComponent", 
    "IsAtHomebaseComponent", 
    "PresentDeliverableComponent", 
    "PresentDeliveryAreaTriggerComponent", 
    "PresentPickupAreaTriggerComponent", 
    "PresentSunflowerHolder", 
    "PresentSunflowerSeed", 
    "SMALL_PRESENT_POINTS", 
    "StolenPresentsComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent"
  ]
}

### grinch_common.cgf.presents.BIG_PRESENT_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_common.cgf.presents.BigPresentDeliverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

### grinch_common.cgf.presents.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

### grinch_common.cgf.presents.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

### grinch_common.cgf.presents.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

### grinch_common.cgf.presents.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

### grinch_common.cgf.presents.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.presents.ComponentProperty"
}

### grinch_common.cgf.presents.DeliverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "amount", 
    "category", 
    "domain"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.DeliveredPresentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "amount", 
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchBigPresentSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchBotSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchCaptureRewardSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchNavmeshPositionHolderComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "holderVehicleID", 
    "lastActualPosition", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchNavmeshPositionTrackerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "girth", 
    "lastNavmeshValidPosition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentCenterSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentCoreSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetC

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentInAbyss

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentIslandSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentLategameSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentMidgameSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.GrinchPresentOutskirtSpawnTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.HomebaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.IsAtHomebaseComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "base", 
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.PresentDeliverableComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "amount", 
    "editorTitle"
  ], 
  "bases": [
    "grinch_common.cgf.presents.DeliverableComponent"
  ]
}

### grinch_common.cgf.presents.PresentDeliveryAreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.PresentPickupAreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.PresentSunflowerHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "acquire", 
    "category", 
    "count", 
    "domain", 
    "editorTitle", 
    "radius", 
    "release"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.PresentSunflowerHolder.acquire

- Kind: method
- Signature: (self, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.presents.PresentSunflowerHolder"
}

### grinch_common.cgf.presents.PresentSunflowerHolder.release

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.presents.PresentSunflowerHolder"
}

### grinch_common.cgf.presents.PresentSunflowerSeed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.SMALL_PRESENT_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch_common.cgf.presents.StolenPresentsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "amount", 
    "amountBig", 
    "category", 
    "domain", 
    "editorTitle", 
    "increment", 
    "incrementBig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.presents.StolenPresentsComponent.increment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.presents.StolenPresentsComponent"
}

### grinch_common.cgf.presents.StolenPresentsComponent.incrementBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.presents.StolenPresentsComponent"
}

### grinch_common.cgf.presents.registerComponent

- Kind: function
- Signature: (cls)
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

- grinch_common.cgf.presents.BigPresentDeliverableComponent — INHERITS → grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)
- grinch_common.cgf.presents.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.presents.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.presents.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.presents.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.presents.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.presents.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.presents.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.DeliverableComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.DeliveredPresentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchBigPresentSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchBotSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchCaptureRewardSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchNavmeshPositionHolderComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchNavmeshPositionTrackerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentCenterSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentCoreSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetA — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetB — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTargetC — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentEarlygameSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentInAbyss — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentIslandSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentLategameSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentMidgameSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.GrinchPresentOutskirtSpawnTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.HomebaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.IsAtHomebaseComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentDeliverableComponent — INHERITS → grinch_common.cgf.presents.DeliverableComponent (Runtime class __bases__)
- grinch_common.cgf.presents.PresentDeliveryAreaTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentPickupAreaTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentSunflowerHolder — DECLARES_METHOD → grinch_common.cgf.presents.PresentSunflowerHolder.acquire (Runtime class dictionary)
- grinch_common.cgf.presents.PresentSunflowerHolder — DECLARES_METHOD → grinch_common.cgf.presents.PresentSunflowerHolder.release (Runtime class dictionary)
- grinch_common.cgf.presents.PresentSunflowerHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.PresentSunflowerSeed — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents.StolenPresentsComponent — DECLARES_METHOD → grinch_common.cgf.presents.StolenPresentsComponent.increment (Runtime class dictionary)
- grinch_common.cgf.presents.StolenPresentsComponent — DECLARES_METHOD → grinch_common.cgf.presents.StolenPresentsComponent.incrementBig (Runtime class dictionary)
- grinch_common.cgf.presents.StolenPresentsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.presents — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.presents — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:17Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 39 relationships.
