// Enumerate the signed tensor-word products from the orbit columns, independently of the discovery tables.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const [input, output] = process.argv.slice(2);
const basis = JSON.parse(fs.readFileSync(input, "utf8"));
const exact = x => {
  if (!Number.isSafeInteger(x)) throw new Error("Integer outside the exact working range");
  return x;
};
const indexOf = x => Math.floor(x / 2);
const sideOf = x => x % 2;

// A leading digit 1 preserves length; each following nibble stores the side and a canonical label.
function nameOf(word) {
  let code = 1;
  const labels = [];
  for (const token of word) {
    const index = indexOf(token);
    let slot = labels.indexOf(index);
    if (slot < 0) { slot = labels.length; labels.push(index); }
    if (slot >= 8) throw new Error("More than eight labels in a product");
    code = code * 16 + sideOf(token) * 8 + slot;
  }
  return code;
}
function signedNormal(word, reverse, swap) {
  const b = [], c = [], earlierC = [];
  let sign = 1;
  for (let t = 0; t < word.length; t++) {
    const token = word[reverse ? word.length - 1 - t : t];
    const side = sideOf(token) ^ swap;
    const index = indexOf(token);
    if (side === 1) earlierC.push(index);
    else for (const prior of earlierC) if (prior !== index) sign = -sign;
    const target = side === 1 ? c : b;
    const tagged = 2 * index + side;
    if (target.length && target[target.length - 1] === tagged) target.pop();
    else target.push(tagged);
  }
  return [sign, nameOf(b.concat(c))];
}
const canonical = new Map();
function coordinate(word) {
  const raw = nameOf(word);
  if (canonical.has(raw)) return canonical.get(raw);
  let key = Infinity, phase = 0;
  for (const reverse of [false, true]) for (const swap of [0,1]) {
    const [s,k] = signedNormal(word,reverse,swap);
    if (k < key) {key = k; phase = s;}
    else if (key === k && phase !== s) phase = 0;
  }
  const result = key * phase; // Key zero is reserved for a vanishing real moment.
  canonical.set(raw,result);
  return result;
}
const assignmentCache = new Map();
function matching(left,right,size) {
  const id = [left,right,size].join(",");
  if (assignmentCache.has(id)) return assignmentCache.get(id);
  const records = [];
  function visit(list, used, fresh) {
    if (list.length === right) {
      let count = 1n;
      for (let i=0; i<left+fresh; i++) count*=BigInt(size-i);
      if (count) records.push([list.slice(),count]);
      return;
    }
    for (let i=0;i<left;i++) if (!(used & (1<<i))) {
      list.push(i); visit(list,used | (1<<i),fresh); list.pop();
    }
    list.push(left+fresh); visit(list,used,fresh+1); list.pop();
  }
  visit([],0,0);
  assignmentCache.set(id,records);
  return records;
}
function addEntry(map,key,amount) {
  map.set(key,(map.get(key)||0n)+amount);
}
function expandSector(s) {
  const sizes = basis.meta[s].sizes;
  if (sizes.reduce((a,b)=>a+b,0)!==basis.K || sizes.some(n=>!Number.isSafeInteger(n)||n<=0)) throw new Error("Invalid label partition");
  const wordIds=new Map(), words=[];
  function register(word) {
    const id=JSON.stringify(word);
    if (wordIds.has(id)) return wordIds.get(id);
    const tagged=[], counts=sizes.map(()=>new Set());
    for (const [family,g,i] of word) {
      if (!(family==="b"||family==="c")||g<0||g>=sizes.length||!Number.isInteger(i)||i<0||i>=sizes[g]) throw new Error("Invalid letter");
      counts[g].add(i); tagged.push(2*(16*g+i)+(family==="c"?1:0));
    }
    for (const group of counts) for (let i=0;i<group.size;i++) if (!group.has(i)) throw new Error("Nonconsecutive orbit labels");
    const idx=words.length;
    wordIds.set(id,idx); words.push({word,tagged,counts:counts.map(a=>a.size)});
    return idx;
  }
  const columns=basis.orbit_columns[s].map(col=>col.map(([word,c])=>[register(word),BigInt(exact(c))]));
  const pairs=new Map();
  function pair(leftIdx,rightIdx) {
    const key=leftIdx*words.length+rightIdx;
    if (pairs.has(key)) return pairs.get(key);
    const left=words[leftIdx],right=words[rightIdx],raw=left.tagged.slice().reverse();
    const maps=[],result=new Map();
    function visit(g,weight) {
      if (g===sizes.length) {
        raw.length=left.tagged.length;
        for (const [side,t,i] of right.word) raw.push(2*(16*t+maps[t][i])+(side==="c"?1:0));
        const signed=coordinate(raw);
        if (signed) addEntry(result,Math.abs(signed),weight*BigInt(Math.sign(signed)));
        return;
      }
      for (const [assignment,count] of matching(left.counts[g],right.counts[g],sizes[g])) {
        maps[g]=assignment; visit(g+1,weight*count);
      }
    }
    visit(0,1n);
    pairs.set(key,result);return result;
  }
  const rows=[];
  for (let i=0;i<columns.length;i++) for (let j=i;j<columns.length;j++) {
    const combined=new Map();
    for (const [u,c] of columns[i]) for (const [v,d] of columns[j]) {
      const factor=c*d;
      for (const [key,n] of pair(u,v)) addEntry(combined,key,factor*n);
    }
    rows.push([i,j,Array.from(combined).filter(([key,n])=>n!==0n)]);
  }
  const data = rows.map(([i,j,terms]) => "["+i+","+j+",["+terms.map(([k,n])=>"["+k+","+n.toString()+"]").join(",")+"]]");
  fs.writeFileSync(path.join(output,"block-"+s+".json"),"["+data.join(",")+"]");
}
for (let s=0;s<basis.meta.length;s++) expandSector(s);
