# items.readers.prefab_effects_readers runtime API

- Module: items.readers.prefab_effects_readers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:30Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### items.readers.prefab_effects_readers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "DecalDesc", 
    "Decals", 
    "Defaults", 
    "EffectDesc", 
    "EffectDescMap", 
    "GunEffectDesc", 
    "GunEffectDescMap", 
    "LOG_ERROR", 
    "ResMgr", 
    "SHELL_TYPES_INDICES", 
    "ShotDefaults", 
    "ShotEffectDesc", 
    "ShotEffectGroups", 
    "ShotEffectItemDesc", 
    "ShotEffects", 
    "_EMPTY_EFFECT", 
    "_EMPTY_SHOT_EFFECT_ITEM", 
    "_readDecal", 
    "_readEffect", 
    "_readGunEffect", 
    "_readShotEffect", 
    "_readShotEffectItem", 
    "_xml", 
    "absolute_import", 
    "component_constants", 
    "readDecals", 
    "readDefaultPrefabEffects", 
    "readGunEffects", 
    "readShotEffects", 
    "typing"
  ]
}

### items.readers.prefab_effects_readers.DecalDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DecalDesc(idx, priority, prefab)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "idx", 
    "prefab", 
    "priority"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.DecalDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc", 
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

### items.readers.prefab_effects_readers.DecalDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DecalDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc", 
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

### items.readers.prefab_effects_readers.DecalDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DecalDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc", 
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

### items.readers.prefab_effects_readers.DecalDesc.idx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

### items.readers.prefab_effects_readers.DecalDesc.prefab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

### items.readers.prefab_effects_readers.DecalDesc.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.DecalDesc"
}

### items.readers.prefab_effects_readers.Decals

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Decals(effects, indexes)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "effects", 
    "indexes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.Decals._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.Decals", 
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

### items.readers.prefab_effects_readers.Decals._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Decals object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.Decals", 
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

### items.readers.prefab_effects_readers.Decals._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Decals object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.Decals", 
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

### items.readers.prefab_effects_readers.Decals.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

### items.readers.prefab_effects_readers.Decals.indexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Decals"
}

### items.readers.prefab_effects_readers.Defaults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Defaults(gun, shot)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "gun", 
    "shot"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.Defaults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.Defaults", 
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

### items.readers.prefab_effects_readers.Defaults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Defaults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.Defaults", 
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

### items.readers.prefab_effects_readers.Defaults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Defaults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.Defaults", 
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

### items.readers.prefab_effects_readers.Defaults.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

### items.readers.prefab_effects_readers.Defaults.shot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.Defaults"
}

### items.readers.prefab_effects_readers.EffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EffectDesc(prefab,)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "prefab"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.EffectDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc", 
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

### items.readers.prefab_effects_readers.EffectDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EffectDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc", 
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

### items.readers.prefab_effects_readers.EffectDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EffectDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc", 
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

### items.readers.prefab_effects_readers.EffectDesc.prefab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.EffectDesc"
}

### items.readers.prefab_effects_readers.EffectDescMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.readers.prefab_effects_readers.GunEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GunEffectDesc(idx, explosion, groundwave, replaces)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "explosion", 
    "groundwave", 
    "idx", 
    "replaces"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.GunEffectDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc", 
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

### items.readers.prefab_effects_readers.GunEffectDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GunEffectDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc", 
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

### items.readers.prefab_effects_readers.GunEffectDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GunEffectDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc", 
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

### items.readers.prefab_effects_readers.GunEffectDesc.explosion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

### items.readers.prefab_effects_readers.GunEffectDesc.groundwave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

### items.readers.prefab_effects_readers.GunEffectDesc.idx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

### items.readers.prefab_effects_readers.GunEffectDesc.replaces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.GunEffectDesc"
}

### items.readers.prefab_effects_readers.GunEffectDescMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.readers.prefab_effects_readers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.readers.prefab_effects_readers.ShotDefaults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShotDefaults(default, shellTypeEffects)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "default", 
    "shellTypeEffects"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.ShotDefaults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults", 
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

