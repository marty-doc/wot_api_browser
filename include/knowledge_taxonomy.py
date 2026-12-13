# -*- coding: utf-8 -*-
from __future__ import print_function
"""Hierarchical evidence-oriented WoT client knowledge taxonomy (Python 2.7)."""
import datetime
import hashlib
import json
import os
import re
import threading

MAX_FILE_BYTES = 99 * 1024 * 1024
SHARD_BYTES = 80 * 1024 * 1024

# Each domain is a permanent top-level branch. Topics are folders below it.
DOMAINS = [
 ('00_runtime_environment','Runtime environment and process',[
  ('01_python_runtime','Python runtime, interpreter and OS'),
  ('02_client_build','Client build, executable and platform'),
  ('03_loaded_modules','Loaded modules, built-ins and import namespace'),
  ('04_paths_configuration','sys.path, working directory and configuration'),
  ('05_process_environment','Process environment and runtime capabilities')]),
 ('01_cpp_core','Native engine and C/C++ extensions',[
  ('01_bigworld','BigWorld: world, time, entities, callbacks and engine bridge'),
  ('02_resmgr_vfs','ResMgr, DataSection and virtual filesystem API'),
  ('03_math_types','Math, vectors, matrices, transforms and native value types'),
  ('04_gui_render','GUI roots, Scaleform, Gameface, cohtml and rendering'),
  ('05_physics_world','Physics, collision queries, spaces and world services'),
  ('06_audio_input','Wwise, SoundGroups, input, keys and devices'),
  ('07_native_extensions','Wargaming/Lesta native extensions (_bw, _wg and related)'),
  ('08_hidden_native_types','Opaque native classes, descriptors and undocumented bindings'),
  ('09_native_signatures','Native callable metadata, docstrings and overload signatures')]),
 ('02_vfs_inventory','Virtual filesystem topology and archive discovery',[
  ('01_vfs_namespace','VFS roots, directories, file paths and provenance'),
  ('02_packages_archives','PKG containers, package members and archive relationships'),
  ('03_resource_families','Resource families, dependency paths and ownership'),
  ('04_unknown_vfs','Unreachable roots, inaccessible paths and VFS gaps')]),
 ('03_python_scripts','Python 2.7 client architecture',[
  ('01_bootstrap_lifecycle','Bootstrap, entry points, personality and application lifecycle'),
  ('02_packages_modules','Packages, modules, imports and module graph'),
  ('03_classes_methods','Classes, inheritance, MRO, methods and descriptors'),
  ('04_gui','GUI screens, app loader, controllers and UI application layers'),
  ('05_gameplay','Gameplay, Avatar, Vehicle, Arena and battle logic'),
  ('06_items_economy','Items, vehicle definitions, modules, equipment, crew and economy'),
  ('07_account_services','Account, inventory, hangar, dossiers and session services'),
  ('08_messaging_events','Events, callbacks, notifications, chat and messaging'),
  ('09_dependency_injection','Dependency injection, skeletons, interfaces and services'),
  ('10_shared_utilities','Helpers, time, effects, collections and common utilities'),
  ('11_data_localization','Client configuration, constants, localisation and dictionaries'),
  ('12_other_packages','Other discovered Python packages')]),
 ('04_network_contracts','Client/server contracts and replication',[
  ('01_entity_definitions','Entity .def schemas and entity inheritance'),
  ('02_interfaces','Reusable entity interfaces and Implements expansion'),
  ('03_properties','Replicated properties, types, flags and persistence'),
  ('04_rpc_methods','Client, cell and base RPC methods and signatures'),
  ('05_network_runtime','Runtime proxies, channels, dispatch and replication'),
  ('06_entities_xml','entities.xml registry and entity class mapping')]),
 ('05_data_resources','Static data and resource formats',[
  ('01_xml_datasect','XML, DataSection, compiled XML and section schemas'),
  ('02_entity_data','Static entity data, shared schemas and definition references'),
  ('03_vehicles_items','Vehicle, module, ammunition, crew, equipment and item data'),
  ('04_maps_spaces','Maps, spaces, terrain, collision and world geometry'),
  ('05_models_geometry','Models, visual, visual_processed and primitives_processed'),
  ('06_textures_materials','DDS textures, materials, shaders and render techniques'),
  ('07_gui_assets','GUI layouts, SWF, Gameface, HTML, fonts and localisation assets'),
  ('08_audio_effects','Wwise banks, sound events, particles, effects and animation'),
  ('09_localization_dictionaries','Localisation files, dictionaries, string tables and language assets'),
  ('10_particles_effects','Particles, trails, decals, hit effects and visual effects'),
  ('11_other_formats','Other formats and unidentified binary payloads')]),
 ('06_live_runtime','Live objects and state-dependent runtime',[
  ('01_login','Login and account selection state'),('02_hangar','Hangar and selected vehicle state'),
  ('03_battle','Battle session and in-battle runtime state'),('04_replay_observer','Replay and observer states'),
  ('05_player_session','Player/session object types and safe metadata only'),
  ('06_entities','Live entity classes, proxies and structural relationships'),
  ('07_controllers_services','Live controllers, dependency instances and services'),
  ('08_ui_runtime','Live GUI roots, views, screens and components'),
  ('09_state_differences','Differences between voluntarily observed runtime states')]),
 ('07_execution_flows','Execution paths and behavior relationships',[
  ('01_startup_flow','Startup, bootstrap and initialization sequences'),
  ('02_state_transitions','Login, hangar, battle and replay transitions'),
  ('03_call_graph','Static call sites, callers, callees and observed relationships'),
  ('04_event_flows','Event subscriptions, callbacks, timers and notifications'),
  ('05_resource_loading','Resource consumers, loaders, caches and dependency chains'),
  ('06_ui_flows','Screen navigation, UI events and controller flows'),
  ('07_network_flows','RPC dispatch, property updates and replication flows'),
  ('08_update_loops','Tick/update loops, scheduling and lifecycle callbacks')]),
 ('08_api_reference','Symbol-level API reference',[
  ('01_modules','Module API records and namespace ownership'),
  ('02_classes_types','Classes, native types, bases and MRO'),
  ('03_functions_methods','Functions, methods, overloads and signatures'),
  ('04_properties_descriptors','Properties, descriptors, fields and safe access metadata'),
  ('05_constants_enums','Constants, enums and exported values'),
  ('06_exceptions_errors','Exception types, binding errors and error semantics'),
  ('07_python_code_objects','Python 2.7 code objects, argument metadata and bytecode references')]),
 ('09_memory_diagnostics','Read-only memory and diagnostics',[
  ('01_stack_tracebacks','Tracebacks, stack frames, exceptions and call context'),
  ('02_gc_object_inventory','Bounded GC-tracked Python object type inventory'),
  ('03_object_graphs','Bounded object ownership and reference relationships'),
  ('04_memory_limits','Memory observations, scan budgets and bounded diagnostics')]),
 ('10_external_documentation','External documentation and references',[
  ('01_official_docs','Official Python, engine and middleware documentation'),
  ('02_wargaming_docs','Wargaming/Lesta documentation, SDK notes and release notes'),
  ('03_community_references','Community documentation, reverse-engineering notes and source references'),
  ('04_external_source_repositories','External source repositories, stubs and API mirrors'),
  ('05_version_differences','Versioned API and client-build differences')]),
 ('11_unknowns_coverage','Unknowns, failures and coverage',[
  ('01_unknown_symbols','Discovered but not understood symbols and objects'),
  ('02_unknown_formats','Unsupported, encrypted and unidentified resource formats'),
  ('03_failed_inspections','Inspection failures, timeouts and retryable errors'),
  ('04_signature_candidates','Native signatures awaiting safe review or confirmation'),
  ('05_coverage_gaps','Unreached namespaces, states, packages and incomplete scans'),
  ('06_hypotheses','Explicitly unverified hypotheses'),
  ('07_conflicting_evidence','Conflicting observations and version-dependent evidence')])
]

