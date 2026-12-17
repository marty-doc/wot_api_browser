# -*- coding: utf-8 -*-
from __future__ import print_function

from entity_def_worker import analyze_entity_definition, analyze_entities_registry


def run():
    definition = '''<root>
      <Implements><VehicleInterface/><Damageable/></Implements>
      <Properties>
        <name><Type>STRING</Type><Flags>BASE_AND_CLIENT</Flags>
          <Persistent>true</Persistent><DatabaseLength>96</DatabaseLength></name>
        <health><Type>INT32</Type><Flags>ALL_CLIENTS</Flags></health>
      </Properties>
      <ClientMethods>
        <setName><Args><name>STRING</name></Args></setName>
      </ClientMethods>
      <CellMethods><applyDamage><Args><amount>INT32</amount></Args></applyDamage></CellMethods>
      <BaseMethods><saveState/></BaseMethods>
    </root>'''
    parsed = analyze_entity_definition(definition, 'scripts/entity_defs/Vehicle.def')
    assert parsed['parse_status'] == 'parsed', parsed
    assert parsed['parser_version'] == 3, parsed
    assert len(parsed['structure_index']) >= 10, parsed
    try:
        _unicode_type = unicode
    except NameError:
        _unicode_type = str
    declared_text = definition.decode('utf-8') if not isinstance(
        definition, _unicode_type) else definition
    declared_text = _unicode_type(
        '<?xml version="1.0" encoding="utf-16"?>') + declared_text
    declared = analyze_entity_definition(
        declared_text, 'scripts/entity_defs/Vehicle.def')
    assert declared['parse_status'] == 'parsed', declared

    assert parsed['entity_name'] == 'Vehicle', parsed
    assert parsed['counts']['properties'] == 2, parsed
    assert parsed['counts']['interfaces'] == 2, parsed
    assert parsed['counts']['client_methods'] == 1, parsed
    assert parsed['counts']['cell_methods'] == 1, parsed
    assert parsed['counts']['base_methods'] == 1, parsed
    name_prop = [row for row in parsed['properties'] if row['name'] == 'name'][0]
    assert name_prop['fields']['Type'] == 'STRING', name_prop
    assert name_prop['fields']['Flags'] == 'BASE_AND_CLIENT', name_prop
    assert name_prop['fields']['Persistent'] == 'true', name_prop
    assert name_prop['fields']['DatabaseLength'] == '96', name_prop

    registry = '''<ClientServerEntities>
      <Account><Parent>Entity</Parent></Account>
      <Vehicle><Parent>Entity</Parent></Vehicle>
    </ClientServerEntities>'''
    index = analyze_entities_registry(registry, 'scripts/entities.xml')
    assert index['parse_status'] == 'parsed', index
    assert index['parser_version'] == 3, index
    assert index['root_tag'] == 'ClientServerEntities', index
    assert index['counts']['entries'] >= 5, index
    assert index['tag_counts'].get('Vehicle') == 1, index

    broken = analyze_entity_definition('<root>', 'broken.def')
    assert broken['parse_status'] == 'unparsed', broken
    assert broken['warnings'], broken
    print('PASS: entity .def fields, interfaces, method groups and entities.xml registry are preserved')


if __name__ == '__main__':
    run()
