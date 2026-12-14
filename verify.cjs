const fs=require('fs'),vm=require('vm'),assert=require('assert');
async function run(name,json){
 const html=fs.readFileSync(name+'/index.html','utf8'),nodes={},el=id=>nodes[id]??={value:'',getContext:()=>new Proxy({measureText:()=>({width:99})},{get:(o,k)=>o[k]||(()=>{})}),pause(){}};
 const env={document:{getElementById:el,querySelector:el},cancelAnimationFrame(){},Blob};
 Object.assign(el('video'),{duration:6.008,readyState:4,currentTime:0,videoWidth:540,videoHeight:960});
 vm.createContext(env);vm.runInContext(html.split('<script>')[1].split('</script>')[0]+'\ndownload=b=>globalThis.result=b;',env);
 if(!json){for(let [k,v] of Object.entries({start:'1',end:'3',onset:'1',off:'2',line:'ÓRBITA',gain:'42',zone:'.8'}))el(k).value=v}
 else await el('load').onchange({target:{files:[{text:async()=>json}]}});
 el('save').onclick();return await env.result.text()
}
(async()=>{let j=await run('anima-lite');assert.equal(await run('anima-studio',j),j);fs.writeFileSync('exemplo.json',j);console.log(j)})()