def _u(value):
 try:
  t=unicode
 except NameError:
  t=str
 if value is None: return u''
 if isinstance(value,t): return value
 if isinstance(value,bytes): return value.decode('utf-8','replace')
 try: return t(value)
 except Exception: return t(repr(value))

def _hash(value):
 if not isinstance(value,bytes): value=_u(value).encode('utf-8','replace')
 return hashlib.sha1(value).hexdigest()

def _now():
 return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

def _atomic(path,payload,limit=MAX_FILE_BYTES):
 if len(payload)>limit: raise ValueError('Knowledge file exceeds 99 MiB: '+path)
 parent=os.path.dirname(path)
 if not os.path.isdir(parent): os.makedirs(parent)
 temp=path+'.building'
 with open(temp,'wb') as f:
  f.write(payload); f.flush()
  try: os.fsync(f.fileno())
  except Exception: pass
 backup=path+'.previous'
 if os.path.exists(backup): os.remove(backup)
 if os.path.exists(path): os.rename(path,backup)
 try:
  os.rename(temp,path)
  if os.path.exists(backup): os.remove(backup)
 except Exception:
  if os.path.exists(backup) and not os.path.exists(path): os.rename(backup,path)
  raise

def classify_module(name,path=''):
 n=_u(name).lower().strip('.'); p=_u(path).replace(chr(92),'/').lower()
 if n=='runtime.modules': return ('00_runtime_environment','03_loaded_modules')
 if n=='bigworld': return ('01_cpp_core','01_bigworld')
 if n=='resmgr': return ('01_cpp_core','02_resmgr_vfs')
 if n=='math': return ('01_cpp_core','03_math_types')
 if n in ('gui','_scaleform','_gfw','cohtml','pygui'): return ('01_cpp_core','04_gui_render')
 if n == 'physics': return ('01_cpp_core','05_physics_world')
 if n in ('wwise','soundgroups','keys','playerevents'): return ('01_cpp_core','06_audio_input')
 if n in ('bw','_bw','_wg','wg'): return ('01_cpp_core','07_native_extensions')
 if n.startswith(('_bw','_wg')): return ('01_cpp_core','07_native_extensions')
 if n.startswith(('scripts.entity_defs','entity_defs')) or p.endswith('.def'): return ('04_network_contracts','01_entity_definitions')
 if n.startswith(('skeletons','helpers.dependency')): return ('03_python_scripts','09_dependency_injection')
 if n.startswith(('gui','scaleform','gameface')): return ('03_python_scripts','04_gui')
 if n.startswith(('items','vehicle','tankmen','components')): return ('03_python_scripts','06_items_economy')
 if n.startswith(('constants','localization','i18n','dictionaries')): return ('03_python_scripts','11_data_localization')
 if n.startswith(('account_helpers','avatar_helpers','inventory')): return ('03_python_scripts','07_account_services')
 if n.startswith(('messenger','event','player_events')): return ('03_python_scripts','08_messaging_events')
 if n.startswith(('helpers','common')): return ('03_python_scripts','10_shared_utilities')
 if n.startswith(('avatar','battle','arena')): return ('03_python_scripts','05_gameplay')
 if n in ('bwpersonality','client','bootcamp') or 'personality' in n: return ('03_python_scripts','01_bootstrap_lifecycle')
 if p.endswith(('.py','.pyc')): return ('03_python_scripts','11_other_packages')
 return ('03_python_scripts','02_packages_modules')

