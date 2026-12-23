const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const www=process.argv[2]||'www';
const element=()=>({hidden:true,dataset:{},textContent:'',focus(){},addEventListener(){},querySelector(){return this.footer||(this.footer=element())}});
const ids={mirrorsAd:element(),mirrorsAdClose:element(),mirrorsAdTitle:element(),mirrorsAdTagline:element(),fakeAdArtwork:element()};
const window={addEventListener(){}},math=Object.create(Math);let last='';
const ctx={window,Math:math,localStorage:{getItem:()=>last,setItem:(_,v)=>last=v},document:{getElementById:id=>ids[id],body:{classList:{contains:()=>true,add(){},remove(){}}}},clearTimeout(){}};
vm.createContext(ctx);vm.runInContext(fs.readFileSync(path.join(www,'mirrors-ad.js'),'utf8'),ctx);
const seen=new Set();let previous='';
for(let i=0;i<160;i++){
 math.random=()=>i%2?(Math.floor(i/2)%33+.5)/33:0;
 window.ScrobbleFakeAd.show();const current=ids.mirrorsAd.dataset.sponsor;
 assert.notEqual(current,previous);seen.add(current);previous=current;
 assert.equal(last,current);
 assert.equal(ids.fakeAdArtwork.src,'fake-ads/'+current+'.jpg');
 const art=fs.readFileSync(path.join(www,ids.fakeAdArtwork.src));assert(art.length>10000);assert.equal(art.readUInt16BE(0),0xffd8);
 if(current==='prescription-cheese'){assert.equal(ids.mirrorsAdTitle.textContent,'Prescription Cheese');assert.match(ids.fakeAdArtwork.alt,/Available in Melty/)}
 if(current==='naked-workspaces'){assert.equal(ids.mirrorsAdTitle.textContent,'Naked Workspaces');assert.match(ids.mirrorsAd.footer.textContent,/More Naked Chicks/)}
 if(current==='junior-coroner'){assert.equal(ids.mirrorsAdTitle.textContent,'Junior Coroner Home Autopsy Kit');assert.equal(ids.mirrorsAdTagline.textContent,'Find out what went wrong!')}
 window.ScrobbleFakeAd.reset();
}
assert.equal(seen.size,34);assert(seen.has('prescription-cheese'));assert(seen.has('naked-workspaces'));assert(seen.has('junior-coroner'));
console.log('PASS: all 34 offline sponsor JPEGs rotate with no consecutive repeats, including Prescription Cheese Naked Workspaces and Junior Coroner.');
