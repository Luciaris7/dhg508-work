// node week8/code/check_replay.cjs  (no dependencies or network)
const fs = require("node:fs");
const path = require("node:path");
const html = fs.readFileSync(path.join(__dirname,"..","play.html"),"utf8");
const src = html.split("<script>")[1].split("</script>")[0];
new Function(src);
const {createWatch,archive}=new Function(src.slice(0,src.indexOf("const api = createWatch"))+"\nreturn {createWatch,archive};")();
for (const place of Object.keys(archive.places)) {
  if (!fs.existsSync(path.join(__dirname,"..","scene","renders","pano_"+place+".jpg"))) throw Error(place);
}
async function test(){
  const assert=(b,msg)=>{if(!b)throw Error(msg)};
  const api=createWatch(archive);
  const state=async()=> (await api("/api/state")).data;
  const act=async(action,body={},expected=200)=>{
    const r=await api("/api/act",{action,...body});
    assert(r.status===expected,action+" "+JSON.stringify(body));
    const s=await state();
    assert(s.events.every(e=>e.text&&e.time),"empty event");
    return s;
  };
  const wait=async t=>{while((await state()).t<t)await act("wait")};
  const say=i=>act("say",{text:archive.replies[i].question});
  await act("walk",{to:"chart_room"},409);
  await act("say",{text:archive.replies[1].question},409);
  assert((await state()).clock==="00:15","refusals advanced time");
  await act("look",{target:"light"});
  await say(0);
  await act("walk",{to:"foredeck"});
  await act("morse",{},409);
  await act("walk",{to:"bridge"});
  await act("morse");
  await act("write",{text:"5 lights"});
  await act("write",{text:"很奇怪"});
  await wait(61);
  assert((await say(1)).rockets===5,"five");
  await wait(90);await say(2);
  await wait(120);
  await act("walk",{to:"chart_room"});
  await act("report");await act("report",{},409);
  await act("walk",{to:"bridge"});
  await say(3);await wait(140);
  const end=(await api("/api/ending")).data;
  assert(end.reported&&end.rockets===8&&end.seen_rockets===8&&end.clock==="02:20","ending");
  assert(end.fair.length===1&&end.lost.length===1,"selection");
  assert(Object.values(end.facts).length===15&&Object.values(end.facts).every(x=>/^L\d+$/.test(x.locator)),"locators");
  await api("/api/reset");
  for(let i=0;i<8;i++)await act("write",{text:String(i)});
  await act("write",{text:"9"},409);
  await act("cross",{line:1});
  assert((await state()).log.length===7,"cross");
  await wait(125);
  assert((await act("look",{target:"light"})).events.some(e=>e.text.includes("消失")),"light");
  await wait(140);
  assert(!(await state()).reported_to_master,"optional report");
  console.log("PASS: 3 places, 4 recordings, 8 rockets, 15 source locators, 2 watch outcomes.");
}
test().catch(e=>{console.error(e);process.exitCode=1});
