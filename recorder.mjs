// Records only events in the supplied experimental field. No text is retained.
export function createRecorder(field, {freeWriting = false} = {}) {
  const events = [], quality = [], held = new Map();
  const start = performance.now();
  let press = 0, active = true;
  const now = () => performance.now() - start;
  const flag = event_type => { if(active) quality.push({sequence_index:quality.length,event_type,timestamp_ms:now()}); };
  function record(e) {
    if (!active || !e.isTrusted) return;
    const code = e.code || 'Unidentified';
    if(e.type === 'keydown' && !held.has(code)) held.set(code, ++press);
    events.push({sequence_index:events.length,event_type:e.type,
      key_code:freeWriting ? null : code, press_id:held.get(code) ?? null,
      timestamp_ms:now(), repeat:e.repeat});
    if(e.type === 'keyup') held.delete(code);
  }
  const blur = () => {flag('blur'); held.clear();};
  const focus = () => flag('focus');
  const paste = e => {e.preventDefault(); flag('paste');};
  const composition = () => flag('composition');
  const listeners = {keydown:record,keyup:record,blur,focus,paste,compositionstart:composition};
  for(const [name,fn] of Object.entries(listeners)) field.addEventListener(name,fn);
  return {stop(){active=false; for(const [name,fn] of Object.entries(listeners)) field.removeEventListener(name,fn); held.clear(); return {events:[...events],quality:[...quality]};}};
}
