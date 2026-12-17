# comp7_core_common.items.comp7_core_artefacts runtime API

- Module: comp7_core_common.items.comp7_core_artefacts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:44Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### comp7_core_common.items.comp7_core_artefacts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseMarkerConfigReader", 
    "Comp7CoreAggressiveDetectionEquipment", 
    "Comp7CoreAllyHunterEquipment", 
    "Comp7CoreAllySupportEquipment", 
    "Comp7CoreAoeHealEquipment", 
    "Comp7CoreAoeInspireEquipment", 
    "Comp7CoreBerserkEquipment", 
    "Comp7CoreConcentrationEquipment", 
    "Comp7CoreFastRechargeEquipment", 
    "Comp7CoreJuggernautEquipment", 
    "Comp7CoreMarchEquipment", 
    "Comp7CoreReconEquipment", 
    "Comp7CoreRedlineEquipment", 
    "Comp7CoreRiskyAttackEquipment", 
    "Comp7CoreSniperEquipment", 
    "Comp7CoreSureShotEquipment", 
    "EffectsConfigReader", 
    "LevelBasedVisualScriptEquipment", 
    "PointVisualScriptEquipment", 
    "VisualScriptEquipment", 
    "absolute_import"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_MARKER_SLOTS_", 
    "initMarkerInformation", 
    "readMarkerConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader.initMarkerInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader.readMarkerConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAggressiveDetectionEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAggressiveDetectionEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreAggressiveDetectionEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllyHunterEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllyHunterEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllyHunterEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllySupportEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllySupportEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllySupportEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeHealEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeHealEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeHealEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeInspireEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeInspireEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeInspireEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreBerserkEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreBerserkEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreBerserkEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreConcentrationEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreConcentrationEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreConcentrationEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreFastRechargeEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreFastRechargeEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreFastRechargeEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreJuggernautEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreJuggernautEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreJuggernautEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreMarchEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreMarchEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreMarchEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.PointVisualScriptEquipment", 
    "items.artefacts.LevelBasedVisualScriptEquipment", 
    "items.artefacts.BaseMarkerConfigReader"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.PointVisualScriptEquipment", 
    "items.artefacts.LevelBasedVisualScriptEquipment", 
    "items.artefacts.BaseMarkerConfigReader", 
    "items.artefacts.EffectsConfigReader"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreRiskyAttackEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreRiskyAttackEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreRiskyAttackEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreSniperEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreSniperEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreSniperEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreSureShotEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONFIG_SLOTS", 
    "_readConfig"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.Comp7CoreSureShotEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.Comp7CoreSureShotEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/common/comp7_core_common/items/comp7_core_artefacts.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EFFECTS_SLOTS_", 
    "_readEffect", 
    "_readSequencesConfig", 
    "initEffectsInformation", 
    "readEffectConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader._readEffect

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader._readSequencesConfig

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader.initEffectsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader.readEffectConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LEVEL_BASED_SLOTS", 
    "_readConfig", 
    "getRadiusBasedOnSkillLevel"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 3049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment.getRadiusBasedOnSkillLevel

- Kind: method
- Signature: (self, skillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillLevel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 3057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.PointVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isActivationConfirmed"
  ], 
  "bases": [
    "items.artefacts.VisualScriptEquipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.PointVisualScriptEquipment.isActivationConfirmed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.PointVisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 3037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_exportSlotsToVSE", 
    "_readConfig", 
    "isActivationConfirmed", 
    "visualScript"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment._exportSlotsToVSE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 2990, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment.isActivationConfirmed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 3010, 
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

- comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader.initMarkerInformation (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader.readMarkerConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.BaseMarkerConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAggressiveDetectionEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreAggressiveDetectionEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAggressiveDetectionEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllyHunterEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllyHunterEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllyHunterEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllySupportEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllySupportEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAllySupportEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeHealEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeHealEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeHealEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeInspireEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeInspireEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreAoeInspireEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreBerserkEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreBerserkEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreBerserkEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreConcentrationEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreConcentrationEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreConcentrationEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreFastRechargeEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreFastRechargeEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreFastRechargeEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreJuggernautEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreJuggernautEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreJuggernautEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreMarchEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreMarchEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreMarchEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment — INHERITS → items.artefacts.LevelBasedVisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreReconEquipment — INHERITS → items.artefacts.PointVisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment — INHERITS → items.artefacts.BaseMarkerConfigReader (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment — INHERITS → items.artefacts.EffectsConfigReader (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment — INHERITS → items.artefacts.LevelBasedVisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRedlineEquipment — INHERITS → items.artefacts.PointVisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRiskyAttackEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreRiskyAttackEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreRiskyAttackEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreSniperEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreSniperEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreSniperEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreSureShotEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.Comp7CoreSureShotEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.Comp7CoreSureShotEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader._readEffect (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader._readSequencesConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader.initEffectsInformation (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader.readEffectConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.EffectsConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment.getRadiusBasedOnSkillLevel (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.LevelBasedVisualScriptEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.PointVisualScriptEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.PointVisualScriptEquipment.isActivationConfirmed (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.PointVisualScriptEquipment — INHERITS → items.artefacts.VisualScriptEquipment (Runtime class __bases__)
- comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment._exportSlotsToVSE (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment._readConfig (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment — DECLARES_METHOD → comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment.isActivationConfirmed (Runtime class dictionary)
- comp7_core_common.items.comp7_core_artefacts.VisualScriptEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:44Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 52 relationships.
