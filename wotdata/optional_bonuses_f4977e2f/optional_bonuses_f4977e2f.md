# optional_bonuses runtime API

- Module: optional_bonuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:09Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### optional_bonuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "BONUS_MERGERS", 
    "BonusItemsCache", 
    "BonusNodeAcceptor", 
    "DEEP_CHECKERS", 
    "ITEM_INVENTORY_CHECKERS", 
    "LOOTBOX_TOKEN_PREFIX", 
    "NodeVisitor", 
    "ProbabilityVisitor", 
    "RENT_ITEM_INVENTORY_CHECKERS", 
    "SKIP_INVENTORY_CHANGE_CHECKERS", 
    "SoftException", 
    "StripVisitor", 
    "TrackVisitor", 
    "_packTrack", 
    "_trackIterator", 
    "absolute_import", 
    "basestring", 
    "componentConfigAdapter", 
    "copy", 
    "getCustomizationItem", 
    "iteritems", 
    "itervalues", 
    "listitems", 
    "random", 
    "time", 
    "typing", 
    "viewitems", 
    "xrange", 
    "zip"
  ]
}

### optional_bonuses.BonusItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getFinalizedCache", 
    "getRawData", 
    "isInventoryChanged", 
    "isItemExists", 
    "onItemAccepted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.BonusItemsCache.getFinalizedCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.getRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.isInventoryChanged

- Kind: method
- Signature: (account, itemsCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.isItemExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusItemsCache.onItemAccepted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusItemsCache"
}

### optional_bonuses.BonusNodeAcceptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BonusNodeAcceptor__increaseProbabilityStage", 
    "_BonusNodeAcceptor__initCounters", 
    "_BonusNodeAcceptor__resetFlags", 
    "_BonusNodeAcceptor__updateDropInGroupLimits", 
    "_BonusNodeAcceptor__updateProbabilityStages", 
    "accept", 
    "depthCheck", 
    "getBonusCache", 
    "getCounters", 
    "getCurrentProbabilityStage", 
    "getDropInGroupInfo", 
    "getLoggingInfo", 
    "getNodesForVisit", 
    "getProbabilityStages", 
    "getStagesInfo", 
    "getTrackedByNameSections", 
    "getUseBonusProbability", 
    "getUsedLimits", 
    "isAcceptable", 
    "isBonusExists", 
    "isBonusExistsCheckers", 
    "isBonusesInSameGroupAlreadyPicked", 
    "isBonusesInSameGroupAlreadyPickedCheckers", 
    "isLimitReached", 
    "isSectionTrackedByNameLimitReached", 
    "reuse", 
    "updateBonusCache", 
    "updateBonusCacheHandlers", 
    "updateBonusesInSameGroup", 
    "updateBonusesInSameGroupHandlers", 
    "updateTrackedByNameSections"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__increaseProbabilityStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__initCounters

