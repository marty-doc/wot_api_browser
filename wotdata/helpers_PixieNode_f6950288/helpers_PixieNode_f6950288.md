# helpers.PixieNode runtime API

- Module: helpers.PixieNode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:46Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### helpers.PixieNode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseNodeEffect", 
    "BigWorld", 
    "EffectNode", 
    "EffectsListPlayer", 
    "Math", 
    "NodeEffectList", 
    "PixieBG", 
    "PixieCache", 
    "PixieEffect", 
    "absolute_import", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### helpers.PixieNode.BaseNodeEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_enabled", 
    "attach", 
    "detach", 
    "enabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.BaseNodeEffect.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.BaseNodeEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.BaseNodeEffect.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.BaseNodeEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.BaseNodeEffect.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.BaseNodeEffect"
}

### helpers.PixieNode.EffectNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EFFECT_ID", 
    "EFFECT_LIST", 
    "EFFECT_TTL", 
    "_EffectNode__drawOrder", 
    "_EffectNode__effects", 
    "_EffectNode__node", 
    "_EffectNode__nodeDefaultLocalTranslation", 
    "_EffectNode__nodeName", 
    "_EffectNode__remappedNode", 
    "_EffectNode__waterY", 
    "_PIXIE_ENABLED", 
    "_PIXIE_NAME", 
    "_PIXIE_REF", 
    "_PIXIE_TTL", 
    "correctWater", 
    "deactivate", 
    "destroy", 
    "enable", 
    "node", 
    "nodeName", 
    "remapNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.EffectNode.correctWater

- Kind: method
- Signature: (self, waterShiftRel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waterShiftRel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectNode.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectNode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectNode.enable

- Kind: method
- Signature: (self, effectID, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectID", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectNode.node

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.nodeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectNode"
}

### helpers.PixieNode.EffectNode.remapNode

- Kind: method
- Signature: (self, fromNode, toNode, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectNode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromNode", 
      "toNode", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_EffectsListPlayer__getKeyPointIdx", 
    "_EffectsListPlayer__isNeedToPlay", 
    "_EffectsListPlayer__playKeyPoint", 
    "activeEffects", 
    "clear", 
    "clearInProgress", 
    "effectsList", 
    "isPlaying", 
    "keyOff", 
    "play", 
    "reattachTo", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__isNeedToPlay

- Kind: method
- Signature: (self, waitForKeyOff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__playKeyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer.clear

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer.effectsList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.isPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.PixieNode.EffectsListPlayer"
}

### helpers.PixieNode.EffectsListPlayer.keyOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "waitForNextKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "startKeyPoint", 
      "callbackFunc", 
      "waitForKeyOff"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer.reattachTo

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.EffectsListPlayer.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.EffectsListPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "keepPosteffects", 
      "forceCallback", 
      "forceDelete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.NodeEffectList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NodeEffectList__model", 
    "_NodeEffectList__node", 
    "_NodeEffectList__player", 
    "_NodeEffectList__timeLine", 
    "attach", 
    "deactivate", 
    "detach"
  ], 
  "bases": [
    "helpers.PixieNode.BaseNodeEffect"
  ]
}

### helpers.PixieNode.NodeEffectList.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.NodeEffectList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.NodeEffectList.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.NodeEffectList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.NodeEffectList.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.NodeEffectList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.PixieBG.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceKill"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.enablePixie

