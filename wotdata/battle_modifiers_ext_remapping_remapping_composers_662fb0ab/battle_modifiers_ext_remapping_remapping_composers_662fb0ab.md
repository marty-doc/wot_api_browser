# battle_modifiers_ext.remapping.remapping_composers runtime API

- Module: battle_modifiers_ext.remapping.remapping_composers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:31Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.remapping.remapping_composers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Any", 
    "Dict", 
    "FrozenSet", 
    "IComposer", 
    "List", 
    "ModifiersWithRemapping", 
    "Optional", 
    "TYPE_CHECKING", 
    "Type", 
    "_BaseComposer", 
    "_COMPOSERS_FACTORY", 
    "_DEFAULT_COMPOSERS", 
    "_DefaultExhaustEffectsComposer", 
    "_DefaultGunEffectsComposer", 
    "_DefaultGunPrefabEffectsComposer", 
    "_DefaultShotEffectsComposer", 
    "_DefaultShotPrefabEffectsComposer", 
    "_DefaultSoundNotificationsComposer", 
    "_END_PATTERN", 
    "_START_PATTERN", 
    "absolute_import", 
    "getComposerClass", 
    "viewitems"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers.FrozenSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers.IComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getValue", 
    "getValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers.IComposer.getValue

- Kind: method
- Signature: (self, ctx, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers.IComposer"
}

### battle_modifiers_ext.remapping.remapping_composers.IComposer.getValues

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers.IComposer"
}

### battle_modifiers_ext.remapping.remapping_composers.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers.ModifiersWithRemapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "EXHAUST_EFFECTS", 
    "GUN_EFFECTS", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SOUND_NOTIFICATIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_modifiers_ext.remapping.remapping_composers.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._BaseComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseComposer__applySpecialRules", 
    "_conditions", 
    "_getItemName", 
    "_specialRules", 
    "_targetTemplate", 
    "getValue", 
    "getValues"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers.IComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._BaseComposer._BaseComposer__applySpecialRules

- Kind: method
- Signature: (self, ctx, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._BaseComposer._getItemName

- Kind: method
- Signature: (cls, ctx, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._BaseComposer.getValue

- Kind: method
- Signature: (self, ctx, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._BaseComposer.getValues

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultExhaustEffectsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItemName"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultExhaustEffectsComposer._getItemName

- Kind: method
- Signature: (cls, _, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultExhaustEffectsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getItemName", 
    "getValue"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer._getItemName

- Kind: method
- Signature: (cls, _, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer.getValue

- Kind: method
- Signature: (self, ctx, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultGunPrefabEffectsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItemName"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultGunPrefabEffectsComposer._getItemName

- Kind: method
- Signature: (cls, _, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultGunPrefabEffectsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultShotEffectsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItemName"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultShotEffectsComposer._getItemName

- Kind: method
- Signature: (cls, _, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultShotEffectsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultShotPrefabEffectsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getItemName"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultShotPrefabEffectsComposer._getItemName

- Kind: method
- Signature: (cls, _, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultShotPrefabEffectsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DefaultSoundNotificationsComposer__applyRemoveRule", 
    "_REMOVE_NOTIFICATION", 
    "getValue", 
    "getValues"
  ], 
  "bases": [
    "battle_modifiers_ext.remapping.remapping_composers._BaseComposer"
  ]
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer._DefaultSoundNotificationsComposer__applyRemoveRule

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer.getValue

- Kind: method
- Signature: (self, ctx, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer.getValues

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer"
}

### battle_modifiers_ext.remapping.remapping_composers._END_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.remapping.remapping_composers._START_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_modifiers_ext.remapping.remapping_composers.getComposerClass

- Kind: function
- Signature: (remappingName, modifierName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_modifiers_ext.remapping.remapping_composers.viewitems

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

- battle_modifiers_ext.remapping.remapping_composers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.IComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers.IComposer.getValue (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers.IComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers.IComposer.getValues (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers.IComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.ModifiersWithRemapping — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers.Type — INHERITS → typing.Generic (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._BaseComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._BaseComposer._BaseComposer__applySpecialRules (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._BaseComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._BaseComposer._getItemName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._BaseComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._BaseComposer.getValue (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._BaseComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._BaseComposer.getValues (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._BaseComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers.IComposer (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._DefaultExhaustEffectsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultExhaustEffectsComposer._getItemName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultExhaustEffectsComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers._BaseComposer (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer._getItemName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer.getValue (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultGunEffectsComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers._BaseComposer (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._DefaultGunPrefabEffectsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultGunPrefabEffectsComposer._getItemName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultGunPrefabEffectsComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers._BaseComposer (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._DefaultShotEffectsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultShotEffectsComposer._getItemName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultShotEffectsComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers._BaseComposer (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._DefaultShotPrefabEffectsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultShotPrefabEffectsComposer._getItemName (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultShotPrefabEffectsComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers._BaseComposer (Runtime class __bases__)
- battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer._DefaultSoundNotificationsComposer__applyRemoveRule (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer.getValue (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer — DECLARES_METHOD → battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer.getValues (Runtime class dictionary)
- battle_modifiers_ext.remapping.remapping_composers._DefaultSoundNotificationsComposer — INHERITS → battle_modifiers_ext.remapping.remapping_composers._BaseComposer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:47Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 31 relationships.