def classify_resource(path,extension=''):
 p=_u(path).replace(chr(92),'/').lower().lstrip('/')
 e=_u(extension).lower() or os.path.splitext(p)[1].lower()
 q='/'+p.strip('/')+'/'
 if e=='.def' or '/entity_defs/' in q: return ('04_network_contracts','01_entity_definitions')
 if e in ('.py','.pyc') or '/scripts/' in q: return ('03_python_scripts','02_packages_modules')
 if e in ('.pkg','.zip','.wotmod'): return ('02_vfs_inventory','02_packages_archives')
 if e in ('.model','.visual_processed','.primitives_processed'): return ('05_data_resources','05_models_geometry')
 if e in ('.dds','.mfm','.hlsl','.vsh','.psh','.shader','.fx'): return ('05_data_resources','06_textures_materials')
 if '/vehicles/' in q or '/items/' in q: return ('05_data_resources','03_vehicles_items')
 if '/maps/' in q or '/spaces/' in q: return ('05_data_resources','04_maps_spaces')
 if '/gui/' in q or e in ('.swf','.html','.css','.js','.ttf','.otf'): return ('05_data_resources','07_gui_assets')
 if '/sound/' in q or '/audio/' in q: return ('05_data_resources','08_audio_effects')
 if '/particles/' in q or '/effects/' in q: return ('05_data_resources','10_particles_effects')
 if '/localization/' in q or '/i18n/' in q or '/texts/' in q: return ('05_data_resources','09_localization_dictionaries')
 if e in ('.xml','.xml_processed','.visual','.gui','.json','.ini','.txt'): return ('05_data_resources','01_xml_datasect')
 return ('05_data_resources','11_other_formats')


