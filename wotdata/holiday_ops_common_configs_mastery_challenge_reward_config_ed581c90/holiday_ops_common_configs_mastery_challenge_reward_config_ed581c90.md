# holiday_ops_common.configs.mastery_challenge_reward_config runtime API

- Module: holiday_ops_common.configs.mastery_challenge_reward_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:03Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.mastery_challenge_reward_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MasteryChallengeRewardConfig", 
    "MasteryChallengeRewardConsts", 
    "absolute_import", 
    "typing"
  ]
}

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_config", 
    "getPrice", 
    "isPurchasable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/mastery_challenge_reward_config.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.isPurchasable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/configs/mastery_challenge_reward_config.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CONFIG_NAME", 
    "PRICE", 
    "PURCHASABLE", 
    "REWARD_INFO"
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

- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig — DECLARES_METHOD → holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.getPrice (Runtime class dictionary)
- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig — DECLARES_METHOD → holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig.isPurchasable (Runtime class dictionary)
- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.mastery_challenge_reward_config.MasteryChallengeRewardConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.mastery_challenge_reward_config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:03Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
