import {SUPABASE_URL,SUPABASE_KEY} from './config.mjs';
export async function rpc(name,args){const r=await fetch(`${SUPABASE_URL}/rest/v1/rpc/${name}`,{method:'POST',headers:{apikey:SUPABASE_KEY,'Content-Type':'application/json'},body:JSON.stringify(args),signal:AbortSignal.timeout(15000)});if(!r.ok)throw Error(`Server ${r.status}`);return r.json();}
export async function sync(state){for(const trial of state.trials){await rpc('interval_save',{p_code:state.code,p_session:Number(state.session),p_order:trial.order,p_mode:trial.mode,p_payload:trial});}}