- Kind: method
- Signature: (self, counters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__resetFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateDropInGroupLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateProbabilityStages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.accept

- Kind: method
- Signature: (self, bonusNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.depthCheck

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getBonusCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getCurrentProbabilityStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getDropInGroupInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getLoggingInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getNodesForVisit

- Kind: method
- Signature: (self, ids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getProbabilityStages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getStagesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getTrackedByNameSections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getUseBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.getUsedLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.isAcceptable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.isBonusExists

- Kind: method
- Signature: (self, bonusNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.isBonusesInSameGroupAlreadyPicked

- Kind: method
- Signature: (self, bonusNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.isLimitReached

- Kind: method
- Signature: (self, bonusNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.isSectionTrackedByNameLimitReached

- Kind: method
- Signature: (self, bonusNodeProperties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.reuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.updateBonusCache

- Kind: method
- Signature: (self, bonusNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.updateBonusesInSameGroup

- Kind: method
- Signature: (self, bonusNode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.BonusNodeAcceptor.updateTrackedByNameSections

- Kind: method
- Signature: (self, bonusNodeProperties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.BonusNodeAcceptor"
}

### optional_bonuses.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### optional_bonuses.NodeVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_walkSubsection", 
    "beforeWalk", 
    "onAllOf", 
    "onGroup", 
    "onMergeValue", 
    "onOneOf", 
    "walkBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.NodeVisitor._walkSubsection

- Kind: method
- Signature: (self, storage, bonusSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.NodeVisitor.beforeWalk

- Kind: method
- Signature: (self, storage, bonusSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.NodeVisitor.onAllOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.NodeVisitor.onGroup

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.NodeVisitor.onMergeValue

- Kind: method
- Signature: (self, storage, name, value, isLeaf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.NodeVisitor.onOneOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.NodeVisitor.walkBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.NodeVisitor"
}

### optional_bonuses.ProbabilityVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ProbabilityVisitor__trackChoice", 
    "beforeWalk", 
    "getBonusTrack", 
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### optional_bonuses.ProbabilityVisitor._ProbabilityVisitor__trackChoice

- Kind: method
- Signature: (self, choice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.beforeWalk

- Kind: method
- Signature: (self, storage, bonusSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.getBonusTrack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.onAllOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.onGroup

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.ProbabilityVisitor.onOneOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.ProbabilityVisitor"
}

### optional_bonuses.SoftException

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

### optional_bonuses.StripVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ValuesMerger", 
    "_StripVisitor__getShownProbability", 
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### optional_bonuses.StripVisitor._StripVisitor__getShownProbability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor.onAllOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor.onGroup

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.StripVisitor.onOneOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.StripVisitor"
}

### optional_bonuses.TrackVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### optional_bonuses.TrackVisitor.onAllOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.TrackVisitor"
}

### optional_bonuses.TrackVisitor.onGroup

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.TrackVisitor"
}

### optional_bonuses.TrackVisitor.onOneOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "optional_bonuses.TrackVisitor"
}

### optional_bonuses._packTrack

- Kind: function
- Signature: (track)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses._trackIterator

- Kind: function
- Signature: (packedTrack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### optional_bonuses.getCustomizationItem

- Kind: function
- Signature: (custType, custID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### optional_bonuses.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### optional_bonuses.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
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

- optional_bonuses.BonusItemsCache — DECLARES_METHOD → optional_bonuses.BonusItemsCache.getFinalizedCache (Runtime class dictionary)
- optional_bonuses.BonusItemsCache — DECLARES_METHOD → optional_bonuses.BonusItemsCache.getRawData (Runtime class dictionary)
- optional_bonuses.BonusItemsCache — DECLARES_METHOD → optional_bonuses.BonusItemsCache.isInventoryChanged (Runtime class dictionary)
- optional_bonuses.BonusItemsCache — DECLARES_METHOD → optional_bonuses.BonusItemsCache.isItemExists (Runtime class dictionary)
- optional_bonuses.BonusItemsCache — DECLARES_METHOD → optional_bonuses.BonusItemsCache.onItemAccepted (Runtime class dictionary)
- optional_bonuses.BonusItemsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__increaseProbabilityStage (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__initCounters (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__resetFlags (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateDropInGroupLimits (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor._BonusNodeAcceptor__updateProbabilityStages (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.accept (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.depthCheck (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getBonusCache (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getCounters (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getCurrentProbabilityStage (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getDropInGroupInfo (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getLoggingInfo (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getNodesForVisit (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getProbabilityStages (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getStagesInfo (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getTrackedByNameSections (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getUseBonusProbability (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.getUsedLimits (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.isAcceptable (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.isBonusExists (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.isBonusesInSameGroupAlreadyPicked (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.isLimitReached (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.isSectionTrackedByNameLimitReached (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.reuse (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.updateBonusCache (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.updateBonusesInSameGroup (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — DECLARES_METHOD → optional_bonuses.BonusNodeAcceptor.updateTrackedByNameSections (Runtime class dictionary)
- optional_bonuses.BonusNodeAcceptor — INHERITS → __builtin__.object (Runtime class __bases__)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor._walkSubsection (Runtime class dictionary)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor.beforeWalk (Runtime class dictionary)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor.onMergeValue (Runtime class dictionary)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.NodeVisitor — DECLARES_METHOD → optional_bonuses.NodeVisitor.walkBonuses (Runtime class dictionary)
- optional_bonuses.NodeVisitor — INHERITS → __builtin__.object (Runtime class __bases__)
- optional_bonuses.ProbabilityVisitor — DECLARES_METHOD → optional_bonuses.ProbabilityVisitor._ProbabilityVisitor__trackChoice (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor — DECLARES_METHOD → optional_bonuses.ProbabilityVisitor.beforeWalk (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor — DECLARES_METHOD → optional_bonuses.ProbabilityVisitor.getBonusTrack (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor — DECLARES_METHOD → optional_bonuses.ProbabilityVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor — DECLARES_METHOD → optional_bonuses.ProbabilityVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor — DECLARES_METHOD → optional_bonuses.ProbabilityVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.ProbabilityVisitor — INHERITS → optional_bonuses.NodeVisitor (Runtime class __bases__)
- optional_bonuses.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- optional_bonuses.StripVisitor — DECLARES_METHOD → optional_bonuses.StripVisitor._StripVisitor__getShownProbability (Runtime class dictionary)
- optional_bonuses.StripVisitor — DECLARES_METHOD → optional_bonuses.StripVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses.StripVisitor — DECLARES_METHOD → optional_bonuses.StripVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.StripVisitor — DECLARES_METHOD → optional_bonuses.StripVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.StripVisitor — INHERITS → optional_bonuses.NodeVisitor (Runtime class __bases__)
- optional_bonuses.TrackVisitor — DECLARES_METHOD → optional_bonuses.TrackVisitor.onAllOf (Runtime class dictionary)
- optional_bonuses.TrackVisitor — DECLARES_METHOD → optional_bonuses.TrackVisitor.onGroup (Runtime class dictionary)
- optional_bonuses.TrackVisitor — DECLARES_METHOD → optional_bonuses.TrackVisitor.onOneOf (Runtime class dictionary)
- optional_bonuses.TrackVisitor — INHERITS → optional_bonuses.NodeVisitor (Runtime class __bases__)
- optional_bonuses.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- optional_bonuses.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- optional_bonuses.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- optional_bonuses — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- optional_bonuses — IMPORTS → copy (Runtime module namespace reference)
- optional_bonuses — IMPORTS → random (Runtime module namespace reference)
- optional_bonuses — IMPORTS → time (Runtime module namespace reference)
- optional_bonuses — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:09Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 67 relationships.