def classify_python_path(path):
 """Map an exported scripts/ path to its client package topic."""
 value=_u(path).replace(chr(92),'/').lower().lstrip('/')
 if value.startswith('res/'): value=value[4:]
 if value.startswith('scripts/client/'): value=value[len('scripts/client/'):]
 elif value.startswith('scripts/'): value=value[len('scripts/'):]
 value=re.sub(r'\\.(pyc|py)
 """Creates the directory tree and append-only, deduplicated, bounded topic JSONL catalogs."""
 def __init__(self,root,max_file_bytes=MAX_FILE_BYTES):
  self.root=os.path.abspath(root); self.limit=min(int(max_file_bytes),MAX_FILE_BYTES)
  self.shard_limit=min(SHARD_BYTES,self.limit); self.lock=threading.RLock()
  self.seen={}; self.shards={}; self.counts={}
  self.initialize()

 def topic_dir(self,d,t): return os.path.join(self.root,d,t)

 def initialize(self):
  tree=[]; names={}
  for did,dtitle,topics in DOMAINS:
   if not os.path.isdir(os.path.join(self.root,did)): os.makedirs(os.path.join(self.root,did))
   topic_rows=[]
   for tid,title in topics:
    folder=self.topic_dir(did,tid)
    if not os.path.isdir(folder): os.makedirs(folder)
    key=did+'/'+tid; names[key]=title
    self._load(key,folder)
    self._topic_metadata(did,tid,title)
    topic_rows.append({'id':tid,'title':title,'path':did+'/'+tid})
   tree.append({'id':did,'title':dtitle,'topics':topic_rows})
  index={'schema_version':2,'updated_utc':_now(),'max_file_bytes':self.limit,'domains':tree}
  index_dir=os.path.join(self.root,'_index')
  if not os.path.isdir(index_dir): os.makedirs(index_dir)
  _atomic(os.path.join(index_dir,'tree.json'),json.dumps(index,ensure_ascii=True,indent=2,sort_keys=True).encode('utf-8'),self.limit)
  lines=['# World of Tanks Client Knowledge Tree','','Top-down research taxonomy. Empty topics are research targets, not proof of absence.','',
         'Every individual JSON, Markdown and JSONL file is limited to 99 MiB.','']
  for did,dtitle,topics in DOMAINS:
   lines.extend(['## '+did+' — '+dtitle,''])
   for tid,title in topics: lines.append('- ['+tid+']('+did+'/'+tid+'/topic.md) — '+title)
   lines.append('')
  _atomic(os.path.join(index_dir,'tree_overview.md'),('\n'.join(lines)+'\n').encode('utf-8'),self.limit)

 def _load(self,key,folder):
  if key in self.seen:return
  meta={}
  mp=os.path.join(folder,'topic.json')
  if os.path.isfile(mp):
   try:
    with open(mp,'rb') as f: meta=json.loads(f.read(self.limit+1).decode('utf-8'))
   except Exception: meta={}
  shards=meta.get('jsonl_shards',[]) if isinstance(meta,dict) else []
  known={}; count=0
  for name in shards:
   if os.path.basename(_u(name))!=_u(name): continue
   path=os.path.join(folder,_u(name))
   if not os.path.isfile(path): continue
   with open(path,'rb') as f:
    for line in f:
     try:
      row=json.loads(line.decode('utf-8')); rid=_u(row.get('id'))
      if rid: known[rid]=_u(row.get('digest')); count+=1
     except Exception: continue
  self.seen[key]=known; self.shards[key]=list(shards); self.counts[key]=count

 def _topic_metadata(self,did,tid,title):
  key=did+'/'+tid; folder=self.topic_dir(did,tid)
  meta={'schema_version':1,'domain':did,'topic':tid,'title':title,
        'record_count':self.counts.get(key,0),'jsonl_shards':self.shards.get(key,[]),
        'max_file_bytes':self.limit,'updated_utc':_now()}
  _atomic(os.path.join(folder,'topic.json'),json.dumps(meta,ensure_ascii=True,indent=2,sort_keys=True).encode('utf-8'),self.limit)
  md='# '+title+'\n\n- Domain: '+did+'\n- Topic: '+tid+'\n- Indexed records: '+str(meta['record_count'])+'\n- JSONL shards: '+str(len(meta['jsonl_shards']))+'\n- Max file size: 99 MiB\n\nDetailed canonical artifacts are linked by records in the JSONL shards.\n'
  _atomic(os.path.join(folder,'topic.md'),md.encode('utf-8'),self.limit)

 def register_many(self,did,tid,records):
  """Append a batch of deduplicated index rows and update topic metadata once."""
  valid=dict((d,dict((t,1) for t,_ in ts)) for d,_,ts in DOMAINS)
  if did not in valid or tid not in valid[did]:
   did,tid='11_unknowns_coverage','06_hypotheses'
  key=did+'/'+tid; folder=self.topic_dir(did,tid); inserted=0
  with self.lock:
   self._load(key,folder)
   shards=self.shards[key]
   name=shards[-1] if shards else 'records.0001.jsonl'
   path=os.path.join(folder,name)
   current_size=os.path.getsize(path) if os.path.isfile(path) else 0
   stream=None
   try:
    for source_row in records or []:
     row=dict(source_row or {})
     row['domain']=did; row['topic']=tid
     row['observed_utc']=_u(row.get('observed_utc') or _now())
     rid=_u(row.get('id') or _hash(json.dumps(row,ensure_ascii=True,sort_keys=True)))
     row['id']=rid
     stable=dict(row); stable.pop('observed_utc',None)
     digest=_hash(json.dumps(stable,ensure_ascii=True,sort_keys=True))
     if self.seen[key].get(rid)==digest:
      continue
     row['digest']=digest
     line=json.dumps(row,ensure_ascii=True,sort_keys=True,
                     separators=(',',':')).encode('utf-8')+b'\\n'
     if len(line)>self.limit:
      raise ValueError('Single taxonomy record exceeds 99 MiB')
     if current_size and current_size+len(line)>self.shard_limit:
      if stream is not None:
       stream.flush(); stream.close(); stream=None
      name='records.%04d.jsonl'%(len(shards)+1)
      path=os.path.join(folder,name); current_size=0
     if name not in shards: shards.append(name)
     if stream is None: stream=open(path,'ab')
     stream.write(line); current_size+=len(line)
     self.seen[key][rid]=digest; self.counts[key]+=1; inserted+=1
   finally:
    if stream is not None:
     stream.flush(); stream.close()
   if inserted:
    title=dict((d,dict(ts)) for d,_,ts in DOMAINS)[did][tid]
    self._topic_metadata(did,tid,title)
  return inserted

 def register(self,did,tid,record):
  return bool(self.register_many(did,tid,[record]))

 def register_module(self,name,item,artifact):
  did,tid=classify_module(name,item.get('path',''))
  return self.register(did,tid,{'id':'module:'+_hash(name),'kind':'runtime_module','name':_u(name),
   'source_path':_u(item.get('path')),'artifact':_u(artifact),
   'status':'partial' if item.get('truncated') else 'inspected',
   'symbol_count':len(item.get('objects',[]) or []),
   'relationship_count':len(item.get('relationships',[]) or []),
   'truncated':bool(item.get('truncated'))})

 def register_static_manifest(self,manifest,artifact='StaticScripts/manifest.json'):
  """Index each canonical static source in its topic without copying its AST."""
  counts=manifest.get('counts',{}) if isinstance(manifest,dict) else {}
  manifest_saved=self.register('03_python_scripts','02_packages_modules',{
   'id':'static-python-manifest','kind':'static_python_source_manifest',
   'source_root':'res/scripts','scan_root':'res','artifact':_u(artifact),
   'status':'complete' if manifest.get('complete') else 'partial',
   'candidate_count':int(counts.get('candidates',0)),
   'analyzed_this_run':int(counts.get('analyzed_this_run',0)),
   'unchanged_or_skipped':int(counts.get('unchanged_or_skipped',0)),
   'deduplicated_sources':int(counts.get('deduplicated_sources',0)),
   'errors':int(counts.get('errors',0)),
   'note':'Each canonical source is indexed once in its package topic; detailed AST/bytecode JSON and Markdown remain in StaticScripts/files and are linked, not copied.'})
  state_path=os.path.join(self.root,'StaticScripts','scan_state.json')
  try:
   with open(state_path,'rb') as stream:
    state=json.loads(stream.read().decode('utf-8'))
  except Exception:
   return manifest_saved
  grouped={}
  for key,item in (state.get('files',{}) or {}).items():
   if not isinstance(item,dict): continue
   record_id=_u(item.get('record_id')).lower()
   if len(record_id)!=40 or any(ch not in '0123456789abcdef' for ch in record_id):
    continue
   source_path=_u(item.get('source_path') or key.split('|')[-1])
   domain,topic=classify_python_path(source_path)
   row=grouped.setdefault((domain,topic,record_id),{
    'id':'static-source:'+record_id,'kind':'static_python_source',
    'record_id':record_id,'source_path':source_path,
    'source_type':_u(item.get('source_type')),
    'package_path':_u(item.get('package_path')),
    'sha1':_u(item.get('sha1')),
    'status':_u(item.get('status')),
    'artifact':'StaticScripts/files/'+record_id+'.json',
    'markdown_artifact':'StaticScripts/files/'+record_id+'.md',
    'aliases':[]})
   alias={'source_type':_u(item.get('source_type')),
          'source_path':source_path,'package_path':_u(item.get('package_path'))}
   if alias not in row['aliases']: row['aliases'].append(alias)
   if row.get('status')=='DUPLICATE_CONTENT' and item.get('status')!='DUPLICATE_CONTENT':
    row['status']=_u(item.get('status'))
   if not row.get('sha1'): row['sha1']=_u(item.get('sha1'))
  by_topic={}
  for (domain,topic,_record_id),row in grouped.items():
   row['aliases'].sort(key=lambda item:(item.get('source_path','').lower(),
                                        item.get('package_path','').lower()))
   by_topic.setdefault((domain,topic),[]).append(row)
  indexed=0
  for (domain,topic),rows in by_topic.items():
   indexed+=self.register_many(domain,topic,rows)
  self.last_static_source_index_count=indexed
  return bool(manifest_saved or indexed)

 def register_resource(self,path,extension,artifact,status='inspected',summary=''):
  did,tid=classify_resource(path,extension)
  return self.register(did,tid,{'id':'resource:'+_hash(path),'kind':'resource','path':_u(path),
   'extension':_u(extension),'artifact':_u(artifact),'status':_u(status),'summary':_u(summary)[:1200]})

 def register_vfs_batch(self,directory,entry_count,section_count,artifact,status='inspected',error=''):
  return self.register('02_vfs_inventory','01_vfs_namespace',{'id':'vfs-directory:'+_hash(directory),
   'kind':'vfs_directory','path':_u(directory),'entry_count':int(entry_count or 0),
   'section_count':int(section_count or 0),'artifact':_u(artifact),'status':_u(status),'error':_u(error)[:1000]})

 def register_unknown(self,category,target,artifact,detail=''):
  return self.register('11_unknowns_coverage','01_unknown_symbols',{'id':'unknown:'+_hash(category+'|'+target),
   'kind':'unknown_or_failure','category':_u(category),'target':_u(target),
   'artifact':_u(artifact),'detail':_u(detail)[:1200],'status':'unresolved'})
,'',value)
 parts=[part for part in value.split('/') if part and part!='__init__']
 module='.'.join(parts)
 return classify_module(module,value)