### items.readers.prefab_effects_readers.ShotDefaults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShotDefaults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults", 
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

### items.readers.prefab_effects_readers.ShotDefaults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShotDefaults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults", 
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

### items.readers.prefab_effects_readers.ShotDefaults.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

### items.readers.prefab_effects_readers.ShotDefaults.shellTypeEffects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotDefaults"
}

### items.readers.prefab_effects_readers.ShotEffectDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShotEffectDesc(idx, defaultHit, defaultVehicleHit, defaultSceneHit, groups)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "defaultHit", 
    "defaultSceneHit", 
    "defaultVehicleHit", 
    "groups", 
    "idx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.ShotEffectDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc", 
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

### items.readers.prefab_effects_readers.ShotEffectDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShotEffectDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc", 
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

### items.readers.prefab_effects_readers.ShotEffectDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShotEffectDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc", 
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

### items.readers.prefab_effects_readers.ShotEffectDesc.defaultHit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

### items.readers.prefab_effects_readers.ShotEffectDesc.defaultSceneHit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

### items.readers.prefab_effects_readers.ShotEffectDesc.defaultVehicleHit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

### items.readers.prefab_effects_readers.ShotEffectDesc.groups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

### items.readers.prefab_effects_readers.ShotEffectDesc.idx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectDesc"
}

### items.readers.prefab_effects_readers.ShotEffectGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Dict", 
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### items.readers.prefab_effects_readers.ShotEffectItemDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShotEffectItemDesc(prefab, decal, replaces)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "decal", 
    "prefab", 
    "replaces"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.ShotEffectItemDesc._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc", 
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

### items.readers.prefab_effects_readers.ShotEffectItemDesc._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShotEffectItemDesc object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc", 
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

### items.readers.prefab_effects_readers.ShotEffectItemDesc._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShotEffectItemDesc object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc", 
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

### items.readers.prefab_effects_readers.ShotEffectItemDesc.decal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

### items.readers.prefab_effects_readers.ShotEffectItemDesc.prefab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

### items.readers.prefab_effects_readers.ShotEffectItemDesc.replaces

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

### items.readers.prefab_effects_readers.ShotEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ShotEffects(effects, indexes)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "effects", 
    "indexes"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.readers.prefab_effects_readers.ShotEffects._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects", 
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

### items.readers.prefab_effects_readers.ShotEffects._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ShotEffects object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects", 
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

### items.readers.prefab_effects_readers.ShotEffects._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ShotEffects object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects", 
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

### items.readers.prefab_effects_readers.ShotEffects.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

### items.readers.prefab_effects_readers.ShotEffects.indexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.readers.prefab_effects_readers.ShotEffects"
}

### items.readers.prefab_effects_readers._EMPTY_EFFECT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "prefab", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "items.readers.prefab_effects_readers.EffectDesc"
}

### items.readers.prefab_effects_readers._EMPTY_SHOT_EFFECT_ITEM

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "prefab", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "decal", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replaces", 
      "type": "__builtin__.frozenset"
    }
  ], 
  "class": "items.readers.prefab_effects_readers.ShotEffectItemDesc"
}

### items.readers.prefab_effects_readers._readDecal

