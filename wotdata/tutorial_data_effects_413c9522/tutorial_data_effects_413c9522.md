# tutorial.data.effects runtime API

- Module: tutorial.data.effects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:00Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### tutorial.data.effects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "EFFECT_TYPE", 
    "EFFECT_TYPE_NAMES", 
    "EffectsGroup", 
    "HasTargetEffect", 
    "HasTargetID", 
    "InvokeGuiCommand", 
    "PlayAnimationEffect", 
    "PlaySoundEffect", 
    "SetAllowedToFightEffect", 
    "SetGuiItemProperties", 
    "SimpleEffect", 
    "absolute_import", 
    "viewitems"
  ]
}

### tutorial.data.effects.EFFECT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTIVATE", 
    "CLEAR_SCENE", 
    "CLOSE_HINT", 
    "CLOSE_VIEW", 
    "DEACTIVATE", 
    "EFFECTS_GROUP", 
    "FINISH_TRAINING", 
    "GLOBAL_ACTIVATE", 
    "GLOBAL_DEACTIVATE", 
    "GO_SCENE", 
    "INVOKE_GUI_CMD", 
    "LOAD_VIEW", 
    "PLAY_ANIMATION", 
    "PLAY_SOUND", 
    "REFUSE_TRAINING", 
    "REMOVE_ACTION", 
    "RUN_TRIGGER", 
    "SELECT_VEHICLE_IN_HANGAR", 
    "SET_ACTION", 
    "SET_ALLOWED_TO_FIGHT", 
    "SET_GUI_ITEM_CRITERIA", 
    "SET_GUI_ITEM_VIEW_CRITERIA", 
    "SET_ITEM_PROPS", 
    "SET_VAR", 
    "SHOW_DIALOG", 
    "SHOW_HINT", 
    "SHOW_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.data.effects.EffectsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEffects"
  ], 
  "bases": [
    "tutorial.data.effects.SimpleEffect"
  ]
}

### tutorial.data.effects.EffectsGroup.getEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.EffectsGroup"
}

### tutorial.data.effects.HasTargetEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "getConditions", 
    "getType"
  ], 
  "bases": [
    "tutorial.data.has_id.HasTargetID"
  ]
}

### tutorial.data.effects.HasTargetEffect.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.HasTargetEffect"
}

### tutorial.data.effects.HasTargetEffect.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.HasTargetEffect"
}

### tutorial.data.effects.HasTargetEffect.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.HasTargetEffect"
}

### tutorial.data.effects.HasTargetID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getTargetID", 
    "setTargetID"
  ], 
  "bases": [
    "tutorial.data.has_id.IHasTargetID"
  ]
}

### tutorial.data.effects.HasTargetID.getTargetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.HasTargetID"
}

### tutorial.data.effects.HasTargetID.setTargetID

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.HasTargetID"
}

### tutorial.data.effects.InvokeGuiCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getArgOverrides"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

### tutorial.data.effects.InvokeGuiCommand.getArgOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.InvokeGuiCommand"
}

### tutorial.data.effects.PlayAnimationEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAnimType", 
    "needWaitForFinish"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

### tutorial.data.effects.PlayAnimationEffect.getAnimType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.PlayAnimationEffect"
}

### tutorial.data.effects.PlayAnimationEffect.needWaitForFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.PlayAnimationEffect"
}

### tutorial.data.effects.PlaySoundEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getSoundEvent"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

### tutorial.data.effects.PlaySoundEffect.getSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.PlaySoundEffect"
}

### tutorial.data.effects.SetAllowedToFightEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValue"
  ], 
  "bases": [
    "tutorial.data.effects.SimpleEffect"
  ]
}

### tutorial.data.effects.SetAllowedToFightEffect.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.SetAllowedToFightEffect"
}

### tutorial.data.effects.SetGuiItemProperties

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "getProps"
  ], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

### tutorial.data.effects.SetGuiItemProperties.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.SetGuiItemProperties"
}

### tutorial.data.effects.SetGuiItemProperties.getProps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.data.effects.SetGuiItemProperties"
}

### tutorial.data.effects.SimpleEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "tutorial.data.effects.HasTargetEffect"
  ]
}

### tutorial.data.effects.viewitems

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

- tutorial.data.effects.EFFECT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.data.effects.EffectsGroup — DECLARES_METHOD → tutorial.data.effects.EffectsGroup.getEffects (Runtime class dictionary)
- tutorial.data.effects.EffectsGroup — INHERITS → tutorial.data.effects.SimpleEffect (Runtime class __bases__)
- tutorial.data.effects.HasTargetEffect — DECLARES_METHOD → tutorial.data.effects.HasTargetEffect.clear (Runtime class dictionary)
- tutorial.data.effects.HasTargetEffect — DECLARES_METHOD → tutorial.data.effects.HasTargetEffect.getConditions (Runtime class dictionary)
- tutorial.data.effects.HasTargetEffect — DECLARES_METHOD → tutorial.data.effects.HasTargetEffect.getType (Runtime class dictionary)
- tutorial.data.effects.HasTargetEffect — INHERITS → tutorial.data.has_id.HasTargetID (Runtime class __bases__)
- tutorial.data.effects.HasTargetID — DECLARES_METHOD → tutorial.data.effects.HasTargetID.getTargetID (Runtime class dictionary)
- tutorial.data.effects.HasTargetID — DECLARES_METHOD → tutorial.data.effects.HasTargetID.setTargetID (Runtime class dictionary)
- tutorial.data.effects.HasTargetID — INHERITS → tutorial.data.has_id.IHasTargetID (Runtime class __bases__)
- tutorial.data.effects.InvokeGuiCommand — DECLARES_METHOD → tutorial.data.effects.InvokeGuiCommand.getArgOverrides (Runtime class dictionary)
- tutorial.data.effects.InvokeGuiCommand — INHERITS → tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.PlayAnimationEffect — DECLARES_METHOD → tutorial.data.effects.PlayAnimationEffect.getAnimType (Runtime class dictionary)
- tutorial.data.effects.PlayAnimationEffect — DECLARES_METHOD → tutorial.data.effects.PlayAnimationEffect.needWaitForFinish (Runtime class dictionary)
- tutorial.data.effects.PlayAnimationEffect — INHERITS → tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.PlaySoundEffect — DECLARES_METHOD → tutorial.data.effects.PlaySoundEffect.getSoundEvent (Runtime class dictionary)
- tutorial.data.effects.PlaySoundEffect — INHERITS → tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.SetAllowedToFightEffect — DECLARES_METHOD → tutorial.data.effects.SetAllowedToFightEffect.getValue (Runtime class dictionary)
- tutorial.data.effects.SetAllowedToFightEffect — INHERITS → tutorial.data.effects.SimpleEffect (Runtime class __bases__)
- tutorial.data.effects.SetGuiItemProperties — DECLARES_METHOD → tutorial.data.effects.SetGuiItemProperties.clear (Runtime class dictionary)
- tutorial.data.effects.SetGuiItemProperties — DECLARES_METHOD → tutorial.data.effects.SetGuiItemProperties.getProps (Runtime class dictionary)
- tutorial.data.effects.SetGuiItemProperties — INHERITS → tutorial.data.effects.HasTargetEffect (Runtime class __bases__)
- tutorial.data.effects.SimpleEffect — INHERITS → tutorial.data.effects.HasTargetEffect (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:00Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 23 relationships.