class KnowledgeTaxonomy(object):
 """Creates the directory tree and append-only, deduplicated, bounded topic JSONL catalogs."""
 def __init__(self,root,max_file_bytes=MAX_FILE_BYTES):
  self.root=os.path.abspath(root); self.limit=min(int(max_file_bytes),MAX_FILE_BYTES)
  self.shard_limit=min(SHARD_BYTES,self.limit); self.lock=threading.RLock()
  self.seen={}; self.shards={}; self.counts={}
  self.initialize()

 def topic_dir(self,d,t): return os.path.join(self.root,d,t)

 def initialize(self):
  tree=[]; names={}
  for did,dtitle,topics in DOMAINS:
   if not os.path.isdir(os.path.join(self.root,did)): os.makedirs(os.path.join(self.root,did))
   topic_rows=[]
   for tid,title in topics:
    folder=self.topic_dir(did,tid)
    if not os.path.isdir(folder): os.makedirs(folder)
    key=did+'/'+tid; names[key]=title
    self._load(key,folder)
    self._topic_metadata(did,tid,title)
    topic_rows.append({'id':tid,'title':title,'path':did+'/'+tid})
   tree.append({'id':did,'title':dtitle,'topics':topic_rows})
  index={'schema_version':2,'updated_utc':_now(),'max_file_bytes':self.limit,'domains':tree}
  index_dir=os.path.join(self.root,'_index')
  if not os.path.isdir(index_dir): os.makedirs(index_dir)
  _atomic(os.path.join(index_dir,'tree.json'),json.dumps(index,ensure_ascii=True,indent=2,sort_keys=True).encode('utf-8'),self.limit)
  lines=['# World of Tanks Client Knowledge Tree','','Top-down research taxonomy. Empty topics are research targets, not proof of absence.','',
         'Every individual JSON, Markdown and JSONL file is limited to 99 MiB.','']
  for did,dtitle,topics in DOMAINS:
   lines.extend(['## '+did+' — '+dtitle,''])
   for tid,title in topics: lines.append('- ['+tid+']('+did+'/'+tid+'/topic.md) — '+title)
   lines.append('')
  _atomic(os.path.join(index_dir,'tree_overview.md'),('\n'.join(lines)+'\n').encode('utf-8'),self.limit)

 def _load(self,key,folder):
  if key in self.seen:return
  meta={}
  mp=os.path.join(folder,'topic.json')
  if os.path.isfile(mp):
   try:
    with open(mp,'rb') as f: meta=json.loads(f.read(self.limit+1).decode('utf-8'))
   except Exception: meta={}
  shards=meta.get('jsonl_shards',[]) if isinstance(meta,dict) else []
  known={}; count=0
  for name in shards:
   if os.path.basename(_u(name))!=_u(name): continue
   path=os.path.join(folder,_u(name))
   if not os.path.isfile(path): continue
   with open(path,'rb') as f:
    for line in f:
     try:
      row=json.loads(line.decode('utf-8')); rid=_u(row.get('id'))
      if rid: known[rid]=_u(row.get('digest')); count+=1
     except Exception: continue
  self.seen[key]=known; self.shards[key]=list(shards); self.counts[key]=count

 def _topic_metadata(self,did,tid,title):
  key=did+'/'+tid; folder=self.topic_dir(did,tid)
  meta={'schema_version':1,'domain':did,'topic':tid,'title':title,
        'record_count':self.counts.get(key,0),'jsonl_shards':self.shards.get(key,[]),
        'max_file_bytes':self.limit,'updated_utc':_now()}
  _atomic(os.path.join(folder,'topic.json'),json.dumps(meta,ensure_ascii=True,indent=2,sort_keys=True).encode('utf-8'),self.limit)
  md='# '+title+'\n\n- Domain: '+did+'\n- Topic: '+tid+'\n- Indexed records: '+str(meta['record_count'])+'\n- JSONL shards: '+str(len(meta['jsonl_shards']))+'\n- Max file size: 99 MiB\n\nDetailed canonical artifacts are linked by records in the JSONL shards.\n'
  _atomic(os.path.join(folder,'topic.md'),md.encode('utf-8'),self.limit)

 def register_many(self,did,tid,records):
  """Append a batch of deduplicated index rows and update topic metadata once."""
  valid=dict((d,dict((t,1) for t,_ in ts)) for d,_,ts in DOMAINS)
  if did not in valid or tid not in valid[did]:
   did,tid='11_unknowns_coverage','06_hypotheses'
  key=did+'/'+tid; folder=self.topic_dir(did,tid); inserted=0
  with self.lock:
   self._load(key,folder)
   shards=self.shards[key]
   name=shards[-1] if shards else 'records.0001.jsonl'
   path=os.path.join(folder,name)
   current_size=os.path.getsize(path) if os.path.isfile(path) else 0
   stream=None
   try:
    for source_row in records or []:
     row=dict(source_row or {})
     row['domain']=did; row['topic']=tid
     row['observed_utc']=_u(row.get('observed_utc') or _now())
     rid=_u(row.get('id') or _hash(json.dumps(row,ensure_ascii=True,sort_keys=True)))
     row['id']=rid
     stable=dict(row); stable.pop('observed_utc',None)
     digest=_hash(json.dumps(stable,ensure_ascii=True,sort_keys=True))
     if self.seen[key].get(rid)==digest:
      continue
     row['digest']=digest
     line=json.dumps(row,ensure_ascii=True,sort_keys=True,
                     separators=(',',':')).encode('utf-8')+b'\\n'
     if len(line)>self.limit:
      raise ValueError('Single taxonomy record exceeds 99 MiB')
     if current_size and current_size+len(line)>self.shard_limit:
      if stream is not None:
       stream.flush(); stream.close(); stream=None
      name='records.%04d.jsonl'%(len(shards)+1)
      path=os.path.join(folder,name); current_size=0
     if name not in shards: shards.append(name)
     if stream is None: stream=open(path,'ab')
     stream.write(line); current_size+=len(line)
     self.seen[key][rid]=digest; self.counts[key]+=1; inserted+=1
   finally:
    if stream is not None:
     stream.flush(); stream.close()
   if inserted:
    title=dict((d,dict(ts)) for d,_,ts in DOMAINS)[did][tid]
    self._topic_metadata(did,tid,title)
  return inserted

 def register(self,did,tid,record):
  return bool(self.register_many(did,tid,[record]))

 def register_module(self,name,item,artifact):
  did,tid=classify_module(name,item.get('path',''))
  return self.register(did,tid,{'id':'module:'+_hash(name),'kind':'runtime_module','name':_u(name),
   'source_path':_u(item.get('path')),'artifact':_u(artifact),
   'status':'partial' if item.get('truncated') else 'inspected',
   'symbol_count':len(item.get('objects',[]) or []),
   'relationship_count':len(item.get('relationships',[]) or []),
   'truncated':bool(item.get('truncated'))})

 def register_static_manifest(self,manifest,artifact='StaticScripts/manifest.json'):
  counts=manifest.get('counts',{}) if isinstance(manifest,dict) else {}
  return self.register('03_python_scripts','02_packages_modules',{
   'id':'static-python-manifest',
   'kind':'static_python_source_manifest',
   'source_root':'res/scripts',
   'scan_root':'res',
   'artifact':_u(artifact),
   'status':'complete' if manifest.get('complete') else 'partial',
   'candidate_count':int(counts.get('candidates',0)),
   'analyzed_this_run':int(counts.get('analyzed_this_run',0)),
   'unchanged_or_skipped':int(counts.get('unchanged_or_skipped',0)),
   'deduplicated_sources':int(counts.get('deduplicated_sources',0)),
   'errors':int(counts.get('errors',0)),
   'note':'Canonical per-file AST/bytecode records are stored under StaticScripts/files; scan_state.json maps source paths to record IDs. The source tree is not copied into topic shards.'})

 def register_resource(self,path,extension,artifact,status='inspected',summary=''):
  did,tid=classify_resource(path,extension)
  return self.register(did,tid,{'id':'resource:'+_hash(path),'kind':'resource','path':_u(path),
   'extension':_u(extension),'artifact':_u(artifact),'status':_u(status),'summary':_u(summary)[:1200]})

 def register_vfs_batch(self,directory,entry_count,section_count,artifact,status='inspected',error=''):
  return self.register('02_vfs_inventory','01_vfs_namespace',{'id':'vfs-directory:'+_hash(directory),
   'kind':'vfs_directory','path':_u(directory),'entry_count':int(entry_count or 0),
   'section_count':int(section_count or 0),'artifact':_u(artifact),'status':_u(status),'error':_u(error)[:1000]})

 def register_unknown(self,category,target,artifact,detail=''):
  return self.register('11_unknowns_coverage','01_unknown_symbols',{'id':'unknown:'+_hash(category+'|'+target),
   'kind':'unknown_or_failure','category':_u(category),'target':_u(target),
   'artifact':_u(artifact),'detail':_u(detail)[:1200],'status':'unresolved'})