- Kind: function
- Signature: (xmlCtx, section, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers._readEffect

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers._readGunEffect

- Kind: function
- Signature: (xmlCtx, section, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers._readShotEffect

- Kind: function
- Signature: (xmlCtx, section, decals, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "decals", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers._readShotEffectItem

- Kind: function
- Signature: (xmlCtx, section, decals)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "decals"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers.readDecals

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers.readDefaultPrefabEffects

- Kind: function
- Signature: (xmlCtx, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers.readGunEffects

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.readers.prefab_effects_readers.readShotEffects

- Kind: function
- Signature: (xmlPath, decals)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlPath", 
      "decals"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/prefab_effects_readers.py", 
    "first_line": 111, 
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

- items.readers.prefab_effects_readers.DecalDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.DecalDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.DecalDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.DecalDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.DecalDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.DecalDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.DecalDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.DecalDesc.idx (Runtime property descriptor)
- items.readers.prefab_effects_readers.DecalDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.DecalDesc.prefab (Runtime property descriptor)
- items.readers.prefab_effects_readers.DecalDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.DecalDesc.priority (Runtime property descriptor)
- items.readers.prefab_effects_readers.DecalDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.Decals — DECLARES_METHOD → items.readers.prefab_effects_readers.Decals._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.Decals — DECLARES_METHOD → items.readers.prefab_effects_readers.Decals._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.Decals — DECLARES_METHOD → items.readers.prefab_effects_readers.Decals._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.Decals — DECLARES_PROPERTY → items.readers.prefab_effects_readers.Decals.effects (Runtime property descriptor)
- items.readers.prefab_effects_readers.Decals — DECLARES_PROPERTY → items.readers.prefab_effects_readers.Decals.indexes (Runtime property descriptor)
- items.readers.prefab_effects_readers.Decals — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.Defaults — DECLARES_METHOD → items.readers.prefab_effects_readers.Defaults._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.Defaults — DECLARES_METHOD → items.readers.prefab_effects_readers.Defaults._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.Defaults — DECLARES_METHOD → items.readers.prefab_effects_readers.Defaults._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.Defaults — DECLARES_PROPERTY → items.readers.prefab_effects_readers.Defaults.gun (Runtime property descriptor)
- items.readers.prefab_effects_readers.Defaults — DECLARES_PROPERTY → items.readers.prefab_effects_readers.Defaults.shot (Runtime property descriptor)
- items.readers.prefab_effects_readers.Defaults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDescMap — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDescMap — INHERITS → typing.Dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDescMap — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.readers.prefab_effects_readers.EffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.EffectDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.EffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.EffectDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.EffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.EffectDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.EffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.EffectDesc.prefab (Runtime property descriptor)
- items.readers.prefab_effects_readers.EffectDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDescMap — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDescMap — INHERITS → typing.Dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDescMap — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.GunEffectDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.GunEffectDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.GunEffectDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.GunEffectDesc.explosion (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.GunEffectDesc.groundwave (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.GunEffectDesc.idx (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.GunEffectDesc.replaces (Runtime property descriptor)
- items.readers.prefab_effects_readers.GunEffectDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotDefaults — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotDefaults._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotDefaults — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotDefaults._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotDefaults — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotDefaults._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotDefaults — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotDefaults.default (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotDefaults — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotDefaults.shellTypeEffects (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotDefaults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffectDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffectDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffectDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectDesc.defaultHit (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectDesc.defaultSceneHit (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectDesc.defaultVehicleHit (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectDesc.groups (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectDesc.idx (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectGroups — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectGroups — INHERITS → typing.Dict (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectGroups — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffectItemDesc._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffectItemDesc._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffectItemDesc._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectItemDesc.decal (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectItemDesc.prefab (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffectItemDesc.replaces (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffectItemDesc — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers.ShotEffects — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffects._asdict (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffects._make (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects — DECLARES_METHOD → items.readers.prefab_effects_readers.ShotEffects._replace (Runtime class dictionary)
- items.readers.prefab_effects_readers.ShotEffects — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffects.effects (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffects — DECLARES_PROPERTY → items.readers.prefab_effects_readers.ShotEffects.indexes (Runtime property descriptor)
- items.readers.prefab_effects_readers.ShotEffects — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.readers.prefab_effects_readers — EXPOSES_RUNTIME_INSTANCE → items.readers.prefab_effects_readers.EffectDesc (Instance found in module global namespace)
- items.readers.prefab_effects_readers — EXPOSES_RUNTIME_INSTANCE → items.readers.prefab_effects_readers.ShotEffectItemDesc (Instance found in module global namespace)
- items.readers.prefab_effects_readers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.readers.prefab_effects_readers — IMPORTS → items._xml (Runtime module namespace reference)
- items.readers.prefab_effects_readers — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.readers.prefab_effects_readers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:30Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