- Kind: method
- Signature: (pixie, turnOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pixie", 
      "turnOn"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.force

- Kind: method
- Signature: (self, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.onLoad

- Kind: method
- Signature: (pixieBGRef, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pixieBGRef", 
      "newPixie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.onPixieLoaded

- Kind: method
- Signature: (self, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newPixie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.scale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.stopEmission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieBG.stopLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieBG", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieBG.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "decref", 
    "getPixie", 
    "incref", 
    "onPixieLoaded", 
    "pixieCache", 
    "pixiesCount", 
    "refCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.PixieNode.PixieCache.decref

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieCache.getPixie

- Kind: method
- Signature: (name, callbackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "callbackData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieCache.incref

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieCache.onPixieLoaded

- Kind: method
- Signature: (pixieBG)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pixieBG"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PixieEffect__attach", 
    "_PixieEffect__attachTTL", 
    "_PixieEffect__detach", 
    "_PixieEffect__detachTTL", 
    "_PixieEffect__effectName", 
    "_PixieEffect__node", 
    "_PixieEffect__pixieRef", 
    "_PixieEffect__ttl", 
    "_PixieEffect__ttlCallback", 
    "attach", 
    "deactivate", 
    "detach", 
    "onLoadedCallback"
  ], 
  "bases": [
    "helpers.PixieNode.BaseNodeEffect"
  ]
}

### helpers.PixieNode.PixieEffect._PixieEffect__attach

- Kind: method
- Signature: (self, pixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pixie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect._PixieEffect__attachTTL

- Kind: method
- Signature: (self, pixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pixie"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect._PixieEffect__detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect._PixieEffect__detachTTL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.PixieEffect.onLoadedCallback

- Kind: method
- Signature: (self, pixie, clone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.PixieNode.PixieEffect", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pixie", 
      "clone"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/PixieNode.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.PixieNode.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.PixieNode.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.PixieNode.BaseNodeEffect — DECLARES_METHOD → helpers.PixieNode.BaseNodeEffect.attach (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect — DECLARES_METHOD → helpers.PixieNode.BaseNodeEffect.detach (Runtime class dictionary)
- helpers.PixieNode.BaseNodeEffect — DECLARES_PROPERTY → helpers.PixieNode.BaseNodeEffect.enabled (Runtime property descriptor)
- helpers.PixieNode.BaseNodeEffect — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.correctWater (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.deactivate (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.destroy (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.enable (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_METHOD → helpers.PixieNode.EffectNode.remapNode (Runtime class dictionary)
- helpers.PixieNode.EffectNode — DECLARES_PROPERTY → helpers.PixieNode.EffectNode.node (Runtime property descriptor)
- helpers.PixieNode.EffectNode — DECLARES_PROPERTY → helpers.PixieNode.EffectNode.nodeName (Runtime property descriptor)
- helpers.PixieNode.EffectNode — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__getKeyPointIdx (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__isNeedToPlay (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer._EffectsListPlayer__playKeyPoint (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.clear (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.keyOff (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.play (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.reattachTo (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_METHOD → helpers.PixieNode.EffectsListPlayer.stop (Runtime class dictionary)
- helpers.PixieNode.EffectsListPlayer — DECLARES_PROPERTY → helpers.PixieNode.EffectsListPlayer.effectsList (Runtime property descriptor)
- helpers.PixieNode.EffectsListPlayer — DECLARES_PROPERTY → helpers.PixieNode.EffectsListPlayer.isPlaying (Runtime property descriptor)
- helpers.PixieNode.EffectsListPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.NodeEffectList — DECLARES_METHOD → helpers.PixieNode.NodeEffectList.attach (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList — DECLARES_METHOD → helpers.PixieNode.NodeEffectList.deactivate (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList — DECLARES_METHOD → helpers.PixieNode.NodeEffectList.detach (Runtime class dictionary)
- helpers.PixieNode.NodeEffectList — INHERITS → helpers.PixieNode.BaseNodeEffect (Runtime class __bases__)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.clear (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.destroy (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.enablePixie (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.force (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.onLoad (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.onPixieLoaded (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.scale (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.stopEmission (Runtime class dictionary)
- helpers.PixieNode.PixieBG — DECLARES_METHOD → helpers.PixieNode.PixieBG.stopLoading (Runtime class dictionary)
- helpers.PixieNode.PixieBG — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.decref (Runtime class dictionary)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.getPixie (Runtime class dictionary)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.incref (Runtime class dictionary)
- helpers.PixieNode.PixieCache — DECLARES_METHOD → helpers.PixieNode.PixieCache.onPixieLoaded (Runtime class dictionary)
- helpers.PixieNode.PixieCache — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__attach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__attachTTL (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__detach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect._PixieEffect__detachTTL (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.attach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.deactivate (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.detach (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — DECLARES_METHOD → helpers.PixieNode.PixieEffect.onLoadedCallback (Runtime class dictionary)
- helpers.PixieNode.PixieEffect — INHERITS → helpers.PixieNode.BaseNodeEffect (Runtime class __bases__)
- helpers.PixieNode — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.PixieNode — IMPORTS → Math (Runtime module namespace reference)
- helpers.PixieNode — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:46Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 54 relationships.
